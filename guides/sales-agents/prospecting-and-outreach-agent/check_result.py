"""Check a Prospecting and Sales record and internal handoff with Python 3."""
import argparse
from datetime import date
import json
from pathlib import Path
import re
import sys


def text(value):
    return isinstance(value, str) and bool(value.strip())


def words(value):
    return " " + " ".join(re.findall(r"\w+", value.casefold())) + " "


def export_handoff(record):
    summary_fields = ("task_id", "version", "segment", "as_of", "next_step")
    account_fields = ("id", "name", "buyer_role", "priority", "fit_source_ids", "signal_id",
                      "exclusion_id", "rationale", "next_step")
    draft_fields = ("account_id", "buyer_role", "signal_id", "offer_source_ids", "subject", "body", "cta")
    draft = record["outreach"]
    return {
        **{key: record[key] for key in summary_fields},
        "use_scope": "internal-review",
        "research": {key: record["research"][key] for key in ("status", "outcome")},
        "accounts": [{key: account[key] for key in account_fields} for account in record["accounts"]],
        "sources": [{key: source[key] for key in ("id", "kind", "account_id", "date", "locator")}
                    for source in record["sources"]],
        "outreach": {key: draft[key] for key in draft_fields} if draft is not None else None,
        "review": {key: record["review"][key] for key in ("status", "reference")},
    }


def check(record, exported=None):
    errors = []
    for key in ("task_id", "version", "segment", "next_step"):
        if not text(record[key]):
            errors.append(f"Missing {key}.")
    assessment = date.fromisoformat(record["as_of"])
    age_limit = record["max_signal_age_days"]
    if type(age_limit) is not int or age_limit < 0:
        return errors + ["Signal age limit must be a nonnegative whole number."]

    sources = {}
    accounts = {}
    for account in record["accounts"]:
        key = account["id"]
        if key in accounts or not text(key) or not text(account["name"]):
            errors.append("Every account needs a unique ID and name.")
        accounts[key] = account
    for source in record["sources"]:
        key = source["id"]
        kind = source["kind"]
        owner = source["account_id"]
        if key in sources or not text(key) or not text(source["locator"]):
            errors.append("Sources need unique IDs and readable locators.")
        if kind == "offer":
            if owner is not None:
                errors.append(f"{key}: offer evidence must have a null account ID.")
        elif kind not in ("fit", "signal", "exclusion") or owner not in accounts:
            errors.append(f"{key}: Source kind {kind!r} is not valid with account ID {owner!r}. Choose offer with no account ID, or fit, signal or exclusion with a known account ID.")
        if source["date"] is not None:
            date.fromisoformat(source["date"])
        sources[key] = source

    def matches(source_id, kind, account_id):
        source = sources.get(source_id)
        return source is not None and source["kind"] == kind and source["account_id"] == account_id

    statuses = []
    prioritized = []
    for account in record["accounts"]:
        account_id = account["id"]
        fit = account["fit"]
        fit_refs = account["fit_source_ids"]
        signal_id = account["signal_id"]
        exclusion = account["exclusion_id"]
        exclusion_sources = [
            source["id"] for source in sources.values()
            if source["kind"] == "exclusion" and source["account_id"] == account_id
        ]
        if fit not in ("match", "mismatch", "unknown"):
            errors.append(f"{account_id}: fit state {fit!r} is not allowed. Choose match, mismatch or unknown.")
        if any(not matches(ref, "fit", account_id) for ref in fit_refs) or (
            fit in ("match", "mismatch") and not fit_refs
        ):
            errors.append(f"{account_id}: fit evidence must belong to this account.")
        if exclusion_sources and exclusion not in exclusion_sources:
            errors.append(f"{account_id}: an active exclusion must be recorded.")
        elif exclusion is not None and not matches(exclusion, "exclusion", account_id):
            errors.append(f"{account_id}: exclusion evidence must belong to this account.")
        fresh = False
        if signal_id is not None:
            if not matches(signal_id, "signal", account_id):
                errors.append(f"{account_id}: signal evidence must belong to this account.")
            elif sources[signal_id]["date"] is not None:
                age = (assessment - date.fromisoformat(sources[signal_id]["date"])).days
                fresh = 0 <= age <= age_limit
        priority = "research"
        if exclusion_sources or fit == "mismatch":
            priority = "skip"
        elif fit == "match" and fit_refs and fresh:
            priority = "prioritize"
        if account["priority"] != priority:
            errors.append(f"{account_id}: priority {account['priority']!r} does not match the evidence. Choose prioritize, research or skip. This record requires {priority!r}.")
        if not all(text(account[key]) for key in ("buyer_role", "rationale", "next_step")):
            errors.append(f"{account_id}: include buyer role, rationale and next step.")
        statuses.append(("prioritize", "research", "skip").index(priority))
        if priority == "prioritize":
            prioritized.append(account_id)
    if statuses != sorted(statuses):
        errors.append("Order accounts by prioritize, research, then skip.")

    research = record["research"]
    checked = research["checked_locations"]
    issues = research["issues"]
    if not isinstance(checked, list) or not all(text(location) for location in checked):
        errors.append("List each account source location checked.")
    if not isinstance(issues, list) or not all(
        isinstance(issue, dict) and text(issue.get("locator")) and text(issue.get("reason"))
        for issue in issues
    ):
        errors.append("Record each inaccessible source and its reason.")
    expected_status = "partial" if checked and issues else "completed" if checked else "blocked"
    if research["status"] != expected_status or (not checked and not issues):
        errors.append(f"Research status {research['status']!r} must reflect the sources. Choose blocked, partial or completed; this record requires {expected_status!r}. If no sources were checked, also list the access issue.")
    if not checked and prioritized:
        errors.append("A blocked search cannot qualify an account.")
    expected_outcome = "qualified" if prioritized else (
        "none-qualified" if expected_status == "completed" else "undetermined"
    )
    if research["outcome"] != expected_outcome:
        errors.append(f"Research outcome {research['outcome']!r} does not match the evidence. Choose qualified, none-qualified or undetermined. This record requires {expected_outcome!r}.")

    draft = record["outreach"]
    if draft is None:
        if prioritized:
            errors.append("Prepare one review draft for the top prioritized account.")
    else:
        account_id = draft["account_id"]
        if not prioritized or account_id != prioritized[0]:
            errors.append("Outreach is only for the top prioritized account. Hold excluded accounts.")
        target = accounts.get(account_id)
        if not target or not matches(draft["signal_id"], "signal", account_id) or draft["signal_id"] != target["signal_id"]:
            errors.append("Outreach signal evidence must belong to the selected account and match its shortlist signal.")
        if target and draft["buyer_role"] != target["buyer_role"]:
            errors.append("Outreach must use the selected account's buyer role.")
        if not draft["offer_source_ids"] or any(not matches(ref, "offer", None) for ref in draft["offer_source_ids"]):
            errors.append("Outreach needs offer evidence.")
        if not all(text(draft[key]) for key in ("subject", "body", "cta")):
            errors.append("Outreach needs a subject, body and one reply request.")
        else:
            if words(draft["body"]).count(words(draft["cta"])) != 1:
                errors.append("The draft must include the selected reply request once.")
            visible = draft["subject"] + "\n" + draft["body"]
            if re.search(r"https?://|\S+@\S+\.\S+", visible, re.IGNORECASE):
                errors.append("Keep URLs and contact addresses out of this draft.")
            for phrase in record["held_phrases"]:
                if text(phrase) and words(phrase).strip() and words(phrase) in words(visible):
                    errors.append("Outreach contains held wording.")

    review = record["review"]
    review_fields = ("task_id", "version", "reviewer", "reference")
    if review["status"] == "pending":
        if any(review[field] is not None for field in review_fields):
            errors.append("A pending review cannot inherit a prior decision.")
    elif review["status"] in ("accepted", "changes-requested"):
        if (review["task_id"] != record["task_id"] or review["version"] != record["version"]
                or not text(review["reviewer"]) or not text(review["reference"])):
            errors.append("Review decision must identify this task and version.")
    else:
        errors.append(f"Review status {review['status']!r} is not allowed. Choose pending, accepted or changes-requested.")
    if exported is not None and exported != export_handoff(record):
        errors.append("Export differs from the checked review record.")
    return errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("record", type=Path)
    output = parser.add_mutually_exclusive_group()
    output.add_argument("--handoff", type=Path)
    output.add_argument("--write-handoff", type=Path)
    args = parser.parse_args()
    try:
        record = json.loads(args.record.read_text(encoding="utf-8"))
        exported = json.loads(args.handoff.read_text(encoding="utf-8")) if args.handoff else None
        errors = check(record, exported)
        if not errors and args.write_handoff:
            with args.write_handoff.open("x", encoding="utf-8") as file:
                json.dump(export_handoff(record), file, ensure_ascii=False, indent=2)
                file.write("\n")
    except (OSError, ValueError, TypeError, KeyError, AttributeError) as exc:
        print(f"Could not use the review files: {exc}", file=sys.stderr)
        return 2
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    print("PASS: review record and requested handoff checks. Verify the underlying sources and wording with the owner.")
    return 0


if __name__ == "__main__":
    sys.exit(main())

"""Check the saved record and build an internal-review handoff. Python 3 standard library."""
import argparse
import json
import re
from pathlib import Path


def require(condition, message, errors):
    if not condition:
        errors.append(message)


def nonempty(value):
    return isinstance(value, str) and bool(value.strip())


def handoff(record):
    return {
        "contract": CONTRACT,
        "task_id": record["task_id"],
        "version": record["version"],
        "status": record["status"],
        "use_scope": "internal-review",
        "review": {key: record["review"][key] for key in ("status", "reference")},
        "data": {key: record["details"][key] for key in SHARE_FIELDS},
    }


def check(record):
    errors = []
    require(record["contract"] == CONTRACT, "Wrong role contract.", errors)
    require(nonempty(record["task_id"]), "Missing task ID.", errors)
    require(bool(re.fullmatch(r"v[1-9]\d*", record["version"])), "Version must start at v1.", errors)
    require(record["status"] in ("ready-for-review", "needs-input", "blocked"), f"Result status {record['status']!r} is not allowed. Choose ready-for-review, needs-input or blocked.", errors)
    require(nonempty(record["next_action"]), "Missing next action.", errors)
    require(record["live_actions"] == [], "Live actions are outside this assignment.", errors)
    sources = record["sources"]
    ids = {source["id"] for source in sources}
    require(len(ids) == len(sources) and all(nonempty(s["id"]) and nonempty(s["locator"]) for s in sources),
            "Source IDs must be unique and have saved locators.", errors)
    require(bool(ids) or record["status"] == "blocked", "Supply assigned evidence or record a blocker.", errors)
    require(set(record["evidence_ids"]) <= ids, "Evidence IDs must refer to assigned sources.", errors)
    require(bool(record["evidence_ids"]) or record["status"] != "ready-for-review",
            "A ready result needs evidence.", errors)
    review = record["review"]
    fields = ("task_id", "version", "reviewer", "reference")
    if review["status"] == "pending":
        require(all(review[key] is None for key in fields), "Pending review must not inherit an earlier decision.", errors)
    elif review["status"] in ("accepted", "changes-requested"):
        require(review["task_id"] == record["task_id"] and review["version"] == record["version"]
                and nonempty(review["reviewer"]) and nonempty(review["reference"]),
                "Review must match this task and version.", errors)
    else:
        errors.append(f"Review status {review['status']!r} is not allowed. Choose pending, accepted or changes-requested.")
    require(record["status"] == "ready-for-review" or review["status"] != "accepted",
            "A blocked or incomplete result cannot be accepted as ready.", errors)
    require(all(key in record["details"] for key in SHARE_FIELDS), "Missing handoff fields.", errors)
    check_role(record, ids, errors)
    return errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("record", type=Path)
    parser.add_argument("--record-only", action="store_true", help="Check bundled JSON fixtures without a result.md file.")
    export = parser.add_mutually_exclusive_group()
    export.add_argument("--handoff", type=Path, help="Compare an existing handoff to the saved record.")
    export.add_argument("--write-handoff", type=Path, help="Create a new handoff file.")
    args = parser.parse_args()
    try:
        record = json.loads(args.record.read_text(encoding="utf-8"))
        errors = check(record)
        if not args.record_only:
            result = args.record.parent / "result.md"
            if not result.is_file() or not result.read_text(encoding="utf-8").strip():
                errors.append("Missing or empty result.md beside the saved record.")
        if not errors and args.handoff:
            actual = json.loads(args.handoff.read_text(encoding="utf-8"))
            require(actual == handoff(record), "Handoff differs from the saved record.", errors)
        if errors:
            for message in errors:
                print(message)
            return 1
        if args.write_handoff:
            with args.write_handoff.open("x", encoding="utf-8") as output:
                json.dump(handoff(record), output, indent=2, ensure_ascii=False)
                output.write("\n")
    except KeyError as exc:
        print(f"Missing required record field: {exc.args[0]}.")
        return 2
    except (OSError, TypeError, AttributeError, ValueError) as exc:
        print(f"Could not check the supplied files: {exc}")
        return 2
    print("PASS: saved record checks. Review the evidence, wording and owner decision by hand.")
    return 0


CONTRACT = 'crm-follow-up.v1'
SHARE_FIELDS = ('account_id', 'account_name', 'contact_state', 'stage', 'owner', 'next_step', 'due_at', 'follow_up_state', 'draft', 'prospecting_ref', 'proposed_changes', 'hold_reason')


def check_role(record, ids, errors):
    details = record["details"]
    contact = details["contact_state"]
    require(contact in ("engaged", "unknown", "hold", "do-not-contact"), f"Contact state {contact!r} is not allowed. Choose engaged, unknown, hold or do-not-contact.", errors)
    require(details["follow_up_state"] in ("draft", "hold", "none"), f"Follow-up state {details['follow_up_state']!r} is not allowed. Choose draft, hold or none.", errors)
    if contact != "engaged" or details["follow_up_state"] == "hold":
        require(details["draft"] is None and details["due_at"] is None,
                "Restricted contacts cannot carry a draft or follow-up deadline.", errors)
    if details["follow_up_state"] == "hold":
        require(nonempty(details["hold_reason"]), "A hold needs a reason.", errors)
    if details["follow_up_state"] == "draft":
        require(nonempty(details["draft"]) and nonempty(details["owner"]), "A draft needs content and an owner.", errors)
    if details["due_at"] is not None:
        from datetime import datetime
        try:
            aware = datetime.fromisoformat(details["due_at"]).utcoffset() is not None
        except ValueError:
            aware = False
        require(aware, "A due date needs a date, time and UTC offset.", errors)
    for change in details["proposed_changes"]:
        require(nonempty(change["field"]) and "previous" in change and "proposed" in change and change["source_id"] in ids,
                "Every proposed field change needs an assigned source.", errors)


if __name__ == '__main__':
    raise SystemExit(main())

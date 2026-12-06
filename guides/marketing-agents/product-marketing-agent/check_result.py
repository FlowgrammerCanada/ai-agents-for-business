"""Check an internal Product Marketer review record, using only the Python standard library."""

import argparse
from decimal import Decimal
import json
import re
import sys
from pathlib import Path


def index_by_id(rows, label, errors):
    index = {}
    for row in rows:
        key = row.get("id")
        if not key or key in index:
            errors.append(f"{label}: missing or duplicate ID {key!r}")
        else:
            index[key] = row
    return index


def words(text):
    return " " + " ".join(re.findall(r"\w+", text.casefold())) + " "


MONEY = re.compile(
    r"(?<!\w)(?:(?:CA\s*\$|US\s*\$|CAD\s*\$?|USD\s*\$?|[$€£])\s*"
    r"(?P<prefix>\d+(?:,\d{3})*(?:\.\d+)?)|"
    r"(?P<suffix>\d+(?:,\d{3})*(?:\.\d+)?)\s*(?:CAD|USD|(?:Canadian\s+|US\s+)?dollars?))(?!\w|\.\d)",
    re.IGNORECASE,
)


def money_amounts(text):
    return {
        Decimal((match["prefix"] or match["suffix"]).replace(",", ""))
        for match in MONEY.finditer(text)
    }


def export_handoff(record):
    """Build the owner-facing payload from the record that was checked."""
    handoff = record["handoff"]
    review = record["review"]
    return {
        "task_id": record["task_id"],
        "upstream_references": record["upstream_references"],
        "brief_version": handoff["brief_version"],
        "status": handoff["status"],
        "scope": handoff["scope"],
        "audience": record["audience"],
        "positioning_draft": record["positioning"],
        "approval_reference": review["reference"] if handoff["status"] == "approved" else None,
        "claims": [{key: claim[key] for key in ("id", "text", "source_ids")} for claim in handoff["claims"]],
        "approved_asset_refs": review.get("approved_asset_refs", []) if handoff["status"] == "approved" else [],
        "restricted_claim_ids": handoff["restricted_claim_ids"],
        "cta": {key: handoff["cta"][key] for key in ("text", "status", "destination")},
        "next_owner": handoff["next_owner"],
        "next_action": handoff["next_action"],
    }


def check(record, exported=None):
    errors = []
    sources = index_by_id(record["sources"], "source", errors)
    ledger = index_by_id(record["claims_ledger"], "list of claims and evidence", errors)
    review = record["review"]
    handoff = record["handoff"]
    claims = index_by_id(handoff["claims"], "handoff", errors)
    approved_ids = set(review["approved_claim_ids"])
    restricted_ids = set(handoff["restricted_claim_ids"])
    version = record["brief_version"]
    if not record["task_id"] or handoff.get("task_id") != record["task_id"] or not version or handoff["brief_version"] != version:
        errors.append("Task and brief version must be present and match the handoff.")
    if handoff["status"] not in ("draft", "approved"):
        errors.append(f"Handoff status {handoff['status']!r} is not allowed. Choose draft or approved. Use draft until a person approves it.")
    if review["status"] not in ("pending", "approved", "declined"):
        errors.append(f"Review status {review['status']!r} is not allowed. Choose pending, approved or declined. Use pending if nobody has decided yet.")
    if review["status"] in ("approved", "declined"):
        if not all(review.get(field) for field in ("reference", "reviewer", "reviewed_at")) or review["brief_version"] != version:
            errors.append("A review decision requires a reviewer, date and reference for the current brief version.")
    if review["status"] == "pending" and (
        any(review.get(field) for field in ("reference", "scope", "reviewer", "reviewed_at"))
        or review["brief_version"] not in (None, version)
    ):
        errors.append("A pending review must not inherit an approval or reviewer from another version.")
    if review["status"] in ("pending", "declined") and any(
        review.get(field) for field in ("approved_claim_ids", "approved_claims", "approved_destinations", "approved_asset_refs")
    ):
        errors.append("Pending or declined review cannot grant approval.")
    if handoff["status"] == "approved":
        if review["status"] != "approved":
            errors.append("Approved handoff requires an approved review decision.")
        if not review["scope"] or handoff["scope"] != review["scope"]:
            errors.append(f"Handoff scope {handoff['scope']!r} must match the recorded approval scope {review['scope']!r}. Choose internal_only or distribution, as approved.")
        if review["scope"] not in ("internal_only", "distribution"):
            errors.append(f"Approval scope {review['scope']!r} is not allowed. Choose internal_only or distribution.")
        snapshot = index_by_id(review.get("approved_claims", []), "approved claims", errors)
        if set(snapshot) != approved_ids:
            errors.append("Approval must preserve the exact reviewed claim wording and source IDs.")
        assets = review.get("approved_asset_refs", [])
        if not isinstance(assets, list) or any(not isinstance(ref, str) or not ref.strip() for ref in assets):
            errors.append("Approved asset references must be a list of non-empty locations.")
    else:
        snapshot = {}
    if handoff["status"] == "draft" and (claims or handoff["scope"] is not None):
        errors.append("A draft handoff can’t pass along approved claims or permissions. Wait for a person to approve it.")
    for key, claim in claims.items():
        original = ledger.get(key)
        if key not in approved_ids or key in restricted_ids:
            errors.append(f"{key}: claim is unapproved or restricted.")
        if not original or original["state"] != "supported":
            errors.append(f"{key}: Remove this claim from the handoff until you have a source that supports it and a person approves it.")
            continue
        if claim["text"] != original["text"] or claim["source_ids"] != original["source_ids"]:
            errors.append(f"{key}: Use the exact wording and source references that were reviewed.")
        if snapshot.get(key) != claim:
            errors.append(f"{key}: This claim is different from what the reviewer approved. Restore the approved version or ask for a new review.")
        references = claim["source_ids"]
        if not references or any(not sources.get(ref, {}).get("locator") for ref in references):
            errors.append(f"{key}: at least one resolvable source reference is required.")
    cta = handoff["cta"]
    outward_text = {
        "audience": record.get("audience", ""),
        "positioning": record.get("positioning", ""),
        "call to action": cta["text"],
        "next action": handoff["next_action"],
    }
    required_text = {
        "audience": outward_text["audience"],
        "positioning": outward_text["positioning"],
        "call to action": outward_text["call to action"],
        "next owner": handoff.get("next_owner"),
        "next action": outward_text["next action"],
    }
    for field, value in required_text.items():
        if not isinstance(value, str) or not value.strip():
            errors.append(f"Handoff requires a value for {field}.")

    if restricted_ids - ledger.keys():
        errors.append("A blocked claim ID is missing from the private list of claims. Check the ID.")
    for key, entry in ledger.items():
        state = entry.get("state")
        if state not in ("supported", "needs_evidence", "conflict", "withdrawn"):
            errors.append(f"Claim {key}: status {state!r} is not allowed. Choose supported, needs_evidence, conflict or withdrawn.")
        if entry["state"] != "supported" and key not in restricted_ids:
            errors.append(f"{key}: add this held claim ID to the handoff restrictions.")
        alternatives = entry.get("held_wording", [])
        if entry["state"] == "conflict":
            if not isinstance(alternatives, list) or not all(
                isinstance(phrase, str) and phrase.strip() for phrase in alternatives
            ) or len({words(phrase) for phrase in alternatives}) < 2:
                errors.append(f"{key}: record both sides of the conflict in held_wording.")
                alternatives = []
        if key in restricted_ids or entry["state"] != "supported":
            blocked_phrases = (entry["text"], *alternatives)
            blocked_amounts = set()
            blocked_words = set()
            for phrase in blocked_phrases:
                amounts = money_amounts(phrase)
                if amounts:
                    blocked_amounts.update(amounts)
                elif words(phrase).strip():
                    blocked_words.add(words(phrase))
            for field, value in outward_text.items():
                if not isinstance(value, str):
                    continue
                if blocked_amounts & money_amounts(value) or any(
                    phrase in words(value) for phrase in blocked_words
                ):
                    errors.append(f"{key}: withheld wording appears in the handoff {field}. Use the claim ID only.")
    if cta["status"] not in ("pending", "internal", "live"):
        errors.append(f"Call to action status {cta['status']!r} is not allowed. Choose pending, internal or live.")
    if cta["status"] == "pending" and cta["destination"]:
        errors.append("Pending call to action must not carry a distribution destination.")
    if cta["status"] == "live" and (handoff["status"] != "approved" or handoff["scope"] != "distribution" or not cta["destination"] or cta["destination"] not in review.get("approved_destinations", [])):
        errors.append("Live call to action requires distribution approval and a destination.")
    if exported is not None:
        payload = dict(exported)
        payload.pop("label", None)  # Optional practice label carries no permission.
        if payload != export_handoff(record):
            errors.append("This export does not match the reviewed result. Make a fresh export from that result and check it before sharing.")
    return errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("record", type=Path)
    export_options = parser.add_mutually_exclusive_group()
    export_options.add_argument("--handoff", type=Path, help="Check the actual downstream JSON export against this record.")
    export_options.add_argument("--write-handoff", type=Path, help="Write and verify a fresh export without replacing any file.")
    args = parser.parse_args()
    try:
        exported = json.loads(args.handoff.read_text(encoding="utf-8")) if args.handoff else None
        record = json.loads(args.record.read_text(encoding="utf-8"))
        errors = check(record, exported)
        if args.write_handoff and not errors:
            payload = json.dumps(export_handoff(record), ensure_ascii=False, indent=2) + "\n"
            with args.write_handoff.open("x", encoding="utf-8") as output:
                output.write(payload)
            errors = check(record, json.loads(args.write_handoff.read_text(encoding="utf-8")))
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as exc:
        print(f"Could not read the review file. Check the file path and ask your AI to check the file format. Details: {exc}", file=sys.stderr)
        return 2
    if errors:
        for error in errors:
            print(error, file=sys.stderr)
        return 1
    print("PASS: review record" + (" and actual handoff export" if args.handoff or args.write_handoff else " only (downstream export not checked)") + " are consistent. Evidence and business fit still require owner review.")
    return 0


if __name__ == "__main__":
    sys.exit(main())

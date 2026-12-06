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


CONTRACT = 'customer-success-support.v1'
SHARE_FIELDS = ('case_id', 'account_ref', 'category', 'priority', 'disposition', 'answer', 'approved_points', 'escalation', 'customer_signal', 'reuse_ref')


def check_role(record, ids, errors):
    d = record["details"]
    require(d["disposition"] in ("draft-answer", "needs-input", "escalate"), f"Support disposition {d['disposition']!r} is not allowed. Choose draft-answer, needs-input or escalate.", errors)
    for point in d["approved_points"]:
        require(nonempty(point["text"]) and point["source_id"] in ids,
                "Each approved answer point needs assigned evidence.", errors)
    if d["disposition"] == "draft-answer":
        require(nonempty(d["answer"]) and bool(d["approved_points"]), "An answer draft needs supported points.", errors)
    if d["disposition"] == "escalate":
        e = d["escalation"] or {}
        refs = e.get("evidence_ids", [])
        require(nonempty(e.get("owner")) and nonempty(e.get("reason")) and bool(refs) and set(refs) <= ids,
                "An escalation needs a named owner, reason and assigned evidence.", errors)
    else:
        require(d["escalation"] is None, "An escalation belongs to an escalated result.", errors)
    if nonempty(d["answer"]):
        held = re.search(r"\b(refund has been issued|fixed today|issue is resolved)\b", d["answer"], re.I)
        require(not held, "Draft makes a held promise.", errors)


if __name__ == '__main__':
    raise SystemExit(main())

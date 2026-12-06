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


CONTRACT = 'marketing-analyst.v1'
SHARE_FIELDS = ('decision', 'metric', 'windows', 'comparison', 'limitations', 'test_proposal', 'asset_reference')


def check_role(record, ids, errors):
    from datetime import date
    from decimal import Decimal, ROUND_HALF_UP

    def rounded(value):
        return value.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)

    d = record["details"]
    require(nonempty(d["decision"]), "Missing marketing decision.", errors)
    if record["status"] != "blocked":
        require(all(nonempty(d["metric"][key]) for key in
                    ("name", "numerator", "denominator", "channel", "cohort", "unit", "timezone", "attribution")),
                "Complete the metric definition.", errors)
    rates = {}
    dates = {}
    require(len({row["label"] for row in d["windows"]}) == len(d["windows"]), "Window labels must be unique.", errors)
    for row in d["windows"]:
        start, end = date.fromisoformat(row["start"]), date.fromisoformat(row["end"])
        require(start <= end and row["source_id"] in ids, "A window needs valid dates and an assigned source.", errors)
        require(type(row["closed"]) is bool, "Set the window closed state explicitly.", errors)
        n, den = row["numerator"], row["denominator"]
        require(all(value is None or type(value) is int and value >= 0 for value in (n, den)),
                "Counts must be nonnegative integers or unknown.", errors)
        if n is not None and den:
            require(n <= den, "Funnel successes cannot exceed the eligible cohort, for this metric.", errors)
        if den == 0 and n:
            require(record["status"] == "needs-input",
                    "A positive qualified count with zero eligible sessions needs resolution.", errors)
        if not row["closed"] or n is None or not den:
            require(row["rate_pct"] is None, "Open, unknown or zero-denominator windows have no reportable rate.", errors)
        else:
            exact = Decimal(n) / Decimal(den) * 100
            require(isinstance(row["rate_pct"], str) and Decimal(row["rate_pct"]) == rounded(exact),
                    "Rate disagrees with the saved numerator and denominator.", errors)
            rates[row["label"]] = exact
            dates[row["label"]] = start, end
    c = d["comparison"]
    require(c["state"] in ("comparable", "unavailable") and nonempty(c["reason"]), f"Comparison state is {c['state']!r}. Choose comparable or unavailable and give a reason.", errors)
    if c["state"] != "comparable" or set(rates) != {"baseline", "current"}:
        require(c["delta_percentage_points"] is None, "An unavailable comparison cannot carry a difference.", errors)
    if c["state"] == "comparable":
        require(set(rates) == {"baseline", "current"}, "A comparison needs two closed, comparable rates.", errors)
        if set(rates) == {"baseline", "current"}:
            b, a = dates["baseline"], dates["current"]
            require(b[1] < a[0] and (b[1] - b[0]) == (a[1] - a[0]),
                    "Compare disjoint, equally long periods.", errors)
            value = c["delta_percentage_points"]
            require(isinstance(value, str) and Decimal(value) == rounded(rates["current"] - rates["baseline"]),
                    "Difference disagrees with the two rates.", errors)
    if d["test_proposal"] is not None:
        proposal = d["test_proposal"]
        require(all(nonempty(proposal[key]) for key in ("owner", "change", "success")) and proposal["kind"] in ("experiment", "data-check"),
                f"Proposed test kind is {proposal['kind']!r}. Choose experiment or data-check, and give the test an owner, change and success criterion.", errors)


if __name__ == '__main__':
    raise SystemExit(main())

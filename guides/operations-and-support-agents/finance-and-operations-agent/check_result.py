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


CONTRACT = 'finance-operations.v1'
SHARE_FIELDS = ('mode', 'period', 'balances', 'exceptions', 'actions', 'upstream_ref')


def check_role(record, ids, errors):
    from collections import defaultdict
    from decimal import Decimal, InvalidOperation

    def money(value):
        try:
            amount = Decimal(value) if isinstance(value, str) else Decimal("NaN")
        except InvalidOperation:
            amount = Decimal("NaN")
        if not amount.is_finite() or not re.fullmatch(r"-?\d+(?:\.\d+)?", value or ""):
            raise ValueError("Use finite decimal strings for money.")
        return amount

    d = record["details"]
    require(d["mode"] in ("reconcile", "operations-queue"), f"Finance and Operations mode {d['mode']!r} is not allowed. Choose reconcile or operations-queue.", errors)
    require(nonempty(d["period"]), "A review needs its period.", errors)
    if d["mode"] == "operations-queue":
        require(not d["balances"] and not d["transactions"], "An operations-only result cannot include cash totals.", errors)
    seen_rows, seen_posted = set(), set()
    movement = defaultdict(Decimal)
    for item in d["transactions"]:
        rid, key = item["row_id"], (item["currency"], item["transaction_ref"])
        require(nonempty(rid) and rid not in seen_rows, "Transaction row IDs must be unique.", errors)
        require(nonempty(key[1]) and item["source_id"] in ids, "Each movement needs a stable ID and assigned evidence.", errors)
        require(item["state"] in ("posted", "pending", "duplicate"), f"Movement state {item['state']!r} is not allowed. Choose posted, pending or duplicate.", errors)
        require(bool(re.fullmatch(r"[A-Z]{3}", key[0])), "Use a three-letter currency code.", errors)
        seen_rows.add(rid)
        if item["state"] == "posted":
            require(key not in seen_posted, "A posted transaction reference cannot be counted twice.", errors)
            seen_posted.add(key)
            movement[key[0]] += money(item["amount"])
        else:
            money(item["amount"])
    currencies = set()
    for balance in d["balances"]:
        currency = balance["currency"]
        require(bool(re.fullmatch(r"[A-Z]{3}", currency)) and currency not in currencies,
                "Each currency needs one separate balance.", errors)
        currencies.add(currency)
        opening, net, closed = (money(balance[field]) for field in ("opening", "net", "computed_close"))
        require(net == movement[currency] and opening + net == closed,
                "Balance math differs from the posted movements.", errors)
        reported = balance["reported_close"]
        if reported is None:
            require(balance["difference"] is None and balance["status"] == "unverified",
                    f"Balance status {balance['status']!r} and the difference must reflect the reported close. Allowed statuses: matched, variance or unverified. With no reported close, choose unverified and leave the difference empty.", errors)
        else:
            difference = money(balance["difference"])
            require(money(reported) - closed == difference, "Reported variance is incorrect.", errors)
            require(balance["status"] == ("variance" if difference else "matched"), f"Balance status {balance['status']!r} disagrees with the difference. Allowed statuses: matched, variance or unverified. For this reported close, choose {('variance' if difference else 'matched')!r}.", errors)
        if balance["status"] in ("variance", "unverified"):
            require(record["status"] != "ready-for-review" and any(item["reference"] == currency for item in d["exceptions"]),
                    "An unresolved currency difference needs an owned exception.", errors)
        require(balance["source_id"] in ids, "A comparison needs a statement source.", errors)
    require(set(movement) <= currencies, "Posted movement needs its own currency balance.", errors)
    if d["mode"] == "reconcile" and record["status"] == "ready-for-review":
        require(bool(currencies), "A ready reconciliation needs a balance.", errors)
    excluded_rows = {item["row_id"] for item in d["transactions"] if item["state"] != "posted"}
    require(excluded_rows <= {item["reference"] for item in d["exceptions"]},
            "Every duplicate or pending row needs an owned exception.", errors)
    for item in d["exceptions"]:
        require(item["source_id"] in ids and all(nonempty(item[k]) for k in ("reference", "reason", "owner")),
                "An exception needs evidence, reason and owner.", errors)
    for item in d["actions"]:
        require(item["source_id"] in ids and nonempty(item["action"]) and nonempty(item["owner"]),
                "An action needs evidence and owner.", errors)


if __name__ == '__main__':
    raise SystemExit(main())

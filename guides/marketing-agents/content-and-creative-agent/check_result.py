"""Check a saved Creative and Content draft and its handoff (Python 3 standard library)."""

import argparse
import json
from pathlib import Path
import re
import sys
from urllib.parse import urlsplit


def has_text(value):
    return isinstance(value, str) and bool(value.strip())


def normalized_words(text):
    return " " + " ".join(re.findall(r"\w+", text.casefold())) + " "


def check_holds(record, outward):
    errors = []
    normalized = {field: normalized_words(value) for field, value in outward.items() if has_text(value)}
    for phrase in record["held_phrases"]:
        if not has_text(phrase) or not normalized_words(phrase).strip():
            errors.append("Held phrases need meaningful wording.")
            continue
        for field, value in normalized.items():
            if normalized_words(phrase) in value:
                errors.append(f"Held wording appears in {field}.")

    for rule in record.get("held_claim_checks", []):
        rule_id = rule.get("id")
        groups = rule.get("groups")
        if not has_text(rule_id) or not isinstance(groups, list) or len(groups) < 2 or not all(
            isinstance(group, list) and group
            and all(has_text(term) and normalized_words(term).strip() for term in group)
            for group in groups
        ):
            errors.append("A held claim check needs an ID and two or more nonempty groups of terms.")
            continue
        for field, value in normalized.items():
            if all(any(normalized_words(term) in value for term in group) for group in groups):
                errors.append(f"Held claim pattern {rule_id} appears in {field}.")

    for item in record.get("held_items", []):
        reference = item.get("reference")
        if item.get("kind") not in ("url", "asset") or not has_text(reference) or not has_text(item.get("reason")):
            errors.append("A held item needs a URL or asset kind, reference and reason.")
            continue
        for field, value in outward.items():
            if has_text(value) and reference.casefold() in value.casefold():
                errors.append(f"Held {item['kind']} reference appears in {field}.")
    return errors


def check_result_files(record, directory):
    errors = []
    outward = {}
    for name in ("content-draft.md", "creative-brief.md"):
        path = directory / name
        content = path.read_text(encoding="utf-8") if path.is_file() else ""
        if not content.strip():
            errors.append(f"Missing or empty result file: {name}.")
        else:
            outward[name] = content
    return errors + check_holds(record, outward)


def export_handoff(record):
    keys = ("task_id", "version", "channel", "audience", "copy")
    creative = record["creative"]
    return {
        **{key: record[key] for key in keys},
        "use_scope": "internal-review",
        "cta": {key: record["cta"][key] for key in ("text", "state", "destination", "source_id")},
        "creative": {
            **{key: creative[key] for key in ("format", "direction", "on_asset_text", "accessibility")},
            "asset": {key: creative["asset"][key] for key in ("state", "reference", "rights_source_id")},
        },
        "review": {key: record["review"][key] for key in ("status", "reference")},
    }


def check(record, exported=None):
    errors = []
    cta = record["cta"]
    creative = record["creative"]
    asset = creative["asset"]
    review = record["review"]

    required = {
        "task ID": record["task_id"], "version": record["version"],
        "channel": record["channel"], "audience": record["audience"],
        "draft copy": record["copy"], "CTA": cta["text"],
        "creative format": creative["format"], "creative direction": creative["direction"],
        "accessibility plan": creative["accessibility"],
    }
    errors.extend(f"Missing {label}." for label, value in required.items() if not has_text(value))

    angles = record["angles"]
    if not isinstance(angles, list) or len(angles) != 2 or not all(has_text(angle) for angle in angles):
        errors.append("Provide two draft angles.")
    elif len({normalized_words(angle) for angle in angles}) != 2 or record["chosen_angle"] not in angles:
        errors.append("Provide two distinct angles and select one of them.")

    source_ids = set()
    for source in record["sources"]:
        source_id = source.get("id")
        if not has_text(source_id) or source_id in source_ids:
            errors.append("Every source needs a unique ID.")
        else:
            source_ids.add(source_id)
        if not has_text(source.get("locator")):
            errors.append(f"Missing source locator for {source_id or 'an unnamed source'}.")
    if not source_ids:
        errors.append("Provide the source used for this assignment.")
    for claim in record["claims"]:
        refs = claim["source_ids"]
        if not has_text(claim["text"]) or not refs or not set(refs) <= source_ids:
            errors.append("Each claim requires wording and known source IDs.")

    outward = {
        "draft": record["copy"], "CTA": cta["text"],
        "visual direction": creative["direction"], "on-asset text": creative["on_asset_text"],
        "accessibility copy": creative["accessibility"], "audience": record["audience"],
        "creative format": creative["format"], "CTA destination": cta["destination"],
        "asset reference": asset["reference"],
    }
    errors.extend(check_holds(record, outward))

    if has_text(record["copy"]) and has_text(cta["text"]):
        if normalized_words(record["copy"]).count(normalized_words(cta["text"])) != 1:
            errors.append("The finished copy must include the selected action once.")
    if has_text(record["copy"]):
        urls = {url.rstrip(".,;:!?") for url in re.findall(r"https?://[^\s<>\])]+", record["copy"])}
        allowed = {cta["destination"]} if cta["state"] == "confirmed-link" and has_text(cta["destination"]) else set()
        if urls - allowed:
            errors.append("Draft copy contains a URL outside the confirmed action.")

    if cta["state"] not in ("pending", "reply", "confirmed-link"):
        errors.append(f"Call to action state {cta['state']!r} is not allowed. Choose pending, reply or confirmed-link.")
    elif cta["state"] == "confirmed-link":
        destination = urlsplit(cta["destination"] or "")
        if destination.scheme not in ("http", "https") or not destination.netloc or cta["source_id"] not in source_ids:
            errors.append("A confirmed link needs a destination and a known source.")
    elif cta["destination"] is not None:
        errors.append("A pending or reply CTA must have an empty destination.")
    if cta["state"] == "reply" and cta["source_id"] not in source_ids:
        errors.append("A reply CTA needs the source that confirmed it.")

    if asset["state"] not in ("concept", "held", "cleared"):
        errors.append(f"Asset state {asset['state']!r} is not allowed. Choose concept, held or cleared.")
    elif asset["state"] == "cleared":
        if not has_text(asset["reference"]) or asset["rights_source_id"] not in source_ids:
            errors.append("A cleared asset needs a saved reference and a documented rights source.")
    elif asset["reference"] is not None or asset["rights_source_id"] is not None:
        errors.append("A concept or held asset cannot carry a file or rights reference.")

    review_fields = ("task_id", "version", "reviewer", "reference")
    if review["status"] == "pending":
        if any(review[field] is not None for field in review_fields):
            errors.append("A pending review cannot inherit an older review.")
    elif review["status"] in ("accepted", "changes-requested"):
        if (
            review["task_id"] != record["task_id"]
            or review["version"] != record["version"]
            or not has_text(review["reviewer"])
            or not has_text(review["reference"])
        ):
            errors.append("The review must name the reviewer and reference for this task and version.")
    else:
        errors.append(f"Review status {review['status']!r} is not allowed. Choose pending, accepted or changes-requested.")

    if exported is not None and exported != export_handoff(record):
        errors.append("The handoff differs from the saved review record.")
    return errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("record", type=Path)
    files = parser.add_mutually_exclusive_group()
    files.add_argument("--result-dir", type=Path, help="Folder with both Markdown deliverables. Defaults to the record folder.")
    files.add_argument("--record-only", action="store_true", help="Skip Markdown file checks for bundled JSON examples.")
    output = parser.add_mutually_exclusive_group()
    output.add_argument("--handoff", type=Path, help="Check an existing export.")
    output.add_argument("--write-handoff", type=Path, help="Write a new export without replacing files.")
    args = parser.parse_args()
    try:
        record = json.loads(args.record.read_text(encoding="utf-8"))
        exported = json.loads(args.handoff.read_text(encoding="utf-8")) if args.handoff else None
        errors = check(record, exported)
        if not args.record_only:
            errors.extend(check_result_files(record, args.result_dir or args.record.parent))
        if not errors and args.write_handoff:
            with args.write_handoff.open("x", encoding="utf-8") as target:
                json.dump(export_handoff(record), target, indent=2, ensure_ascii=False)
                target.write("\n")
    except KeyError as exc:
        print(f"Missing required record field: {exc.args[0]}.", file=sys.stderr)
        return 2
    except (OSError, ValueError, TypeError, AttributeError) as exc:
        print(f"Could not read or write the review files: {exc}", file=sys.stderr)
        return 2
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    checked = "review record and requested handoff" if args.record_only else "result files, review record and requested handoff"
    print(f"PASS: {checked}. Check copy quality, evidence and asset rights in review.")
    return 0


if __name__ == "__main__":
    sys.exit(main())

"""Statebase connector. All live requests use the documented Statebase HTTP API."""
import argparse
from getpass import getpass
from hashlib import sha256
import json
import os
from pathlib import Path
import re
import sys
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode
from urllib.request import HTTPRedirectHandler, Request, build_opener

API = "https://api.statebase.dev"
COLLECTION = "/fridayHandoffs"
OPERATION = "saveFridayHandoff"
WRAPPER = "statebase-handoff.v1"
LATER = ("crm-follow-up", "customer-success-support", "finance-operations", "marketing-analyst", "self-improvement")
ROLES = ("product-marketer", "creative-content", "prospecting-sales", *LATER)
NATIVE_FIELDS = {
    "product-marketer": {"audience", "positioning_draft", "claims", "cta", "approval_reference"},
    "creative-content": {"channel", "audience", "copy", "creative", "cta", "review"},
    "prospecting-sales": {"segment", "accounts", "sources", "research", "outreach", "review"},
}
FORMULA = "fridayHandoffs = APPEND(fridayHandoffs, {id: payload.id, body: payload.body})"
CONDITION = (
    "IS_STRING(payload.id) && LENGTH(payload.id) > 0 && IS_STRING(payload.body) && "
    "LENGTH(payload.body) > 0 && !ANY(fridayHandoffs, entry => entry.id == payload.id)"
)


class StorageError(Exception):
    pass


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


class Statebase:
    def __init__(self):
        self.opener = build_opener(NoRedirect())

    def request(self, method, route, *, key=None, body=None, replay_key=None):
        headers = {"Accept": "application/json"}
        if key:
            headers["Authorization"] = "Bearer " + key
        if body is not None:
            headers["Content-Type"] = "application/json"
        if replay_key:
            headers["Idempotency-Key"] = replay_key
        data = canonical(body).encode("utf-8") if body is not None else None
        req = Request(API + route, data=data, headers=headers, method=method)
        try:
            with self.opener.open(req, timeout=15) as response:
                result = json.load(response)
        except HTTPError as exc:
            if exc.code in (401, 403):
                raise StorageError(f"Statebase denied access (HTTP {exc.code}). Check the app key and exact grant.") from exc
            if exc.code == 429:
                raise StorageError("Statebase rate or usage limit reached. Keep the local handoff and retry when available.") from exc
            raise StorageError(f"Statebase request failed (HTTP {exc.code}). Check the documented operation and save locally.") from exc
        except (TimeoutError, URLError) as exc:
            raise StorageError("Statebase connection failed or timed out. Check the exact record before retrying a write.") from exc
        except ValueError as exc:
            raise StorageError("Statebase returned a response that is not JSON.") from exc
        if not isinstance(result, dict):
            raise StorageError("Statebase response is not a JSON object.")
        return result

    def load(self, key, pointer):
        if not isinstance(pointer, str) or not pointer.startswith("/") or pointer == "/":
            raise StorageError("Supply the approved non-root JSON path, such as /fridayHandoffs.")
        result = self.request("GET", "/load?" + urlencode({"path": pointer}), key=key)
        if "data" not in result:
            raise StorageError("Statebase load did not return data.")
        return result["data"]

    def insert(self, key, operation, identifier, body):
        replay_key = sha256((identifier + "\n" + body).encode("utf-8")).hexdigest()
        return self.request("POST", "/execute", key=key, replay_key=replay_key,
                            body={"name": operation, "payload": {"id": identifier, "body": body}})


def canonical(value):
    return json.dumps(value, ensure_ascii=True, sort_keys=True, separators=(",", ":"), allow_nan=False)


def read_json(path):
    with path.open(encoding="utf-8") as stream:
        return json.load(stream)


def write_result(path, value):
    with path.open("x", encoding="utf-8") as stream:
        json.dump(value, stream, ensure_ascii=False, indent=2)
        stream.write("\n")


def native_identity(role, handoff):
    if not isinstance(handoff, dict):
        raise StorageError("The handoff must be a JSON object exported by the source role.")
    if role in NATIVE_FIELDS:
        if not NATIVE_FIELDS[role].issubset(handoff):
            raise StorageError(f"Export the handoff in the {role} guide's native format first.")
    elif handoff.get("contract") != f"friday.{role}.v1" or not isinstance(handoff.get("data"), dict):
        raise StorageError(f"Expected a {role} handoff with its original contract and data.")
    if role == "product-marketer":
        return handoff.get("task_id"), handoff.get("brief_version"), handoff.get("status"), handoff.get("scope")
    review = handoff.get("review")
    if not isinstance(review, dict):
        raise StorageError("The native handoff needs its original review record.")
    return handoff.get("task_id"), handoff.get("version"), review.get("status"), handoff.get("use_scope")


def verify_native(role, task_id, version, handoff):
    actual_task, actual_version, review, scope = native_identity(role, handoff)
    if (actual_task, actual_version) != (task_id, version):
        raise StorageError("Handoff task ID or version differs from the assignment.")
    if review not in ("pending", "accepted", "approved", "changes-requested", "revision-requested", "rejected"):
        raise StorageError("The handoff needs a recognized review state.")
    if not isinstance(scope, str) or not scope.strip():
        raise StorageError("The handoff needs its original use scope.")
    return review, scope


def identifier(project, role, task_id, version):
    values = (project, role, task_id, version)
    if any(not isinstance(value, str) or not re.fullmatch(r"[A-Za-z0-9_-]+", value) for value in values):
        raise StorageError("Project, role, task ID and version use letters, numbers, hyphens or underscores.")
    return "/".join(values)


def find_record(api, key, collection, record_id):
    entries = api.load(key, collection)
    if not isinstance(entries, list):
        raise StorageError("The kit handoff collection is missing or has a different shape. Use an exact existing record path.")
    candidates = [entry for entry in entries if isinstance(entry, dict) and entry.get("id") == record_id]
    if not candidates:
        return None
    if len(candidates) != 1 or not isinstance(candidates[0].get("body"), str):
        raise StorageError("Saved record is duplicated or malformed. Ask the owner to inspect it.")
    return candidates[0]["body"]


def read_record(api, key, collection, project, role, task_id, version):
    record_id = identifier(project, role, task_id, version)
    body = find_record(api, key, collection, record_id)
    if body is None:
        raise StorageError("The exact assigned handoff was not found. Confirm its ID or use the exported file.")
    envelope = json.loads(body)
    if not isinstance(envelope, dict):
        raise StorageError("Saved handoff has an invalid transport record. Use the approved original file.")
    if (envelope.get("contract"), envelope.get("project"), envelope.get("role")) != (WRAPPER, project, role):
        raise StorageError("The saved handoff does not match the requested project or role.")
    if (envelope.get("task_id"), envelope.get("version")) != (task_id, version):
        raise StorageError("Stored transport metadata differs from the assignment.")
    handoff = envelope.get("handoff")
    review, scope = verify_native(role, task_id, version, handoff)
    if (envelope.get("review_status"), envelope.get("use_scope")) != (review, scope):
        raise StorageError("The stored review fields differ from the native handoff.")
    return handoff


def publish(api, key, collection, operation, project, role, task_id, version, handoff, approval_ref, allow_pending):
    review, scope = verify_native(role, task_id, version, handoff)
    if not approval_ref.strip():
        raise StorageError("Record the owner's approval to transfer this handoff.")
    if review not in ("accepted", "approved") and not (review == "pending" and allow_pending):
        raise StorageError("Transfer needs an accepted handoff, or explicit owner approval to share a pending draft as context.")
    record_id = identifier(project, role, task_id, version)
    envelope = {"contract": WRAPPER, "role": role, "project": project, "task_id": task_id, "version": version,
                "review_status": review, "use_scope": scope, "handoff": handoff}
    body = canonical(envelope)
    existing = find_record(api, key, collection, record_id)
    if existing == body:
        return "The same handoff is already saved."
    if existing is not None:
        raise StorageError("This version already has different content. Save a new version instead.")
    result = api.insert(key, operation, record_id, body)
    saved = find_record(api, key, collection, record_id)
    if saved == body:
        return "Handoff saved and read back." if result.get("applied") is True else "The same handoff was found on read-back."
    if saved is not None:
        raise StorageError("A different handoff occupies this version. Save a new version instead.")
    raise StorageError("Statebase did not confirm the handoff. Keep the original file and inspect before retrying.")


def private_key(prompt, variable=None):
    value = os.environ.get(variable) if variable else None
    if not value:
        if not sys.stdin.isatty():
            raise StorageError("No safe credential binding is available. Use a private owner-run command or the file route.")
        value = getpass(prompt)
    if not value.strip():
        raise StorageError("No credential supplied. Use approved storage or the file route.")
    return value.strip()


def require_private_terminal():
    if not sys.stdout.isatty() or not sys.stdin.isatty():
        raise StorageError("Run owner setup directly in a private terminal, outside the AI tool and without recording.")


def setup(api, action):
    require_private_terminal()
    if action == "create":
        result = api.request("POST", "/stores", body={"data": {"fridayHandoffs": []}})
        if not isinstance(result.get("key"), str) or not result["key"]:
            raise StorageError("No starter key returned. Inspect the request before starting again.")
        print("Save this starter key privately for the claim step:", result["key"])
    elif action == "claim":
        starter = private_key("Starter key: ")
        result = api.request("POST", "/claim", key=starter,
                             body={"mode": "allowlist", "allowedOrigins": ["http://localhost:3000"]})
        if not result.get("token") or not result.get("childToken"):
            raise StorageError("Claim did not return both keys. Check the claim before starting again.")
        print("Save the private owner key in your password manager:", result["token"])
        print("Save the scoped app key in your approved secret store:", result["childToken"])
    else:
        owner = private_key("Private owner key: ")
        child = private_key("App key for the new kit store: ")
        listing = api.request("POST", "/children/load", key=owner, body={"childToken": child, "path": COLLECTION})
        if listing.get("data") != []:
            raise StorageError("Configure only a new kit store with its empty handoff list. Existing stores use their approved setup.")
        api.request("POST", "/children/formulas", key=owner, body={
            "childToken": child, "name": OPERATION, "formula": FORMULA, "condition": CONDITION,
            "grant": {"execute": True, "read": [COLLECTION]},
        })
        if api.load(child, COLLECTION) != []:
            raise StorageError("The scoped app key could not confirm the new store's empty handoff list.")
        print("Setup can read the new handoff list. Verify the write with an approved fictional handoff.")


def identity_args(parser, project=False):
    if project:
        parser.add_argument("--project", required=True)
    parser.add_argument("--role", required=True, choices=ROLES)
    parser.add_argument("--task-id", required=True)
    parser.add_argument("--version", required=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="action", required=True)
    owner = sub.add_parser("setup", help="Run only in the owner’s private terminal for a new practice store.")
    owner.add_argument("step", choices=("create", "claim", "configure"))
    probe = sub.add_parser("check-access")
    probe.add_argument("--path", default=COLLECTION)
    raw = sub.add_parser("read-json", help="Copy approved data at an exact path for mapping into role evidence.")
    raw.add_argument("--path", required=True)
    raw.add_argument("--output", type=Path, required=True)
    direct = sub.add_parser("read-existing")
    identity_args(direct)
    direct.add_argument("--path", required=True)
    direct.add_argument("--output", type=Path, required=True)
    fetch = sub.add_parser("read-handoff")
    identity_args(fetch, project=True)
    fetch.add_argument("--collection", default=COLLECTION)
    fetch.add_argument("--output", type=Path, required=True)
    save = sub.add_parser("save-handoff")
    identity_args(save, project=True)
    save.add_argument("--input", type=Path, required=True)
    save.add_argument("--approval-ref", required=True)
    save.add_argument("--allow-pending", action="store_true", help="Only for owner-approved sharing as pending context.")
    save.add_argument("--collection", default=COLLECTION)
    save.add_argument("--operation", default=OPERATION)
    args = parser.parse_args()
    api = Statebase()
    try:
        if args.action == "setup":
            setup(api, args.step)
            return 0
        key = private_key("Scoped Statebase app key: ", "STATEBASE_APP_KEY")
        if args.action == "check-access":
            if api.load(key, args.path) is None:
                raise StorageError("The approved path is empty. Confirm the path or ask for an existing record.")
            print("The approved path could be opened.")
        elif args.action == "read-json":
            data = api.load(key, args.path)
            if data is None:
                raise StorageError("The approved path is empty. Ask the owner for the exact record.")
            write_result(args.output, data)
            print("Saved the assigned JSON for owner-approved field mapping.")
        elif args.action == "read-existing":
            data = api.load(key, args.path)
            if isinstance(data, dict) and data.get("contract") == WRAPPER:
                if data.get("role") != args.role or (data.get("task_id"), data.get("version")) != (args.task_id, args.version):
                    raise StorageError("Stored transport metadata differs from the requested role or assignment.")
                native = data.get("handoff")
                if verify_native(args.role, args.task_id, args.version, native) != (data.get("review_status"), data.get("use_scope")):
                    raise StorageError("Stored review fields differ from the native handoff.")
                data = native
            verify_native(args.role, args.task_id, args.version, data)
            write_result(args.output, data)
            print("Opened the assigned version and saved its native handoff.")
        elif args.action == "read-handoff":
            data = read_record(api, key, args.collection, args.project, args.role, args.task_id, args.version)
            write_result(args.output, data)
            print("Opened the assigned version and saved its native handoff.")
        else:
            print(publish(api, key, args.collection, args.operation, args.project, args.role,
                          args.task_id, args.version, read_json(args.input), args.approval_ref, args.allow_pending))
    except (StorageError, OSError, ValueError, TypeError) as exc:
        print(f"Storage check blocked. {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

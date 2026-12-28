import argparse
import copy
import csv
import json
import os
import sys

from datetime import datetime, timezone
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
STATE_FILE = ROOT / "runtime/state.json"
AUDIT_FILE = ROOT / "runtime/audit.jsonl"


def timestamp():
    return datetime.now(timezone.utc).isoformat()


def read_csv(path):
    with path.open(newline="", encoding="utf-8") as file:
        return list(csv.DictReader(file))


def read_json(path):
    with path.open(encoding="utf-8") as file:
        return json.load(file)


def load_state():
    if STATE_FILE.exists():
        return read_json(STATE_FILE)

    return {
        "accounts": {},
        "processed_requests": []
    }


def save_state(state):
    STATE_FILE.parent.mkdir(
        parents=True, exist_ok=True, mode=0o700
    )

    temporary = STATE_FILE.with_suffix(".tmp")

    with temporary.open("w", encoding="utf-8") as file:
        json.dump(state, file, indent=2)

    temporary.chmod(0o600)
    temporary.replace(STATE_FILE)


def audit(request, result, details):
    AUDIT_FILE.parent.mkdir(
        parents=True, exist_ok=True, mode=0o700
    )

    event = {
        "timestamp": timestamp(),
        "request_id": request["request_id"],
        "employee_id": request["employee_id"],
        "action": request["action"],
        "approved_by": request["approved_by"],
        "result": result,
        "details": details
    }

    with AUDIT_FILE.open("a", encoding="utf-8") as file:
        file.write(json.dumps(event) + "\n")

    AUDIT_FILE.chmod(0o600)


def validate_request(request, employees, roles):
    employee_id = request["employee_id"]
    action = request["action"]

    if employee_id not in employees:
        raise ValueError("Unknown employee")

    if action not in {"joiner", "mover", "leaver"}:
        raise ValueError("Unsupported lifecycle action")

    if request["approval_status"] != "approved":
        raise ValueError("Request is not approved")

    if not request["approved_by"].strip():
        raise ValueError("Approver is missing")

    if not request["requested_by"].strip():
        raise ValueError("Requester is missing")

    if request["approved_by"] == request["requested_by"]:
        raise ValueError("Self-approval is prohibited")

    authorized_approvers = {
        employee["manager_id"]
        for employee in employees.values()
    }

    if request["approved_by"] not in authorized_approvers:
        raise ValueError("Unrecognized approver")

    employee = employees[employee_id]

    if action == "joiner":
        if request["target_role"] != employee["role"]:
            raise ValueError("Role conflicts with HR record")

    if action in {"joiner", "mover"}:
        if request["target_role"] not in roles:
            raise ValueError("Unknown target role")


def reconcile_access(account, policy):
    old_groups = set(account["groups"])
    new_groups = set(policy["groups"])

    old_apps = set(account["applications"])
    new_apps = set(policy["applications"])

    changes = {
        "groups_added": sorted(new_groups - old_groups),
        "groups_removed": sorted(old_groups - new_groups),
        "apps_added": sorted(new_apps - old_apps),
        "apps_removed": sorted(old_apps - new_apps)
    }

    account["groups"] = sorted(new_groups)
    account["applications"] = sorted(new_apps)

    account["sessions"] = [
        session
        for session in account["sessions"]
        if session["application"] in new_apps
    ]

    return changes


def apply_request(state, request, employees, roles):
    request_id = request["request_id"]
    employee_id = request["employee_id"]
    action = request["action"]

    if request_id in state["processed_requests"]:
        return "skipped", {"reason": "Already processed"}

    validate_request(request, employees, roles)

    accounts = state["accounts"]
    employee = employees[employee_id]

    if action == "joiner":
        if employee_id in accounts:
            raise ValueError("Identity already exists")

        policy = roles[request["target_role"]]

        accounts[employee_id] = {
            "email": employee["email"],
            "role": request["target_role"],
            "department": policy["department"],
            "status": "active",
            "groups": [],
            "applications": [],
            "sessions": [],
            "hardware": {
                "asset_id": f"LAPTOP-{employee_id}",
                "status": "issued"
            },
            "data_status": "active"
        }

        details = reconcile_access(
            accounts[employee_id], policy
        )

    elif action == "mover":
        if employee_id not in accounts:
            raise ValueError("Identity does not exist")

        account = accounts[employee_id]

        if account["status"] != "active":
            raise ValueError("Identity is not active")

        policy = roles[request["target_role"]]

        details = reconcile_access(account, policy)

        account["role"] = request["target_role"]
        account["department"] = policy["department"]

    else:
        if employee_id not in accounts:
            raise ValueError("Identity does not exist")

        account = accounts[employee_id]

        details = {
            "groups_removed": account["groups"].copy(),
            "apps_removed": account["applications"].copy(),
            "sessions_revoked": len(account["sessions"])
        }

        account["status"] = "suspended"
        account["groups"] = []
        account["applications"] = []
        account["sessions"] = []
        account["hardware"]["status"] = "return_pending"
        account["data_status"] = "retention_pending"

    state["processed_requests"].append(request_id)

    return "success", details


def verify_offboarding(state, employee_id):
    account = state["accounts"][employee_id]

    return {
        "identity_suspended":
            account["status"] == "suspended",
        "no_groups":
            not account["groups"],
        "no_applications":
            not account["applications"],
        "no_sessions":
            not account["sessions"],
        "data_preserved":
            account["data_status"] in {
                "retention_pending", "retained"
            },
        "hardware_returned":
            account["hardware"]["status"] == "returned"
    }


def main():
    os.umask(0o077)

    parser = argparse.ArgumentParser(
        description="Employee lifecycle automation"
    )

    parser.add_argument("--request")
    parser.add_argument("--all", action="store_true")
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--verify")

    args = parser.parse_args()

    if sum(bool(value) for value in (
        args.request, args.all, args.verify
    )) != 1:
        parser.error(
            "Select exactly one: --request, --all or --verify"
        )

    employees = {
        employee["employee_id"]: employee
        for employee in read_csv(
            ROOT / "data/employees.csv"
        )
    }

    roles = read_json(ROOT / "config/roles.json")
    state = load_state()

    if args.verify:
        if args.verify not in state["accounts"]:
            parser.error("Employee identity not found")

        checks = verify_offboarding(state, args.verify)

        print(json.dumps(checks, indent=2))

        return 0 if all(checks.values()) else 1

    requests = read_csv(ROOT / "data/requests.csv")

    if args.request:
        requests = [
            request for request in requests
            if request["request_id"] == args.request
        ]

        if not requests:
            parser.error("Request not found")

    rejected = False

    for request in requests:
        candidate = copy.deepcopy(state)

        try:
            result, details = apply_request(
                candidate, request, employees, roles
            )

            if result == "success":
                if not args.dry_run:
                    save_state(candidate)

                state = candidate

        except ValueError as error:
            result = "rejected"
            details = {"reason": str(error)}
            rejected = True

        if not args.dry_run:
            audit(request, result, details)

        prefix = "[DRY RUN] " if args.dry_run else ""

        print(
            f"{prefix}{request['request_id']}: "
            f"{result.upper()}"
        )

        print(json.dumps(details, indent=2))

    return 1 if rejected else 0


if __name__ == "__main__":
    sys.exit(main())

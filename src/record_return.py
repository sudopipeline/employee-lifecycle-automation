import argparse
import os

from src.lifecycle import load_state, save_state, audit


def main():
    os.umask(0o077)

    parser = argparse.ArgumentParser(
        description="Record verified simulated hardware recovery"
    )

    parser.add_argument("employee_id")
    parser.add_argument("--ticket", required=True)

    args = parser.parse_args()

    if not args.ticket.strip():
        parser.error("A valid ticket reference is required")

    state = load_state()

    account = state["accounts"].get(args.employee_id)

    if account is None:
        parser.error("Employee account not found")

    if account["status"] != "suspended":
        parser.error("Employee identity is not suspended")

    hardware = account.get("hardware", {})

    if hardware.get("status") == "returned":
        print("Hardware return already recorded")
        return

    if hardware.get("status") != "return_pending":
        parser.error("Hardware is not awaiting return")

    hardware["status"] = "returned"

    save_state(state)

    request = {
        "request_id": args.ticket,
        "employee_id": args.employee_id,
        "action": "hardware_return",
        "approved_by": "manual-lab-verification",
    }

    audit(
        request,
        "success",
        {
            "ticket_reference": args.ticket,
            "hardware_status": "returned",
            "verification": "manual_glpi_reconciliation",
        },
    )

    print(f"Employee: {args.employee_id}")
    print(f"Ticket reference: {args.ticket}")
    print("Hardware status: returned")
    print("Reconciliation completed")


if __name__ == "__main__":
    main()

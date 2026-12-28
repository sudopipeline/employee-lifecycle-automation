import hmac
import os
import threading

from flask import Flask, jsonify, request

from src.lifecycle import (
    ROOT,
    apply_request,
    audit,
    load_state,
    read_csv,
    read_json,
    save_state,
    verify_offboarding
)


app = Flask(__name__)
lock = threading.Lock()

API_TOKEN = os.environ.get("LIFECYCLE_API_TOKEN")

if not API_TOKEN:
    raise RuntimeError("API token is not configured")


@app.before_request
def authenticate():
    if request.path == "/health":
        return None

    supplied = request.headers.get("Authorization", "")
    expected = f"Bearer {API_TOKEN}"

    if not hmac.compare_digest(supplied, expected):
        return jsonify({"error": "Unauthorized"}), 401


@app.get("/health")
def health():
    return jsonify({"status": "healthy"})


@app.get("/employees/<employee_id>")
def get_employee(employee_id):
    with lock:
        account = load_state()["accounts"].get(employee_id)

    if account is None:
        return jsonify({"error": "Employee not found"}), 404

    return jsonify(account)


@app.post("/requests/<request_id>")
def process_request(request_id):
    requests = read_csv(ROOT / "data/requests.csv")

    lifecycle_request = next(
        (
            item for item in requests
            if item["request_id"] == request_id
        ),
        None
    )

    if lifecycle_request is None:
        return jsonify({"error": "Request not found"}), 404

    employees = {
        item["employee_id"]: item
        for item in read_csv(ROOT / "data/employees.csv")
    }

    roles = read_json(ROOT / "config/roles.json")

    with lock:
        state = load_state()

        try:
            result, details = apply_request(
                state, lifecycle_request, employees, roles
            )

            if result == "success":
                save_state(state)

            audit(lifecycle_request, result, details)

        except ValueError as error:
            details = {"reason": str(error)}

            audit(lifecycle_request, "rejected", details)

            return jsonify(details), 409

    return jsonify({
        "result": result,
        "details": details
    })


@app.get("/employees/<employee_id>/offboarding")
def offboarding(employee_id):
    with lock:
        state = load_state()

        if employee_id not in state["accounts"]:
            return jsonify({"error": "Employee not found"}), 404

        checks = verify_offboarding(state, employee_id)

    return jsonify(checks)


if __name__ == "__main__":
    os.umask(0o077)

    app.run(
        host="127.0.0.1",
        port=5000,
        debug=False
    )

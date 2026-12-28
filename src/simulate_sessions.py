from src.lifecycle import load_state, save_state

state = load_state()

account = state["accounts"]["EMP002"]

if account["status"] != "active":
    raise ValueError("Employee is not active")

account["sessions"] = [
    {
        "session_id": "SIM-SESSION-001",
        "application": "workspace"
    },
    {
        "session_id": "SIM-SESSION-002",
        "application": "accounting"
    }
]

save_state(state)

print("Two fictional sessions created.")

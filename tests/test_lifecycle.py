import copy
import unittest

from src.lifecycle import (
    ROOT,
    apply_request,
    read_csv,
    read_json,
    verify_offboarding
)


class LifecycleTests(unittest.TestCase):

    def setUp(self):
        self.employees = {
            item["employee_id"]: item
            for item in read_csv(
                ROOT / "data/employees.csv"
            )
        }

        self.roles = read_json(
            ROOT / "config/roles.json"
        )

        self.requests = {
            item["request_id"]: item
            for item in read_csv(
                ROOT / "data/requests.csv"
            )
        }

        self.state = {
            "accounts": {},
            "processed_requests": []
        }

    def execute(self, request_id):
        return apply_request(
            self.state,
            self.requests[request_id],
            self.employees,
            self.roles
        )

    def test_joiner(self):
        self.execute("REQ001")

        account = self.state["accounts"]["EMP001"]

        self.assertEqual(account["status"], "active")
        self.assertIn("github", account["applications"])

    def test_duplicate_request(self):
        self.execute("REQ001")

        before = copy.deepcopy(self.state)

        result, _ = self.execute("REQ001")

        self.assertEqual(result, "skipped")
        self.assertEqual(before, self.state)

    def test_mover(self):
        self.execute("REQ001")
        self.execute("REQ006")

        account = self.state["accounts"]["EMP001"]

        self.assertNotIn("github", account["applications"])
        self.assertNotIn("engineering", account["groups"])
        self.assertIn("glpi", account["applications"])

    def test_leaver(self):
        self.execute("REQ002")
        self.execute("REQ007")

        account = self.state["accounts"]["EMP002"]

        self.assertEqual(account["status"], "suspended")
        self.assertEqual(account["groups"], [])
        self.assertEqual(account["applications"], [])

    def test_session_revocation(self):
        self.execute("REQ002")

        account = self.state["accounts"]["EMP002"]

        account["sessions"] = [
            {
                "session_id": "TEST-SESSION",
                "application": "workspace"
            }
        ]

        self.execute("REQ007")

        self.assertEqual(
            self.state["accounts"]["EMP002"]["sessions"],
            []
        )

    def test_pending_approval(self):
        self.execute("REQ003")

        before = copy.deepcopy(self.state)

        with self.assertRaises(ValueError):
            self.execute("REQ008")

        self.assertEqual(before, self.state)

    def test_self_approval(self):
        self.execute("REQ004")

        before = copy.deepcopy(self.state)

        with self.assertRaises(ValueError):
            self.execute("REQ009")

        self.assertEqual(before, self.state)

    def test_unknown_employee(self):
        request = self.requests["REQ001"].copy()
        request["employee_id"] = "EMP999"

        with self.assertRaises(ValueError):
            apply_request(
                self.state,
                request,
                self.employees,
                self.roles
            )

    def test_unknown_role(self):
        request = self.requests["REQ001"].copy()
        request["target_role"] = "unknown-role"

        with self.assertRaises(ValueError):
            apply_request(
                self.state,
                request,
                self.employees,
                self.roles
            )

    def test_hardware_pending(self):
        self.execute("REQ002")
        self.execute("REQ007")

        checks = verify_offboarding(
            self.state, "EMP002"
        )

        self.assertFalse(checks["hardware_returned"])

    def test_residual_permissions(self):
        self.execute("REQ002")
        self.execute("REQ007")

        account = self.state["accounts"]["EMP002"]
        account["applications"].append("accounting")

        checks = verify_offboarding(
            self.state, "EMP002"
        )

        self.assertFalse(checks["no_applications"])


if __name__ == "__main__":
    unittest.main()

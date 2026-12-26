import unittest

from src.providers.local import LocalIdentityProvider
from src.providers.google_workspace import GoogleWorkspaceProvider


class TestLocalProvider(unittest.TestCase):

    def setUp(self):
        self.provider = LocalIdentityProvider()
        self.email = "jordan.lee@example.com"
        self.group = "engineering@example.com"

        self.provider.create_user(
            self.email, "Jordan", "Lee"
        )

    def test_create_user(self):
        self.assertFalse(
            self.provider.users[self.email]["suspended"]
        )

    def test_duplicate_user(self):
        with self.assertRaises(ValueError):
            self.provider.create_user(
                self.email, "Jordan", "Lee"
            )

    def test_assign_group(self):
        self.provider.assign_group(self.email, self.group)

        self.assertIn(
            self.group,
            self.provider.users[self.email]["groups"]
        )

    def test_duplicate_membership(self):
        self.provider.assign_group(self.email, self.group)
        self.provider.assign_group(self.email, self.group)

        self.assertEqual(
            self.provider.users[self.email]["groups"],
            [self.group]
        )

    def test_remove_group(self):
        self.provider.assign_group(self.email, self.group)
        self.provider.remove_group(self.email, self.group)

        self.assertNotIn(
            self.group,
            self.provider.users[self.email]["groups"]
        )

    def test_suspend_user(self):
        self.provider.suspend_user(self.email)

        self.assertTrue(
            self.provider.users[self.email]["suspended"]
        )

    def test_revoke_sessions(self):
        self.provider.revoke_sessions(self.email)

        self.assertEqual(
            self.provider.users[self.email]["sessions"],
            []
        )


class TestGoogleWorkspaceProvider(unittest.TestCase):

    def setUp(self):
        self.provider = GoogleWorkspaceProvider()
        self.email = "jordan.lee@example.com"
        self.group = "engineering@example.com"

    def test_suspend_request(self):
        request = self.provider.suspend_user(self.email)

        self.assertEqual(request["method"], "PUT")
        self.assertEqual(
            request["body"],
            {"suspended": True}
        )
        self.assertFalse(request["executed"])

    def test_remove_group_request(self):
        request = self.provider.remove_group(
            self.email, self.group
        )

        self.assertEqual(request["method"], "DELETE")
        self.assertIn("/members/", request["url"])
        self.assertFalse(request["executed"])

    def test_signout_request(self):
        request = self.provider.revoke_sessions(self.email)

        self.assertEqual(request["method"], "POST")
        self.assertTrue(
            request["url"].endswith("/signOut")
        )
        self.assertFalse(request["executed"])


if __name__ == "__main__":
    unittest.main()

from .base import IdentityProvider


class LocalIdentityProvider(IdentityProvider):

    def __init__(self):
        self.users = {}

    def create_user(self, email, first_name, last_name):
        if email in self.users:
            raise ValueError("User already exists")

        self.users[email] = {
            "first_name": first_name,
            "last_name": last_name,
            "suspended": False,
            "groups": [],
            "sessions": ["simulated-session"]
        }

        return self.users[email]

    def assign_group(self, email, group):
        groups = self.users[email]["groups"]

        if group not in groups:
            groups.append(group)

        return self.users[email]

    def remove_group(self, email, group):
        groups = self.users[email]["groups"]

        if group in groups:
            groups.remove(group)

        return self.users[email]

    def suspend_user(self, email):
        self.users[email]["suspended"] = True
        return self.users[email]

    def revoke_sessions(self, email):
        self.users[email]["sessions"] = []
        return self.users[email]

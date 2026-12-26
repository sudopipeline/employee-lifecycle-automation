from urllib.parse import quote
from .base import IdentityProvider


class GoogleWorkspaceProvider(IdentityProvider):

    BASE_URL = "https://admin.googleapis.com/admin/directory/v1"

    def _request(self, method, path, body=None):
        request = {
            "provider": "google_workspace",
            "mode": "dry_run",
            "method": method,
            "url": f"{self.BASE_URL}{path}",
            "executed": False
        }

        if body is not None:
            request["body"] = body

        return request

    def create_user(self, email, first_name, last_name):
        return self._request(
            "POST",
            "/users",
            {
                "primaryEmail": email,
                "name": {
                    "givenName": first_name,
                    "familyName": last_name
                }
            }
        )

    def assign_group(self, email, group):
        group_key = quote(group, safe="")

        return self._request(
            "POST",
            f"/groups/{group_key}/members",
            {
                "email": email,
                "role": "MEMBER"
            }
        )

    def remove_group(self, email, group):
        group_key = quote(group, safe="")
        user_key = quote(email, safe="")

        return self._request(
            "DELETE",
            f"/groups/{group_key}/members/{user_key}"
        )

    def suspend_user(self, email):
        user_key = quote(email, safe="")

        return self._request(
            "PUT",
            f"/users/{user_key}",
            {"suspended": True}
        )

    def revoke_sessions(self, email):
        user_key = quote(email, safe="")

        return self._request(
            "POST",
            f"/users/{user_key}/signOut"
        )

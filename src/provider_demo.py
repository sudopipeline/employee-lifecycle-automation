import json

from src.providers.local import LocalIdentityProvider
from src.providers.google_workspace import GoogleWorkspaceProvider


def main():

    email = "jordan.lee@example.com"
    engineering = "engineering@example.com"
    operations = "operations@example.com"

    local = LocalIdentityProvider()
    google = GoogleWorkspaceProvider()

    print("=== LOCAL IDENTITY LIFECYCLE ===")

    local.create_user(email, "Jordan", "Lee")
    local.assign_group(email, engineering)

    print("\n[JOINER]")
    print(json.dumps(local.users[email], indent=2))

    local.remove_group(email, engineering)
    local.assign_group(email, operations)

    print("\n[MOVER]")
    print(json.dumps(local.users[email], indent=2))

    local.suspend_user(email)
    local.remove_group(email, operations)
    local.revoke_sessions(email)

    print("\n[LEAVER]")
    print(json.dumps(local.users[email], indent=2))

    print("\n=== GOOGLE WORKSPACE DRY RUN ===")

    requests = [
        google.suspend_user(email),
        google.remove_group(email, operations),
        google.revoke_sessions(email)
    ]

    for request in requests:
        print(json.dumps(request, indent=2))


if __name__ == "__main__":
    main()

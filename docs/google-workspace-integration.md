# Google Workspace Identity Administration

## Objective

Develop a provider-based identity administration
component for employee lifecycle automation.

## Environment

- Ubuntu Server
- Python standard library
- Local simulated identity provider
- Google Workspace dry-run request planner
- Python unittest

## Supported Operations

- Identity creation
- Group assignment
- Group removal
- Account suspension
- Session revocation

## Architecture

An abstract identity provider interface defines
common administrative operations.

The local provider maintains fictional identities
in memory.

The Google Workspace provider constructs Directory
API request plans without executing network requests.

## Authentication Design

Future live integration requires OAuth authorization,
appropriate scopes and administrative privileges.

No real credentials are used in this laboratory.

## Testing

Run:

python -m unittest discover -s tests -p 'test_identity_providers.py' -v

Expected result: 10 passing tests.

## Security

- Least privilege
- Credential protection
- Idempotent membership operations
- Explicit dry-run behavior
- Fictional employee information

## Limitations

No live Google Workspace operations are performed.

The local provider is an independent simulation
and does not modify persistent lifecycle records.

The user creation request is incomplete for live
provisioning.

Data retention, third-party SaaS deprovisioning
and OAuth grant revocation are not implemented.

Production use would require persistent storage,
input validation, authorization, audit logging,
error handling and a consistent result contract.

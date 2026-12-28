
# Security Threat Model

## Scope

This threat model evaluates security risks associated with
the employee lifecycle automation laboratory, its REST API,
identity provider simulation, GLPI environment and public
repository.

## Protected Assets

- Employee identity records
- Role-based access policies
- Application entitlements
- Simulated session information
- Lifecycle approval records
- API authentication credentials
- GLPI database credentials
- Hardware inventory
- Audit records
- SSH private keys

## Trust Boundaries

| Boundary | Security consideration |
|---|---|
| Workstation to Linux server | SSH authentication |
| API client to REST API | Bearer token authentication |
| Lifecycle engine to identity provider | Authorized lifecycle operations |
| GLPI to MariaDB | Dedicated database credentials |
| Local repository to GitHub | Sanitization and secret scanning |

## Threat Analysis

| Category | Threat | Proposed or implemented control |
|---|---|---|
| Spoofing | Unauthorized API requests | Bearer token validation |
| Tampering | Unauthorized lifecycle changes | Approval validation and restricted access |
| Repudiation | Untraceable lifecycle operations | Audit records |
| Information disclosure | Credentials committed to Git | Git exclusions and secret scanning |
| Denial of service | Excessive API requests | Rate limiting recommended |
| Elevation of privilege | Excessive role assignments | Role-based access policies |
| Information disclosure | Residual employee access | Offboarding verification |
| Tampering | Duplicate lifecycle execution | Idempotency controls |

## Security Control Objectives

- Reject unauthorized lifecycle requests.
- Prevent self-approval.
- Enforce approved role mappings.
- Remove obsolete access during department transfers.
- Suspend identities during offboarding.
- Detect residual application permissions.
- Revoke simulated sessions.
- Identify incomplete hardware recovery.
- Prevent publication of actual credentials.

## Residual Risks

The laboratory does not demonstrate production-grade identity
federation, centralized secrets management, distributed locking,
immutable audit storage or enterprise session enforcement.

The local identity provider is a simulation and does not modify
real external identity systems.

Bearer token authentication alone does not provide comprehensive
production authorization, token rotation or identity federation.

## Risk Management

Identified risks are recorded in the accompanying risk register.

[Risk Register](risk-register.csv)

## Assessment Method

Security controls should be evaluated through automated tests,
manual verification, dependency auditing, secret scanning and
review of operational evidence.

A control must not be classified as verified solely because
it appears in the design documentation.

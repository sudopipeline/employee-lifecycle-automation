
# Operational Runbooks

## Purpose

This directory contains operational procedures for supporting the
employee lifecycle management and automation laboratory.

The runbooks provide a centralized reference for routine lifecycle
operations, incident investigation, recovery and verification.

## Runbook Inventory

| Runbook | Operational purpose |
|---|---|
| [Employee Onboarding](employee-onboarding.md) | Provision employee identities and role-based access |
| [Department Transfer](department-transfer.md) | Remove obsolete permissions and assign approved access |
| [Employee Offboarding](employee-offboarding.md) | Suspend identities and revoke access |
| [Hardware Recovery](hardware-recovery.md) | Recover and reconcile assigned employee equipment |
| [API Troubleshooting](api-troubleshooting.md) | Investigate REST API and authentication failures |
| [Partial Failure Recovery](partial-failure-recovery.md) | Investigate and recover incomplete lifecycle operations |

## Operational Principles

- Validate authorization before executing lifecycle changes.
- Review the current employee state before making modifications.
- Apply least privilege.
- Preserve relevant audit evidence.
- Verify the resulting state after each operation.
- Escalate unresolved security or operational failures.
- Avoid closing requests with outstanding obligations.

## Validation

From the project root, execute:

```bash
python scripts/validate_runbooks.py
```

The validator checks the existence, readability and basic Markdown
structure of the six required runbooks.

Structural validation does not replace practical testing or technical
review of the documented procedures.

## Scope

These runbooks support a simulated enterprise laboratory.
They are not approved production operating procedures.

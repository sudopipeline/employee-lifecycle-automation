
# GLPI Hardware Recovery and Lifecycle Reconciliation

## Purpose

This document describes the simulated recovery of employee
hardware during the offboarding process.

## Scenario

| Attribute | Value |
|---|---|
| Organization | Northstar Systems |
| Employee | Jordan Lee |
| Employee identifier | EMP002 |
| Lifecycle request | REQ007 |
| Assigned asset | LAPTOP-EMP002 |

All employee and organizational information is fictional.

## Recovery Workflow

```mermaid
flowchart TD
    A[Approved Offboarding]
    B[Suspend Employee Identity]
    C[Revoke Access and Sessions]
    D[Mark Hardware Return Pending]
    E[Simulate Physical Recovery]
    F[Mark Asset Returned]
    G[Reconcile Lifecycle State]
    H[Perform Final Verification]
    I[Resolve Offboarding Request]

    A --> B --> C --> D --> E --> F --> G --> H --> I
```

## GLPI Operational Procedure

1. Locate the employee offboarding request.
2. Identify the assigned hardware.
3. Record the outstanding recovery obligation.
4. Set the asset status to Return pending.
5. Simulate the physical return of the asset.
6. Remove the former employee assignment.
7. Set the asset status to Returned.
8. Record the simulated custody transfer.
9. Resolve the hardware recovery ticket.
10. Reconcile the Python lifecycle state.
11. Perform final lifecycle verification.

## Lifecycle Verification

From the project root:

```bash
python -m src.lifecycle --verify EMP002
```

Review the resulting lifecycle verification controls before
resolving the main offboarding request.

## Operational Evidence

- [Asset inventory](../evidence/portfolio/13-glpi-assets.png)
- [Offboarding ticket](../evidence/portfolio/14-glpi-offboarding.png)
- [Hardware recovery](../evidence/portfolio/15-hardware-recovery.png)
- [Final verification](../evidence/portfolio/16-final-verification.png)

## Security Requirements

Returned equipment must remain unavailable for redeployment
until applicable inspection and sanitization requirements
have been satisfied.

Identity suspension does not independently prove that every
external application session has been revoked.

## Scope and Limitations

Hardware recovery and custody transfer are simulated.

Physical device inspection, secure data destruction,
enterprise endpoint management and formal chain-of-custody
controls are outside the demonstrated implementation.

## Related Runbook

[Hardware Recovery Runbook](runbooks/hardware-recovery.md)


# Hardware Recovery Runbook

## Purpose

Track and reconcile employee hardware recovery during
the offboarding process.

## Laboratory Scenario

- Employee: Jordan Lee
- Employee identifier: EMP002
- Lifecycle request: REQ007
- Asset identifier: LAPTOP-EMP002

Physical hardware recovery is simulated.

## Prerequisites

- Authorized offboarding request.
- Access to the GLPI environment.
- Existing asset inventory record.
- Hardware recovery ticket.
- Access to the lifecycle automation application.

## Procedure

### Step 1. Locate the asset

In GLPI, navigate to Assets and Computers.

Locate LAPTOP-EMP002 and verify its recorded assignment.

### Step 2. Record the outstanding obligation

Set the asset status to Return pending.

Associate the asset with the relevant hardware recovery
ticket where supported.

### Step 3. Record the simulated return

After confirming the simulated recovery:

- Change the asset status to Returned.
- Remove the former employee assignment.
- Document the simulated custody transfer.
- Record any outstanding inspection requirements.

### Step 4. Resolve the hardware recovery ticket

Document the recovery outcome in the ticket solution.

Mark the hardware recovery ticket as Solved only when
its simulated recovery requirements are satisfied.

### Step 5. Reconcile the lifecycle application

Use the implemented hardware return reconciliation
procedure to update the simulated employee state.

Review the available command arguments before execution.

```bash
python -m src.record_return --help
```

Do not execute an undocumented state-changing command.

### Step 6. Verify lifecycle completion

```bash
python -m src.lifecycle --verify EMP002
```

Confirm that the hardware recovery control satisfies the
implemented verification requirements.

## Troubleshooting

| Symptom | Investigation |
|---|---|
| Asset not found | Verify identifier and active GLPI entity |
| Status unavailable | Review asset status configuration |
| Former user inactive | Preserve assignment history in comments |
| Hardware verification failed | Review lifecycle reconciliation |
| Ticket unresolved | Review outstanding recovery obligations |

## Recovery

If hardware remains outstanding, retain the Return pending
status and document the unresolved obligation.

Do not mark equipment as recovered without confirmation.

## Security Considerations

Returned equipment must not be redeployed before applicable
inspection and sanitization requirements are satisfied.

Physical inspection, secure erasure and formal custody
controls are outside the demonstrated laboratory scope.

## Escalation

Escalate missing equipment, inconsistent inventory records
and unresolved hardware recovery obligations.

## Related Evidence

- [GLPI asset inventory](../../evidence/portfolio/13-glpi-assets.png)
- [Hardware recovery](../../evidence/portfolio/15-hardware-recovery.png)
- [Final verification](../../evidence/portfolio/16-final-verification.png)

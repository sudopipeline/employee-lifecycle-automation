
# Partial Failure Recovery Runbook

## Purpose

Investigate and recover incomplete employee lifecycle
operations without introducing additional inconsistencies.

## Prerequisites

- Authorized administrative access.
- Affected employee and request identifiers.
- Available application and audit records.
- Access to the lifecycle application and relevant
  GLPI records.

## Failure Scenarios

- Identity created but permissions incomplete.
- Department transfer with residual permissions.
- Identity suspended but sessions remain active.
- Application entitlements not fully revoked.
- Hardware returned but lifecycle state not reconciled.
- Application failure during request execution.

## Procedure

### Step 1. Contain the incident

Pause additional execution of the affected request.

Avoid repeatedly running state-changing operations
without understanding the current state.

### Step 2. Identify the affected operation

Record the request identifier, employee identifier,
operation type, observed failure and relevant timestamps.

### Step 3. Preserve diagnostic evidence

Review available application output, audit records
and operational ticket information.

Do not expose credentials or sensitive information
in troubleshooting evidence.

### Step 4. Inspect the current state

Determine which operations completed successfully
and which remain incomplete.

Compare the actual state against the authorized
expected state.

### Step 5. Identify the root cause

Investigate:

- Invalid request information.
- Missing approvals.
- Incorrect role mappings.
- Unexpected employee state.
- Application execution errors.
- Failed hardware reconciliation.
- Infrastructure or connectivity problems.

### Step 6. Establish a recovery plan

Determine the minimum authorized corrective action.

Prefer targeted reconciliation over unnecessary
reprocessing of completed operations.

Preserve legitimate completed changes.

### Step 7. Perform recovery

Correct the identified issue using the documented
application or administrative procedure.

If manual intervention is required, record the action
and its authorization.

### Step 8. Verify the resulting state

For the simulated offboarding scenario:

```bash
python -m src.lifecycle --verify EMP002
```

Run the automated application tests:

```bash
python -m unittest discover -s tests -v
```

Review the individual verification controls and test
results before declaring recovery successful.

## Recovery Decision Criteria

| Condition | Action |
|---|---|
| No state changes occurred | Correct the cause and reassess execution |
| Some changes succeeded | Reconcile incomplete operations |
| Unauthorized access remains | Prioritize access containment |
| Hardware recovery incomplete | Maintain the outstanding obligation |
| State integrity uncertain | Stop and escalate |
| All required controls verified | Document the recovery outcome |

## Security Considerations

- Do not bypass approval requirements during recovery.
- Do not restore obsolete permissions without authorization.
- Preserve relevant audit evidence.
- Do not conceal failed verification controls.
- Avoid publishing sensitive diagnostic information.

## Escalation

Escalate unresolved access discrepancies, suspected data
corruption, credential exposure and recovery actions that
exceed the operator's authorization.

## Limitations

The laboratory does not demonstrate distributed
transactions, automatic rollback, production disaster
recovery or immutable audit storage.

## Related Documentation

- [Troubleshooting report](../../reports/troubleshooting-report.md)
- [Testing strategy](../test-strategy.md)

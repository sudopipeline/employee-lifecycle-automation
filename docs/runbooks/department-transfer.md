
# Department Transfer Runbook

## Purpose

Process approved employee department transfers while
preventing excessive access and residual permissions.

## Prerequisites

- Approved department transfer request.
- Existing employee identity.
- Valid target department and role.
- Access to the lifecycle automation environment.
- Current role-based access policy.

## Procedure

### Step 1. Validate the request

Confirm the employee identifier, existing department,
target department, target role and approval information.

Reject missing approvals and self-approved requests.

### Step 2. Establish the current access baseline

Inspect the employee's existing:

- Department
- Role
- Group memberships
- Application entitlements
- Account status

Preserve the relevant before-state for comparison.

### Step 3. Perform a dry run

```bash
python -m src.lifecycle \
  --request REQUEST_ID --dry-run
```

Replace REQUEST_ID with the approved transfer request.

Review the proposed changes before execution.

### Step 4. Execute the approved transfer

```bash
python -m src.lifecycle --request REQUEST_ID
```

Execute only after validating the request and dry-run output.

### Step 5. Reconcile access

Confirm that the resulting permissions match the approved
target role.

Remove obsolete access that is not required by the new role.

Retain shared permissions only when authorized.

## Verification Criteria

- Employee identity remains active.
- Department and role reflect the approved transfer.
- Obsolete group memberships are removed.
- Obsolete application entitlements are removed.
- Required target-role permissions are assigned.
- The operation is represented in the audit records.

## Troubleshooting

| Symptom | Investigation |
|---|---|
| Unknown role | Inspect the role-based access configuration |
| Unknown employee | Validate the employee identifier |
| Approval rejected | Review authorization information |
| Residual permissions | Compare actual and expected access |
| Duplicate request | Review idempotency behavior |

## Recovery

If the operation is incomplete, preserve the current state
and investigate the failed control.

Do not restore obsolete access without authorization.

## Security Considerations

Apply least privilege and prevent unauthorized privilege
accumulation during organizational changes.

## Escalation

Escalate unexpected privileged access, invalid role mappings
and unresolved permission discrepancies.

## Related Evidence

[Department transfer verification](../../evidence/portfolio/07-mover-before-after.png)

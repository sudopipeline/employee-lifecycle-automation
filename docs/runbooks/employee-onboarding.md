
# Employee Onboarding Runbook

## Purpose

Provision approved employee identities and assign
authorized role-based access.

## Laboratory Scenario

- Employee: Alex Morgan
- Employee identifier: EMP001
- Lifecycle request: REQ001

All employee information is fictional.

## Prerequisites

- Approved onboarding request.
- Valid employee information.
- Authorized department and role.
- Current role-based access policy.
- Activated Python virtual environment.

## Procedure

### Step 1. Prepare the environment

```bash
cd ~/projects/employee-lifecycle-automation
source .venv/bin/activate
```

### Step 2. Validate employee information

Review the employee identifier, name, email address,
department, role and approval information.

Check whether the employee or request already exists.

### Step 3. Perform a dry run

```bash
python -m src.lifecycle --request REQ001 --dry-run
```

Review the proposed identity and access assignments.

The dry run should not modify persistent employee state.

### Step 4. Execute the approved request

```bash
python -m src.lifecycle --request REQ001
```

Execute only when the request is approved and has not
already been completed.

### Step 5. Verify provisioning

Inspect the resulting employee record and confirm:

- Identity status is active.
- Department and role are correct.
- Group memberships match the role policy.
- Application entitlements are authorized.
- Hardware information reflects the recorded assignment.

### Step 6. Verify duplicate handling

Review the implemented idempotency behavior.

Duplicate requests must not create additional identities
or unauthorized access assignments.

Use controlled test data when repeating operations.

## Troubleshooting

| Symptom | Investigation |
|---|---|
| Missing approval | Review request authorization |
| Unknown role | Inspect role-based access policy |
| Duplicate employee | Review existing employee records |
| Missing permissions | Compare access against role policy |
| Excessive permissions | Investigate unauthorized assignments |
| Execution error | Inspect application and audit records |

## Recovery

Preserve the current state and determine which provisioning
operations succeeded.

Correct invalid configuration or request information before
attempting an authorized recovery.

## Security Considerations

- Apply least privilege.
- Reject self-approved requests.
- Do not publish actual employee information.
- Do not assign privileged access without authorization.
- Treat the local identity provider as a simulation.

## Escalation

Escalate unauthorized provisioning, unexpected privileged
access or unresolved identity inconsistencies.

## Related Evidence

- [Onboarding dry run](../../evidence/portfolio/04-joiner-dry-run.png)
- [Successful onboarding](../../evidence/portfolio/05-joiner-success.png)
- [Idempotency verification](../../evidence/portfolio/06-idempotency.png)

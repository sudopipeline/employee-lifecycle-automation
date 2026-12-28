
# Employee Offboarding Runbook

## Purpose

Process approved employee separations and verify that
access and operational obligations are addressed.

## Laboratory Scenario

- Employee: Jordan Lee
- Employee identifier: EMP002
- Lifecycle request: REQ007
- Assigned hardware: LAPTOP-EMP002

All employee information is fictional.

## Prerequisites

- Approved separation request.
- Valid employee identifier.
- Authorized lifecycle operator.
- Access to the lifecycle application and GLPI.
- Current employee access and hardware information.

## Procedure

### Step 1. Validate separation authorization

Confirm the employee identity, request identifier and
approval information.

Reject unauthorized or self-approved requests.

### Step 2. Review the proposed operation

```bash
python -m src.lifecycle --request REQ007 --dry-run
```

Review the proposed changes before executing the request.

### Step 3. Execute offboarding

```bash
python -m src.lifecycle --request REQ007
```

This command modifies simulated employee state.

Do not reprocess a completed request unnecessarily.

### Step 4. Verify identity controls

Confirm that the simulated account is suspended and that
obsolete groups, application entitlements and sessions
have been removed.

### Step 5. Track operational obligations

In GLPI, review the employee offboarding ticket and
associated hardware recovery tasks.

Maintain outstanding hardware recovery obligations
until the simulated return has been recorded.

### Step 6. Address data preservation

Document the employee data retention status.

Actual backup, legal hold, retention and secure deletion
are outside the demonstrated laboratory scope.

### Step 7. Perform final verification

```bash
python -m src.lifecycle --verify EMP002
```

Review each verification control individually.

## Verification Criteria

- Employee identity is suspended.
- Group memberships are removed.
- Application entitlements are removed.
- Simulated sessions are revoked.
- Hardware recovery is reconciled.
- Remaining lifecycle controls satisfy the implemented
  verification requirements.

## Troubleshooting

| Symptom | Investigation |
|---|---|
| Employee remains active | Inspect identity suspension logic |
| Residual groups | Review group removal operations |
| Residual applications | Inspect entitlement revocation |
| Remaining sessions | Review simulated session state |
| Hardware outstanding | Review the GLPI recovery ticket |
| Verification failed | Identify the individual failed control |

## Recovery

Keep the offboarding request unresolved while critical
controls remain incomplete.

Reconcile failed operations before repeating verification.

Do not reactivate a separated employee merely to resolve
an administrative or asset management issue.

## Security Considerations

Identity suspension and session revocation are simulated.

The laboratory does not invalidate real external identity
provider sessions or application tokens.

## Escalation

Escalate unresolved access, missing authorization,
outstanding equipment or retention obligations.

## Related Evidence

- [Offboarding execution](../../evidence/portfolio/09-leaver-success.png)
- [GLPI offboarding](../../evidence/portfolio/14-glpi-offboarding.png)
- [Final verification](../../evidence/portfolio/16-final-verification.png)

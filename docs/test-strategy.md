# Testing and Validation Strategy

## Objective

Validate the functionality, security controls and
recoverability of the employee lifecycle system.

## Scope

- Employee onboarding
- Department transfers
- Employee offboarding
- Duplicate request handling
- Approval enforcement
- Session revocation
- Residual permission detection
- Hardware recovery verification
- API authentication
- Identity provider request planning

## Testing Approach

Automated lifecycle tests use isolated in-memory
state and fictional configuration fixtures.

Identity provider tests validate local operations
and Google Workspace dry-run request construction.

Manual integration tests validate HTTP responses
from the local API.

Controlled failure exercises validate diagnostic
and recovery procedures.

## Execution

python -m unittest discover -s tests -v

## Acceptance Criteria

- All discovered automated tests pass.
- Missing and invalid API tokens are rejected.
- Residual permissions are detected.
- Invalid JSON configuration is identified.
- API availability is restored after interruption.

## Evidence

Actual automated results are stored in:

reports/test-results.txt

Sanitized screenshots are stored in:

evidence/phase-09-testing/

## Limitations

Testing uses fictional identities and local
simulation.

No live Google Workspace integration is tested.

GLPI integration is not automatically tested by
the lifecycle test suite.

Passing tests do not establish complete production
readiness or comprehensive security coverage.

# Phase 9 Troubleshooting Report

## INC-001: Invalid JSON Configuration

Affected component: config/roles.json

Expected behavior:
Role configuration is parsed successfully.

Observed behavior:
[Record actual error and line number]

Root cause:
[Record confirmed configuration defect]

Diagnostic commands:
- python -m json.tool config/roles.json
- nl -ba config/roles.json
- diff -u backup-file config/roles.json

Corrective action:
[Record actual correction]

Recovery verification:
[Record actual test result]

Status: Pending verification


## INC-002: API Authentication Failure

Affected component: API authentication

Expected behavior:
Missing and invalid tokens receive HTTP 401.

Observed behavior:
[Record actual HTTP responses]

Root cause:
[Record confirmed authentication condition]

Diagnostic commands:
- curl -i
- API request log inspection

Recovery verification:
[Record authenticated request result]

Status: Pending verification


## INC-003: Residual Application Permissions

Affected component: Offboarding verification

Expected behavior:
Residual application permissions are detected.

Observed behavior:
[Record failed verification control]

Root cause:
[Record simulated residual permission]

Corrective action:
[Record permission removal]

Recovery verification:
[Record resulting control state]

Status: Pending verification


## INC-004: API Service Unavailable

Affected component: Flask API process

Expected behavior:
Health endpoint returns HTTP 200.

Observed behavior:
[Record connection error]

Diagnostic commands:
- ss -ltnp
- ps aux
- pgrep -af python
- curl

Root cause:
[Record confirmed process state]

Corrective action:
[Record service restoration procedure]

Recovery verification:
[Record listener and HTTP response]

Status: Pending verification


## Final Regression Results

Automated tests executed: [Actual count]
Tests passed: [Actual count]
Tests failed: [Actual count]

## Preventive Recommendations

- Validate configuration before deployment.
- Run automated tests before releasing changes.
- Protect authentication credentials.
- Verify all offboarding controls independently.
- Monitor application availability.
- Maintain documented recovery procedures.

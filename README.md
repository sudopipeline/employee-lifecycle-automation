# Employee Lifecycle Management and Automation

## Overview

A laboratory implementation of employee lifecycle
management and identity automation covering employee
onboarding, department transfers and offboarding.

The project combines Python-based automation,
role-based access control, REST API operations,
IT service management, asset reconciliation,
security assessment and automated verification.

All employee records, organizational identities
and asset information are fictional.

## Business Scenario

An enterprise IT department is responsible for
managing employee identities, application access,
group memberships and company-issued equipment
throughout the employee lifecycle.

Manual lifecycle operations can introduce:

- Unauthorized application access
- Excessive permissions
- Orphaned employee accounts
- Retained authentication sessions
- Duplicate administrative operations
- Unreturned company equipment
- Incomplete operational documentation

This project implements and evaluates controls
intended to address these operational risks.

## Architecture

The application uses fictional HR records and
approved lifecycle requests as inputs.

A Python lifecycle engine processes these requests
according to organizational role policies.

The application maintains local identity state
and administrative audit records.

A REST API provides authenticated access to
supported application operations.

GLPI supports the simulated service management
and hardware recovery workflow.

External identity provider operations are
simulated locally or represented through
Google Workspace dry-run API requests.

```mermaid
flowchart TD
    HR[Employee Records] --> ENGINE[Python Lifecycle Engine]
    REQ[Lifecycle Requests] --> ENGINE
    RBAC[Role-Based Access Policy] --> ENGINE

    CLIENT[Authenticated API Client] --> API[Flask REST API]
    API --> ENGINE

    ENGINE --> STATE[Local Identity State]
    ENGINE --> AUDIT[Administrative Audit Events]

    subgraph Supporting Workflows
        DEMO[Identity Provider Demonstration]
        DEMO --> LOCAL[Local Simulated Provider]
        DEMO --> GOOGLE[Google Workspace Dry Run]

        GLPI[GLPI Service and Asset Management]
        GLPI --> RECOVERY[Manual Hardware Reconciliation]
    end

    TESTS[Automated Regression Tests] -.-> ENGINE
    RUNBOOKS[Operational Runbooks] -.-> ENGINE
```

## Implemented Capabilities

### Employee Onboarding

- Employee record validation
- Approval validation
- Simulated identity provisioning
- Role-based group assignment
- Application access assignment

### Department Transfers

- Target role validation
- Removal of obsolete permissions
- Assignment of newly authorized permissions
- Access reconciliation

### Employee Offboarding

- Identity suspension
- Group membership removal
- Application access revocation
- Simulated session revocation
- Hardware recovery coordination
- Final offboarding verification

### Operational Controls

- Duplicate request prevention
- Administrative audit logging
- Approval enforcement
- REST API authentication
- Partial failure recovery simulation
- Automated regression testing

## Technology Stack

| Technology | Purpose |
|---|---|
| Ubuntu Server | Linux execution environment |
| Python | Lifecycle automation |
| Flask | REST API |
| CSV | Fictional HR and request records |
| JSON | Role policies and local application state |
| JSONL | Administrative audit events |
| GLPI | IT service and asset management |
| Google Workspace API | Dry-run integration design |
| unittest | Automated testing |
| pip-audit | Dependency vulnerability assessment |
| Bandit | Python static security analysis |
| Git | Version control |
| GitHub | Repository hosting |

## Repository Structure

    config/      Role-based access policies
    data/        Fictional employee and request records
    src/         Application source code
    tests/       Automated regression tests
    docs/        Technical and operational documentation
    scripts/     Documentation validation utilities
    security/    Threat models and security laboratories
    reports/     Testing and assessment reports
    evidence/    Selected implementation screenshots

Runtime files, authentication credentials and
Python virtual environments are excluded from
version control.

## Prerequisites

- Linux environment
- Python 3 with venv support
- Git
- pip
- curl for API verification
- GLPI environment for optional asset workflow reproduction

## Installation

Clone the repository:

```bash
git clone https://github.com/sudopipeline/employee-lifecycle-automation.git
cd employee-lifecycle-automation
```

Create a Python virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

Verify dependency compatibility:

```bash
python -m pip check
```

## Application Configuration

The REST API requires a locally configured
authentication token.

Generate a unique laboratory token:

```bash
export LIFECYCLE_API_TOKEN="$(python -c 'import secrets; print(secrets.token_urlsafe(32))')"
```

The token must remain outside version control.

Do not publish actual credential values.

## Runtime Initialization

[REPLACE WITH VERIFIED RUNTIME INITIALIZATION
COMMANDS AND EXPLANATION.]

## Application Usage

### Lifecycle Operations

[REPLACE WITH VERIFIED COMMAND-LINE EXAMPLES
FOR ONBOARDING, DEPARTMENT TRANSFERS AND
OFFBOARDING.]

### REST API

Start the API:

[REPLACE WITH VERIFIED API STARTUP COMMAND.]

Verify application availability:

```bash
curl -i http://127.0.0.1:5000/health
```

Retrieve an existing fictional employee record:

```bash
curl -i \
  -H "Authorization: Bearer $LIFECYCLE_API_TOKEN" \
  http://127.0.0.1:5000/employees/EMP001
```

Submit a lifecycle request:

```bash
curl -i -X POST \
  -H "Authorization: Bearer $LIFECYCLE_API_TOKEN" \
  http://127.0.0.1:5000/requests/REQ001
```

The employee retrieval operation requires EMP001
to exist in the initialized application state.

Submitting an already processed request should
exercise the application's duplicate request
prevention control.

Verify authentication enforcement:

```bash
curl -i http://127.0.0.1:5000/employees/EMP001
```

An unauthenticated request should return HTTP 401.

### Identity Provider Demonstration

```bash
python -m src.provider_demo
```

This demonstration executes local simulated
identity operations and generates Google
Workspace dry-run API request descriptions.

It does not execute live Google Workspace
administrative operations.

### Partial Failure Simulation

```bash
python security/labs/partial_failure.py
```

This laboratory demonstrates why offboarding
must remain incomplete when access revocation
or hardware recovery is outstanding.

## Automated Testing

Execute the complete regression suite:

```bash
python -m unittest discover -s tests -v
```

The tests cover lifecycle operations,
approval validation, duplicate request prevention,
session revocation, residual permission detection
and simulated identity provider behavior.

Validate operational documentation:

```bash
python scripts/validate_runbooks.py
```

## IT Service and Asset Management

GLPI is used to demonstrate:

- Fictional company asset inventory
- Employee offboarding service requests
- Hardware recovery coordination
- Asset status reconciliation
- Operational closure verification

GLPI reconciliation is performed manually.

See the supporting documentation:

- [GLPI Deployment](docs/glpi-deployment.md)
- [Hardware Recovery](docs/glpi-hardware-recovery.md)

## Operational Documentation

The project includes operational runbooks for:

- Employee onboarding
- Department transfers
- Employee offboarding
- Hardware recovery
- API troubleshooting
- Partial failure recovery

[Operational Runbook Index](docs/runbooks/README.md)

## Security

The laboratory evaluates security controls
associated with identity lifecycle management,
application authentication and operational data.

Implemented or evaluated controls include:

- Role-based access control
- Approval enforcement
- Duplicate request prevention
- Simulated session revocation
- Environment-based credential configuration
- Restricted runtime filesystem permissions
- Dependency vulnerability assessment
- Static security analysis
- Repository secret exclusion

Supporting documentation:

- [Threat Model](security/threat-model.md)
- [Risk Register](security/risk-register.csv)
- [Security Assessment](reports/security/security-assessment.md)

## Troubleshooting

Documented troubleshooting scenarios include:

- Invalid JSON configuration
- Missing or invalid API credentials
- Residual application permissions
- API service interruption
- Partial offboarding failure

[Technical Troubleshooting Report](reports/troubleshooting-report.md)

## Implementation Evidence

Selected screenshots demonstrate lifecycle
operations, API authentication, GLPI asset
management and automated verification.

[Portfolio Evidence Index](evidence/portfolio/README.md)

### Offboarding Verification

![Offboarding Verification](evidence/portfolio/16-final-verification.png)

### Automated Regression Testing

![Regression Testing](evidence/portfolio/17-automated-tests.png)

## Implementation Limitations

This project is an educational laboratory,
not a production-ready identity management platform.

Current limitations include:

- Fictional CSV-based HR records
- Local JSON application persistence
- Shared laboratory API authentication token
- Simulated identity and session operations
- Google Workspace dry-run integration
- Manual GLPI reconciliation
- Local administrative audit storage
- Limited concurrency and transaction controls
- No production identity federation

The partial failure recovery simulation is
a supporting laboratory rather than a fully
integrated distributed transaction system.

## Future Improvements

- Transactional database persistence
- Authenticated approval workflows
- Scoped service identities
- Live identity provider integration
- Automated GLPI integration
- Centralized audit logging
- Persistent provider-operation tracking
- Automated continuous integration
- Infrastructure deployment automation

## License

This project is licensed under the MIT License.

See the [LICENSE](LICENSE) file for details.




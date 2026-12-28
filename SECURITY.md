# Security Policy

## Project Scope

This repository contains an educational employee
lifecycle management and automation laboratory.

It is not intended for production identity
management or the processing of real employee data.

## Supported Versions

Security findings are evaluated against the
current main branch and the latest maintained
project release.

No formal security support SLA is provided.

## Credential Handling

Authentication credentials must not be committed
to this repository.

Excluded information includes:

- API tokens
- SSH private keys
- OAuth credentials
- Service account credentials
- Private environment configuration
- Raw administrative audit records

## Vulnerability Reporting

If you identify a potential vulnerability,
avoid publicly disclosing active credentials
or sensitive exploit details.

Use GitHub private vulnerability reporting
when available and enabled.

## Security Assessments

The project includes:

- Threat modeling
- Dependency vulnerability assessment
- Static security analysis
- Authentication testing
- Access reconciliation testing
- Filesystem permission review

Assessment results and remaining risks are
documented in the security reports.

## Production Limitations

The application uses simulated identity
operations, local persistence and shared
laboratory API authentication.

Additional architectural and security controls
would be required before production deployment.

## Responsible Use

Use fictional records and isolated laboratory
environments when reproducing this project.

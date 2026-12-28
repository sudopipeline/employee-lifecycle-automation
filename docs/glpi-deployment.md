
# GLPI Deployment and Configuration

## Overview

GLPI provides the IT service management and asset management
component of the employee lifecycle automation laboratory.

It supports simulated service requests, employee offboarding,
hardware inventory and operational task tracking.

## Architecture

The laboratory uses separate virtual machines for lifecycle
automation and IT service management.

```mermaid
flowchart TD
    A[Administrator Workstation]
    B[Lifecycle Automation Server]
    C[GLPI Server]
    D[Apache Web Server]
    E[PHP Runtime]
    F[MariaDB Database]

    A -->|SSH| B
    A -->|SSH Tunnel| C
    C --> D
    D --> E
    E --> F
    B -. Manual Reconciliation .-> C
```

## Technology Stack

| Component | Technology |
|---|---|
| Operating system | Ubuntu Server |
| Architecture | ARM64 |
| Web server | Apache |
| Application runtime | PHP |
| Database | MariaDB |
| ITSM platform | GLPI |
| Administrative access | SSH |
| Network security | UFW and SSH tunnelling |

## Infrastructure Verification

Verify the installed infrastructure components:

```bash
hostname
apache2 -v
php -v
mariadb --version
systemctl is-active apache2 mariadb
sudo apache2ctl configtest
```

Inspect listening network services:

```bash
sudo ss -lntp
sudo ufw status verbose
```

Verify local HTTP availability:

```bash
curl -I http://127.0.0.1
```

## Database Configuration

The laboratory uses a dedicated MariaDB database and application
account for GLPI.

- Database: glpidb
- Application account: glpi_user
- Database host: localhost

Database credentials are managed separately from the repository.

## Secure Administrative Access

GLPI can be accessed through an SSH local port-forwarding session.

Execute from the administrator workstation:

```bash
ssh -N -o ExitOnForwardFailure=yes \
  -L 127.0.0.1:8080:127.0.0.1:80 \
  sysadmin@GLPI_SERVER_IP
```

Access the application using:

http://127.0.0.1:8080

The server address must be replaced with the actual laboratory address.

## Organizational Configuration

The simulated organization is Northstar Systems.

The GLPI configuration supports:

- Employee records
- IT support operations
- Hardware inventory
- Offboarding tickets
- Hardware recovery tasks
- Operational verification

## Security Considerations

- Restrict administrative access.
- Use dedicated database credentials.
- Keep credentials outside version control.
- Restrict unnecessary network exposure.
- Maintain supported application and dependency versions.
- Review default administrative accounts.
- Validate backups and recovery procedures.

## Deployment Evidence

- [Infrastructure verification](../evidence/phase-07-glpi/07-01-glpi-infrastructure.png)
- [GLPI dashboard](../evidence/phase-07-glpi/07-02-glpi-dashboard.png)
- [Asset inventory](../evidence/phase-07-glpi/07-03-glpi-assets.png)

## Limitations

This deployment is intended for laboratory use.

Production high availability, enterprise authentication,
disaster recovery, external TLS termination and formal
security accreditation are outside the demonstrated scope.

The exact GLPI, PHP and database versions must be verified
against the deployed environment and supported compatibility
requirements.

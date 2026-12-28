
# REST API Troubleshooting Runbook

## Purpose

Investigate REST API availability, authentication failures,
application errors and employee record retrieval issues.

## Prerequisites

- Access to the lifecycle automation server.
- Activated Python virtual environment.
- Valid API authentication token.
- Authorized access to the laboratory.

## Procedure

### Step 1. Verify the execution environment

```bash
cd ~/projects/employee-lifecycle-automation
source .venv/bin/activate
python --version
```

### Step 2. Inspect the API listener

```bash
ss -ltnp 'sport = :5000'
```

If no listener exists, verify the application configuration
and start the API in a dedicated terminal.

```bash
python -m src.api
```

Keep the application running during testing.

### Step 3. Verify service availability

From a second terminal connected to the same server:

```bash
curl -i http://127.0.0.1:5000/health
```

Expected result: HTTP 200 OK.

### Step 4. Load the API authentication token

```bash
read -rsp "Enter API token: " LIFECYCLE_API_TOKEN
export LIFECYCLE_API_TOKEN
echo
```

The API server and client must use the same token.

### Step 5. Test authenticated access

```bash
curl -i \
  -H "Authorization: Bearer $LIFECYCLE_API_TOKEN" \
  http://127.0.0.1:5000/employees/EMP001
```

Expected result: HTTP 200 for an existing employee.

### Step 6. Test unauthorized access

```bash
curl -i http://127.0.0.1:5000/employees/EMP001
```

Expected result: HTTP 401 Unauthorized.

## Troubleshooting

| Symptom | Investigation |
|---|---|
| Connection refused | Verify the API process and listener |
| HTTP 401 | Verify the token and authorization header |
| HTTP 404 | Verify the endpoint and employee identifier |
| HTTP 500 | Inspect application errors and state files |
| Import error | Verify the working directory and virtual environment |
| TLS certificate error | Verify system time and certificate validity |

## Recovery and Verification

Correct the identified issue and repeat the health,
authenticated and unauthenticated requests.

Do not declare recovery until the expected responses
have been observed.

## Security Considerations

- Never print actual authentication tokens.
- Avoid verbose HTTP debugging with authenticated requests.
- Do not expose the Flask development server publicly.
- Do not disable certificate verification.
- Sanitize diagnostic evidence before publication.

## Escalation

Escalate persistent application errors, unexpected
authorization behavior or suspected credential exposure.

## Related Evidence

- [Authenticated API request](../../evidence/portfolio/11-api-success.png)
- [Unauthorized API request](../../evidence/portfolio/12-api-unauthorized.png)

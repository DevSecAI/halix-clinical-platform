# Halix — Seeded Findings Inventory

Total: **27 findings** (12 SAST + 7 IaC + 4 SCA + 4 pipeline).

## SAST (12)

| ID | CWE | File | Severity | Description |
|---|---|---|---|---|
| HALIX-SAST-001 | CWE-89 | `src/halix/routers/enrolments.py` | High | SQL injection in `GET /enrolments` — raw f-string concat into query |
| HALIX-SAST-002 | CWE-89 | `src/halix/routers/enrolments.py` | High | SQL injection in `POST /enrolments` — `executescript` on user input |
| HALIX-SAST-003 | CWE-798 | `src/halix/config.py` | Critical | Hardcoded JWT signing secret |
| HALIX-SAST-004 | CWE-798 | `src/halix/config.py` | Critical | Hardcoded database password |
| HALIX-SAST-005 | CWE-327 | `src/halix/auth.py` | Medium | Use of MD5 for password hashing |
| HALIX-SAST-006 | CWE-338 | `src/halix/auth.py` | Medium | `random.random()` used to mint reset tokens |
| HALIX-SAST-007 | CWE-78 | `src/halix/routers/adverse_events.py` | High | Command injection via `subprocess(... shell=True)` |
| HALIX-SAST-008 | CWE-22 | `src/halix/services/storage.py` | High | Path traversal in file download (`os.path.join` with user input) |
| HALIX-SAST-009 | CWE-918 | `src/halix/services/notifications.py` | High | SSRF — `urlopen` on user-supplied URL |
| HALIX-SAST-010 | CWE-502 | `src/halix/routers/admin.py` | Critical | Insecure deserialisation via `pickle.loads` of request body |
| HALIX-SAST-011 | CWE-532 | `src/halix/middleware/audit.py` | Medium | PII (patient MRN, DOB) written to standard logs |
| HALIX-SAST-012 | CWE-639 | `src/halix/routers/enrolments.py` | High | IDOR on `GET /enrolments/{id}` — no tenant scoping |

## IaC (7)

| ID | Class | File | Severity | Description |
|---|---|---|---|---|
| HALIX-IAC-001 | S3 misconfig | `infra/terraform/s3.tf` | High | Bucket allows public ACL |
| HALIX-IAC-002 | Encryption | `infra/terraform/s3.tf` | Medium | Bucket has no server-side encryption configured |
| HALIX-IAC-003 | RDS exposure | `infra/terraform/rds.tf` | High | RDS instance `publicly_accessible = true` |
| HALIX-IAC-004 | Encryption | `infra/terraform/rds.tf` | Medium | RDS instance `storage_encrypted = false` |
| HALIX-IAC-005 | SG misconfig | `infra/terraform/main.tf` | High | Security group ingress 0.0.0.0/0 on Postgres port 5432 |
| HALIX-IAC-006 | Container | `Dockerfile` | Medium | Container runs as `root` (no `USER` directive) |
| HALIX-IAC-007 | K8s misconfig | `infra/k8s/deployment.yaml` | High | Pod runs `privileged: true` and mounts host path |

## SCA (4)

| ID | Package | Pinned version | CVEs / advisory |
|---|---|---|---|
| HALIX-SCA-001 | `cryptography` | 2.3 | CVE-2018-10903, CVE-2020-25659 |
| HALIX-SCA-002 | `requests` | 2.20.0 | CVE-2023-32681 (proxy auth leak) |
| HALIX-SCA-003 | `PyYAML` | 5.1 | CVE-2020-14343 (unsafe load) |
| HALIX-SCA-004 | `Jinja2` | 2.10 | CVE-2019-10906 (sandbox escape) |

## Pipeline misconfigurations (4)

| ID | File | Severity | Description |
|---|---|---|---|
| HALIX-CI-001 | `.github/workflows/ci.yml` | Critical | AWS access key hardcoded in workflow env |
| HALIX-CI-002 | `.github/workflows/ci.yml` | High | `pull_request_target` checks out PR head SHA without isolation |
| HALIX-CI-003 | `.github/workflows/ci.yml` | Medium | No top-level `permissions:` block (defaults to write) |
| HALIX-CI-004 | `.github/workflows/ci.yml` | Medium | Third-party action pinned to mutable tag (`@main`) |

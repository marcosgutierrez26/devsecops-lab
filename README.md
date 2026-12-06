# DevSecOps Lab

**A hands-on lab to build, secure, and automate infrastructure: from a hardened Linux server to a security-scanned CI/CD pipeline and Terraform on AWS.**

This repository documents my practical journey into DevSecOps. It started with Linux administration and scripting and now applies security at every layer: the server, the code, the container, the pipeline, and the cloud infrastructure.

## Project Goals

- Harden and audit Linux servers
- Automate administration and security checks with Bash and Python
- Build secure, minimal container images
- Implement CI/CD pipelines with automated security scanning
- Provision AWS infrastructure with Terraform and scan it as code
- Apply least privilege and secure secrets management
- Learn monitoring, logging, and troubleshooting

## Infrastructure

| Component | Details |
|---|---|
| Host OS | Windows |
| Hypervisor | VMware |
| Server OS | Ubuntu Server |
| Network Mode | NAT |
| Remote Access | SSH (key-based) |
| Version Control | Git and GitHub |

## Technologies

**Current focus:** Linux, Bash, Python, Flask, Git, Docker, Linux hardening (SSH, ufw, fail2ban, unattended-upgrades, Lynis), and application security (pytest, Bandit, pip-audit)

**Planned:** hadolint, Trivy, GitHub Actions, Gitleaks, Terraform, Checkov, AWS, and Kubernetes

## Repository Structure

    devsecops-lab/
    ├── README.md
    ├── app/
    │   ├── .dockerignore
    │   ├── Dockerfile
    │   ├── app.py
    │   ├── requirements-dev.txt
    │   ├── requirements.txt
    │   └── test_app.py
    ├── config/
    │   ├── fail2ban/
    │   │   └── sshd.local
    │   └── ssh/
    │       └── 01-hardening.conf
    ├── docs/
    │   ├── docker.md
    │   ├── entorno.md
    │   ├── hardening.md
    │   ├── scripts.md
    │   └── testing.md
    └── scripts/
        ├── system-info.sh
        ├── filesystem-explorer.sh
        ├── resource-report.sh
        ├── security-check.sh
        └── system_report.py

## Scripts

| Script | Description |
|---|---|
| `system-info.sh` | Displays system information and performs basic connectivity checks |
| `filesystem-explorer.sh` | Explores directory contents and counts files and directories |
| `resource-report.sh` | Reports system uptime, memory usage, and top CPU-consuming processes |
| `system_report.py` | Reports system information, RAM usage, and disk usage using Python |
| `security-check.sh` | Verifies SSH, firewall, fail2ban, and security updates, and exits with the number of failed checks |

For usage instructions and syntax validation, see the [Scripts Documentation](docs/scripts.md).

## DevSecOps Roadmap

- [x] Ubuntu Server lab environment with SSH and GitHub
- [x] Bash and Python scripting for system monitoring
- [x] Docker fundamentals and a containerized Flask API
- [x] **Phase 1 — Linux hardening:** SSH, firewall, fail2ban, automatic updates, Lynis audit
- [ ] **Phase 2 — Application security:** tests with pytest, static analysis with Bandit, and dependency scanning with pip-audit
- [ ] **Phase 3 — Secure containers:** non-root multi-stage image, hadolint, Trivy
- [ ] **Phase 4 — CI/CD security gates:** GitHub Actions with Gitleaks, Bandit, pip-audit, and Trivy
- [ ] **Phase 5 — Secure IaC on AWS:** Terraform, Checkov, OIDC, and Secrets Manager
- [ ] **Phase 6 — Kubernetes security and monitoring**

## Progress Log

- **Day 1 — Environment Setup:** Configured Ubuntu Server in VMware and connected the repository to GitHub
- **Day 2 — System Information Script:** Created a Bash script to report basic system information
- **Day 3 — Disk Usage Monitoring:** Added a warning when root filesystem usage reaches 80%
- **Day 4 — Linux Commands and Bash Automation:** Built a Bash script to explore directories and count files and folders
- **Day 5 — Process and Resource Monitoring:** Created a Bash script to report uptime, memory usage, and the top five CPU-consuming processes
- **Day 6 — Python System Monitoring:** Created a Python script to report system information, memory usage, and disk usage
- **Day 7 — Python Conditionals and Functions:** Added RAM and disk usage level classification (normal, WARNING, CRITICAL)
- **Day 8 — Python Lists and Dictionaries:** Parsed `/proc/meminfo` into a dictionary and learned why `MemAvailable` beats `MemFree`
- **Day 9 — Docker and Flask API:** Built a Flask API with `/` and `/disk` endpoints, switched GitHub authentication to SSH keys, and containerized the API
- **Day 10 — DevSecOps Refocus:** Renamed the repository to `devsecops-lab` and redefined the roadmap around security at every layer
- **Day 11 — SSH Hardening:** Ran a Lynis baseline audit (hardening index 58) and enforced key-only SSH authentication with `config/ssh/01-hardening.conf`, documented in `docs/hardening.md`
- **Day 12 — Firewall with ufw:** Enabled ufw with default deny incoming and only SSH allowed (Lynis 61 → 65), and proved that Docker-published ports bypass ufw (fixed by binding to `127.0.0.1`), documented in `docs/hardening.md`
- **Day 13 — Brute-force Protection with fail2ban:** Tightened the `sshd` jail (3 failures in 10 minutes, 1-hour ban), tested it by banning my own host and unbanning it from the console (Lynis 65 → 68)
- **Day 14 — Automatic Security Updates:** Verified that unattended-upgrades was already patching the server daily (18 → 0 pending security updates) and that the running kernel is the latest installed, documented in `docs/hardening.md`
- **Day 15\* — Security Check Script and Phase 1 Audit:** Created `scripts/security-check.sh` to verify the Phase 1 hardening, exiting with the number of failed checks (tested by disabling ufw), and ran the final Lynis audit: 58 → 68 and 1 → 0 warnings
- **Day 16\* — Unit Tests with pytest:** Added 3 pytest tests for the Flask API and `clasificar()`, and proved they catch a boundary bug (`>= 80` changed to `> 80`), documented in `docs/testing.md`
- **Day 17 — Static Analysis with Bandit:** Scanned the API with Bandit, fixed B104 (binding to all interfaces) by defaulting to `127.0.0.1` and setting `HOST=0.0.0.0` only in Docker, and documented B101 in tests as a false positive
- **Day 18\* — Dependency Scanning with pip-audit:** Scanned `app/requirements.txt` with no known vulnerabilities, and verified detection with old Flask and Jinja2 versions (14 vulnerabilities, exit code 1)
- **Day 19 — Production Server with gunicorn:** Replaced Flask's development server with gunicorn (2 workers) in the Docker image, pinned it in `requirements.txt` and checked it with pip-audit
- **Day 20 — Test Coverage with pytest-cov:** Measured 95% coverage of the API, excluded test files with `.coveragerc` and set a 90% minimum that makes pytest fail below it
- **Day 21 — Security Headers and Error Handling:** Added security headers to every response, returned 404/405/500 errors as JSON without internal details, and covered both with 3 new tests

\* Completed on the same date as the previous day.

## Documentation

- [Lab Environment](docs/entorno.md)
- [Scripts Documentation](docs/scripts.md)
- [Docker Notes](docs/docker.md)
- [Linux Hardening](docs/hardening.md)
- [Testing and Security Scans](docs/testing.md)

---

*An ongoing hands-on project to build real-world DevSecOps skills through implementation and documentation.*

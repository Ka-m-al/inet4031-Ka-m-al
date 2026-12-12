# Harborlight Logistics - Applied Data Science

Author: Kamal Abdi
Course: INET 4031

## Project Overview

This project analyzes synthetic support ticket data
for Harborlight Logistics. The analysis examines
ticket volume, resolution times, and ticket categories.

## Environment

- Ubuntu 24.04 LTS
- Python 3.12
- Python virtual environment
- Git and GitHub
- Kubernetes
- Prometheus

## Setup and Execution

Create and activate a Python virtual environment.

    python3 -m venv .venv
    source .venv/bin/activate
    python -m pip install --upgrade pip
    pip install -r requirements.txt
    pip install bandit pip-audit

Generate and analyze the dataset.

    python generate.py
    python analyze.py

## Security Controls

- Static code scanning using Bandit
- Dependency scanning using pip-audit
- Software Bill of Materials using CycloneDX
- Automated data validation
- GitHub Actions CI/CD workflow
- Automated evidence collection
- VirtualBox recovery snapshot

## Project Documentation

- docs/control-matrix.md
- docs/risk-register.md
- docs/scrum.md
- docs/security-report.md
- DATA.md
- report.md

## Evidence Collection

    bash scripts/collect-evidence.sh

Security reports and supporting evidence are
stored in the evidence directory.

## Project Status

Local analysis and security testing completed.
GitHub Actions verification completed successfully.


## Final Verification

- Project files committed and pushed to GitHub.
- GitHub Actions workflow completed successfully.
- Automated security scans and data analysis passed.
- No known dependency vulnerabilities were reported.
- One low-severity Bandit finding remains documented.
- One Node.js deprecation warning was reported.
- Analysis results were successfully uploaded as an artifact.
- Pull request creation and final submission remain pending.

GitHub Actions evidence:
https://github.com/Ka-m-al/inet4031-Ka-m-al/actions/runs/48931091120

# Security Control Matrix

Project: Harborlight Logistics
Track: Applied Data Science
Author: Kamal Abdi

| ID | Security Control | Implementation | Status |
|---|---|---|---|
| C01 | Data privacy | Synthetic support ticket data | Verified - synthetic dataset reviewed |
| C02 | Data validation | Automated data quality checks | Verified |
| C03 | Dependency management | Maintain requirements.txt | Implemented |
| C04 | Environment isolation | Python virtual environment | Verified |
| C05 | Version control | Git repository | Verified - committed and pushed to GitHub |
| C06 | Change management | Separate kickoff branch | Verified |
| C07 | Disaster recovery | VirtualBox snapshot | Verified |
| C08 | Availability monitoring | Prometheus | Previously verified |
| C09 | Infrastructure health | Kubernetes health checks | Previously verified |
| C10 | Secrets management | Exclude credentials from code | Verified - basic credential review passed |
| C11 | Static code analysis | Bandit security scanning | Verified - 1 low-severity finding remains |
| C12 | Dependency scanning | pip-audit | Verified - no known vulnerabilities found |
| C13 | Automated testing | CI/CD pipeline | Verified - GitHub Actions passed |
| C14 | Software inventory | Generate SBOM | Verified - 80 components documented |
| C15 | Evidence collection | Automated evidence script | Verified - evidence collected successfully |

## Purpose

These controls support the confidentiality, integrity,
availability, and reliability of the Harborlight Logistics
data analysis project. Control statuses will be updated
as implementation and testing are completed.

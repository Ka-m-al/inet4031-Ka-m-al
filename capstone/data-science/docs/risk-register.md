# Risk Register

Project: Harborlight Logistics
Track: Applied Data Science
Author: Kamal Abdi

| ID | Risk | Impact | Likelihood | Before | Mitigation | Expected After | Status |
|---|---|---|---|---|---|---|---|
| R01 | Sensitive customer data exposure | High | Medium | High | Use synthetic data | Low | Mitigated - synthetic data verified |
| R02 | Incorrect analysis results | High | Medium | High | Automated data quality checks | Low | Implemented |
| R03 | Vulnerable dependencies | High | Medium | High | Run pip-audit | Medium | Remediated - no known vulnerabilities found |
| R04 | Insecure Python code | High | Medium | High | Run Bandit security scans | Low | Mitigated - 1 low-severity finding remains |
| R05 | Loss of project files | High | Medium | High | Git and VirtualBox snapshots | Low | Mitigated - Git push and snapshot completed |
| R06 | Environment failure | High | Medium | High | Kubernetes health checks and checkpoints | Low | Implemented |
| R07 | Exposed credentials | High | Medium | High | Exclude secrets from repository | Low | Mitigated - basic credential review passed |
| R08 | Inconsistent analysis environment | Medium | High | High | Virtual environment and pinned dependencies | Low | Implemented |
| R09 | Undetected code failures | High | Medium | High | Automated CI/CD testing | Low | Mitigated - GitHub Actions passed |
| R10 | Missing audit evidence | Medium | High | High | Repeatable evidence collection script | Low | Implemented and verified |

## Risk Assessment

The initial risk assessment identifies potential threats to
data privacy, system reliability, and analysis accuracy.
Security controls and automated testing are intended to
reduce these risks.

Residual risk ratings are estimates until the associated
mitigations have been implemented and verified.

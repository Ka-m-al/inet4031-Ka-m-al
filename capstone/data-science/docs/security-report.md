# Security Remediation Report

Project: Harborlight Logistics
Track: Applied Data Science
Author: Kamal Abdi

## Objective

Improve the security, reliability, and reproducibility
of the data science project.

## Before and After Results

| Security Check | Before | After |
|---|---|---|
| Bandit low severity | 5 | 1 |
| Bandit medium severity | 0 | 0 |
| Bandit high severity | 0 | 0 |
| pip-audit reported findings | 12 | 0 |
| pip version | 24.0 | 26.3.1 |
| Data quality checks | Passed | Passed |

## Remediation

The pip package was upgraded to address reported
dependency vulnerabilities. Python assert statements
were replaced with explicit data validation checks.

The analysis was rerun successfully after remediation.

## Remaining Bandit Finding

Bandit identified B311 in generate.py because the
project uses a seeded pseudo-random number generator.

The generator is intended for reproducible synthetic
data, not passwords, authentication tokens, encryption,
or other cryptographic purposes.

The finding remains documented as a proposed
low-risk exception, subject to review.

## Software Inventory

A CycloneDX SBOM was generated using specification
version 1.6 and contains 80 software components.

## Verification

The analysis successfully generated four CSV files,
three charts, and a statistics file.

All basic data quality checks passed.

## Remaining Verification

- Confirm synthetic data contains no real customer data.
- Review project files for exposed credentials.
- Verify GitHub Actions execution.
- Complete Git commit, push, and pull request.

## Conclusion

Security remediation reduced the reported findings
while maintaining the functionality of the analysis.
Automated scanning and evidence collection support
continued security monitoring and reproducibility.

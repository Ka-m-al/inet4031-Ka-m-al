#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")/.."
mkdir -p evidence

date -u > evidence/timestamp.txt

{
    python --version
    python -m pip --version
    bandit --version
    pip-audit --version
} > evidence/tool-versions.txt 2>&1

bandit -r analyze.py generate.py \
    > evidence/bandit-final.txt 2>&1 \
    || echo "Review Bandit findings."

pip-audit > evidence/pip-audit-final.txt 2>&1 \
    || echo "Review dependency audit results."

python analyze.py > evidence/analysis-final.txt 2>&1

git status --short > evidence/git-status.txt

echo "Evidence collection completed."
ls -lh evidence

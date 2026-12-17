# SCCM4910 Calculator & Batch Processor

## Description
-Extends the lab calculator to process CSV batches of calculations safely, with automated tests, repeatable check script, local pre-commit hook, Docker packaging, and CI container smoke check
-process_calculation(operation, a_text, b_text)` handles add/subtract/multiply/divide with whitespace trimming, case-sensitive operations, and ordered errors: `UNKNOWN_OPERATION`, `INVALID_NUMBER`, `DIVISION_BY_ZERO`.
-Tests, check script, hook, Docker image, and CI smoke check all pass.

## Setup
```bash
source /opt/python-venv/sccm-4910/bin/activate
python3 -m pip install -r requirements-dev.txt
git config core.hooksPath hooks
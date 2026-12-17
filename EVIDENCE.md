# Coursework evidence

Use these headings to organise your own results and explanations. Replace
bracketed prompts and remove unused prompts. Supplied headings are permitted
reuse; the evidence and explanation must be your own. Refer to short saved
logs rather than pasting entire CI logs.

Staff will not open your private GitHub repository. Save PR pages and CI
runs as PDFs or screenshots, with short log excerpts, in `evidence/` and
give their paths below alongside the URLs.

Complete and commit this file with your other documentation before the final
release checks. Record the final release hash, CI run and fresh-checkout outcome
in the separately submitted `SUBMISSION.txt`, outside the repository, and
submit the final CI run as a separate PDF or screenshot.

## 1. Starting point and Git review

- Starting commit: a34f27947ecbbbe7acc06f133073565cc105ff9d
-Reused lab files, tests and examples: Reused `calculator.py`, `test_calculator.py`, `requirements-dev.txt`, `check.sh`, `ci.yml` from labs. Supplied `batch_runner.py`, `batch_calculator.py` stub.
- Feature branch and PR: Branch `coursework-batch-processor`; PR URL: `https://github.com/Gswift07/calculator/pull/6`; saved at `evidence/08_pr.png`.
- Self-review: Checked `git diff main..coursework-batch-processor`. Confirmed only intended scaffold, implementation, tests, and config added; no watcher, pack, logs, or generated CSVs staged. Outcome: clean.

## 2. Test failure, diagnosis and fix

- Requirement and retained test: R1, `test_batch_calculator.py::test_add_with_whitespace_and_decimals`
- Expected result and actual failure: Expected `("OK", 20.0, "")` for `add 12.5 7.5`; stub raised `NotImplementedError`, failing pytest.
- Before/fix commits: Before `74300fd`; Fix `f173803`
- Failing/passing local runs: `python3 -m pytest -v test_batch_calculator.py` → failed (`evidence/01_local_fail.txt`); after fix → passed (`evidence/03_local_pass.txt`).
- Failing/passing CI runs: Fail `https://github.com/Gswift07/calculator/actions/runs/50133638988` (`evidence/02_ci_fail.png`, commit `74300fd`); Pass `https://github.com/Gswift07/calculator/actions/runs/50137349998` (`evidence/04_ci_pass.png`, commit `f173803`).
- CI diagnosis: Event `pull_request`, runner `ubuntu-latest`, job `tests`, failed step `Run repeatable check script`, log excerpt: `NotImplementedError: Complete process_calculation for the coursework`.
- Cause and implementation fix: Stub raised `NotImplementedError`. Implemented trimmed operation check against valid map, `float()` conversion with `ValueError` catch, division-zero check before calling `divide`, and returned required tuples.

## 3. Repeatable checks and local hook

- Common check script: `scripts/check.sh`; invoked locally `bash scripts/check.sh` and in CI `bash scripts/check.sh`.
- Prerequisites and hook installation: Activate venv, `python3 -m pip install -r requirements-dev.txt`, then `git config core.hooksPath hooks` (documented in `README.md`).
- Blocked commit attempt: Base commit `eb09f02`; temporary failing test added to `test_batch_calculator.py`. `git commit -m "Should be blocked by pre-commit hook"` failed (`evidence/10_hook_blocked.txt`).
- Permitted commit after the fix: Removed temporary test; commit succeeded with hash `cc0cbdd` (`evidence/11_hook_allowed.txt`).
- Hook limitations and independent CI checks: Local hooks can be bypassed or not installed; CI independently runs `scripts/check.sh` on fresh checkout.

## 4. Native and container batch runs

- Native normal/mixed runs: `python3 batch_runner.py data/normal.csv results.csv > evidence/06_normal_summary.txt 2> evidence/06_normal_errors.txt`; `python3 batch_runner.py data/mixed.csv mixed-results.csv > evidence/07_mixed_summary.txt 2> evidence/07_mixed_errors.txt`. Outputs match expected.
- Container build/run commands and image tag: `docker build -t calculator-batch:cw-local .` (`evidence/12_docker_build.txt`); runs in `evidence/13_docker_normal.txt` and `evidence/14_docker_mixed.txt`; tag `calculator-batch:cw-local`.
- Input/output transfer: `data/` mounted read-only at `/app/data`; `container-output/` mounted at `/app/output`.
- Mixed-run interpretation: 8 records: 4 succeeded, 4 failed. Row 2 `divide 9 0` → `ERROR,,DIVISION_BY_ZERO`; later row 3 `multiply 4 5` → `OK,20,`.
- Python version and Docker environment: Python 3.12.3; Docker Engine on Linux lab PC.

## 5. Container checks in CI during development

- Checked-out source commit and CI run: `82d9d9b`, URL `https://github.com/Gswift07/calculator/actions/runs/50152431867`, saved `evidence/15_ci_docker_smoke_pass.png`.
- Test gate, image build and smoke-test outcomes: `tests` job passed; `docker-smoke` job passed (build + smoke).
- Smoke fixture and expected-output check: `smoke-data/smoke.csv`, `smoke-data/smoke.expected.csv`; `scripts/smoke-test.sh` compares rows with numeric tolerance and exits non-zero on mismatch.
- Failure handling: `needs: tests` blocks image build when tests fail; smoke script fails CI when CSV output differs from expected.

## 6. Reproduction notes

- Checkout tested during development: `337f78e387e9ca599bf175909827a98051da8701` in `/tmp/fresh-checkout`.
- Documented setup and commands tried: Followed `README.md` setup, tests, batches, hook setup, Docker build/run, smoke test.
- Outcome and any limitations: All passed; noted Docker must be running locally.

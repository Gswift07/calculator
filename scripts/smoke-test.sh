#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."

IMAGE_TAG="${IMAGE_TAG:-calculator-batch:ci}"
OUT_DIR="$(mktemp -d)"
trap 'rm -rf "$OUT_DIR"' EXIT

docker build -t "$IMAGE_TAG" .

docker run --rm \
  -v "$(pwd)/smoke-data:/app/smoke-data:ro" \
  -v "$OUT_DIR:/app/out" \
  "$IMAGE_TAG" \
  python3 batch_runner.py smoke-data/smoke.csv /app/out/actual.csv

python3 - "$OUT_DIR/actual.csv" smoke-data/smoke.expected.csv <<'PY'
import csv, sys, math

actual_path, expected_path = sys.argv[1], sys.argv[2]

with open(actual_path, newline='', encoding='utf-8') as f:
    actual = list(csv.DictReader(f))
with open(expected_path, newline='', encoding='utf-8') as f:
    expected = list(csv.DictReader(f))

if len(actual) != len(expected):
    print(f"Row count mismatch: actual={len(actual)} expected={len(expected)}")
    sys.exit(1)

for i, (a, e) in enumerate(zip(actual, expected), start=1):
    for key in ('row', 'status', 'error_code'):
        if a[key] != e[key]:
            print(f"Row {i} {key} mismatch: actual={a[key]!r} expected={e[key]!r}")
            sys.exit(1)
    if e['result'] == '':
        if a['result'] != '':
            print(f"Row {i} expected empty result, got {a['result']!r}")
            sys.exit(1)
    else:
        if a['result'] == '':
            print(f"Row {i} expected numeric result {e['result']}, got empty")
            sys.exit(1)
        av = float(a['result'])
        ev = float(e['result'])
        if not math.isclose(av, ev, rel_tol=1e-9, abs_tol=1e-9):
            print(f"Row {i} result mismatch: actual={av} expected={ev}")
            sys.exit(1)

print("Smoke test passed: actual matches expected")
PY

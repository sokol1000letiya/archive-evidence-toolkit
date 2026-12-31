#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
OUT_DIR="${TMPDIR:-/tmp}/archive-evidence-demo"
rm -rf "$OUT_DIR"
mkdir -p "$OUT_DIR"

cd "$ROOT_DIR"
python3 -m archive_evidence validate examples/sample_records.jsonl
python3 -m archive_evidence audit examples/sample_records.jsonl \
  --format json --output "$OUT_DIR/audit.json"
python3 -m archive_evidence export examples/sample_records.jsonl \
  --format csv --output "$OUT_DIR/evidence.csv"
python3 -m archive_evidence export examples/sample_records.jsonl \
  --format markdown --output "$OUT_DIR/evidence.md"

printf 'Demo outputs: %s\n' "$OUT_DIR"
printf '  %s\n' "$OUT_DIR/audit.json" "$OUT_DIR/evidence.csv" "$OUT_DIR/evidence.md"

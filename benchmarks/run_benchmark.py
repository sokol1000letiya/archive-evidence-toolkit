from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from archive_evidence.io import audit_operations, load_jsonl, review_queue, validate


def main() -> int:
    records = load_jsonl(ROOT / "examples" / "demo_corpus.jsonl")
    audits = audit_operations(records)
    checks = {
        "valid_records": not validate(records),
        "record_count_preserved": len(records) == 6,
        "operation_count": len(audits) == 3,
        "three_layer_chain": any(row["record_count"] == 3 for row in audits),
        "conflict_detected": sum(bool(row["has_conflict"]) for row in audits) == 1,
        "review_queue_present": len(review_queue(records)) == 1,
    }
    for name, passed in checks.items():
        print(f"{'PASS' if passed else 'FAIL'} {name}")
    return 0 if all(checks.values()) else 1


if __name__ == "__main__":
    raise SystemExit(main())

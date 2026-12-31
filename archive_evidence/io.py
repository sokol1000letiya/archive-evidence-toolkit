from __future__ import annotations

import csv
import json
from pathlib import Path
from typing import Iterable

from .model import EvidenceRecord


def load_jsonl(path: str | Path) -> list[EvidenceRecord]:
    records: list[EvidenceRecord] = []
    for line_number, line in enumerate(Path(path).read_text(encoding="utf-8").splitlines(), 1):
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        try:
            records.append(EvidenceRecord.from_dict(json.loads(line)))
        except json.JSONDecodeError as exc:
            raise ValueError(f"line {line_number}: invalid JSON: {exc.msg}") from exc
    return records


def validate(records: Iterable[EvidenceRecord]) -> list[str]:
    errors: list[str] = []
    for index, record in enumerate(records, 1):
        for error in record.validate():
            errors.append(f"record {index}: {error}")
    return errors


def duplicates(records: Iterable[EvidenceRecord]) -> dict[str, list[int]]:
    groups: dict[str, list[int]] = {}
    for index, record in enumerate(records, 1):
        key = "|".join(record.fingerprint())
        if key.strip("|"):
            groups.setdefault(key, []).append(index)
    return {key: indexes for key, indexes in groups.items() if len(indexes) > 1}


def write_csv(records: Iterable[EvidenceRecord], path: str | Path) -> None:
    records = list(records)
    fieldnames = list(EvidenceRecord.__dataclass_fields__)
    with Path(path).open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(record.to_dict() for record in records)


def write_markdown(records: Iterable[EvidenceRecord], path: str | Path) -> None:
    rows = list(records)
    lines = [
        "# Evidence register",
        "",
        "| Operation | Date | Item | Quantity | Money | Source | Uncertainty |",
        "|---|---|---|---|---|---|---|",
    ]
    for record in rows:
        money = " ".join(part for part in (record.money_rub, record.money_kop) if part)
        source = record.source_pdf
        if record.archive_folio:
            source += f"; folio {record.archive_folio}"
        lines.append(
            "| " + " | ".join(
                value.replace("|", "\\|") for value in (
                    record.operation_id, record.date_event, record.item,
                    f"{record.quantity} {record.unit}".strip(), money,
                    source, record.uncertainty,
                )
            ) + " |"
        )
    Path(path).write_text("\n".join(lines) + "\n", encoding="utf-8")

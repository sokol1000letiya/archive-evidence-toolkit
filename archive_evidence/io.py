from __future__ import annotations

import csv
import json
import re
import zipfile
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


def review_queue(records: Iterable[EvidenceRecord]) -> list[EvidenceRecord]:
    """Return records that still need a human decision."""
    return [record for record in records if record.review_status in {"unreviewed", "uncertain"}]


def duplicate_groups(records: Iterable[EvidenceRecord]) -> list[list[EvidenceRecord]]:
    records = list(records)
    return [[records[index - 1] for index in indexes] for indexes in duplicates(records).values()]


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
        "| Operation | Date | Item | Quantity | Money | Source | Review | Uncertainty |",
        "|---|---|---|---|---|---|---|---|",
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
                    source, record.review_status, record.uncertainty,
                )
            ) + " |"
        )
    Path(path).write_text("\n".join(lines) + "\n", encoding="utf-8")


def write_json(records: Iterable[EvidenceRecord], path: str | Path) -> None:
    Path(path).write_text(
        json.dumps([record.to_dict() for record in records], ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )


def parse_locator(locator: str) -> tuple[str, int | None]:
    """Split ``file.pdf#page=12`` into a file and an optional PDF page."""
    match = re.fullmatch(r"(.+?)(?:#page=(\d+))?", locator.strip())
    if not match:
        raise ValueError(f"invalid source locator: {locator}")
    return match.group(1), int(match.group(2)) if match.group(2) else None


def write_obsidian(records: Iterable[EvidenceRecord], path: str | Path) -> None:
    """Write a vault-friendly Markdown register with stable evidence links."""
    rows = list(records)
    lines = ["---", "type: evidence-register", f"records: {len(rows)}", "---", "", "# Evidence register", ""]
    for record in rows:
        lines.extend([
            f"## {record.operation_id}",
            f"- source: `{record.source_pdf}`",
            f"- layer: `{record.record_layer}`",
            f"- date: `{record.date_event}`",
            f"- item: {record.item or '—'}",
            f"- quantity: {record.quantity or '—'} {record.unit}".rstrip(),
            f"- money: {record.money_rub or '—'} rubles {record.money_kop or '—'} kopeks",
            f"- review: `{record.review_status}`",
            f"- uncertainty: {record.uncertainty or 'none'}",
            "",
        ])
    Path(path).write_text("\n".join(lines), encoding="utf-8")


def write_docx(records: Iterable[EvidenceRecord], path: str | Path) -> None:
    """Create a dependency-free DOCX register (plain text paragraphs)."""
    rows = list(records)
    paragraphs = ["Evidence register", f"Records: {len(rows)}"]
    for record in rows:
        paragraphs.append(
            " | ".join((record.operation_id, record.date_event, record.item,
                        f"{record.quantity} {record.unit}".strip(),
                        f"{record.money_rub} rubles {record.money_kop} kopeks".strip(),
                        record.source_pdf, record.review_status))
        )
    xml_paragraphs = "".join(
        f"<w:p><w:r><w:t xml:space=\"preserve\">{_xml_escape(text)}</w:t></w:r></w:p>"
        for text in paragraphs
    )
    content_types = '''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="xml" ContentType="application/xml"/><Override PartName="/word/document.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"/></Types>'''
    rels = '''<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="word/document.xml"/></Relationships>'''
    document = f'''<?xml version="1.0" encoding="UTF-8" standalone="yes"?><w:document xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"><w:body>{xml_paragraphs}<w:sectPr/></w:body></w:document>'''
    with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as archive:
        archive.writestr("[Content_Types].xml", content_types)
        archive.writestr("_rels/.rels", rels)
        archive.writestr("word/document.xml", document)


def _xml_escape(value: str) -> str:
    return (value.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
            .replace('"', "&quot;").replace("'", "&apos;"))

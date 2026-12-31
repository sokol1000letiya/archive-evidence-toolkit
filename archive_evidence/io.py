from __future__ import annotations

import csv
import html
import json
import re
import zipfile
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable

from .model import EvidenceRecord


def load_jsonl(path: str | Path) -> list[EvidenceRecord]:
    text = Path(path).read_text(encoding="utf-8")
    if text.lstrip().startswith("["):
        try:
            data = json.loads(text)
        except json.JSONDecodeError as exc:
            raise ValueError(f"invalid JSON: {exc.msg}") from exc
        if not isinstance(data, list):
            raise ValueError("JSON input must be an array of records")
        return [EvidenceRecord.from_dict(item) for item in data]
    records: list[EvidenceRecord] = []
    for line_number, line in enumerate(text.splitlines(), 1):
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        try:
            records.append(EvidenceRecord.from_dict(json.loads(line)))
        except json.JSONDecodeError as exc:
            raise ValueError(f"line {line_number}: invalid JSON: {exc.msg}") from exc
    return records


def load_csv(path: str | Path) -> list[EvidenceRecord]:
    """Load a tabular export whose headers use the evidence field names."""
    with Path(path).open(encoding="utf-8", newline="") as handle:
        return [EvidenceRecord.from_dict(row) for row in csv.DictReader(handle)]


def load_obsidian(path: str | Path) -> list[EvidenceRecord]:
    """Load the compact bullet format produced by :func:`write_obsidian`."""
    records: list[EvidenceRecord] = []
    current: dict[str, str] | None = None
    key_map = {"source": "source_pdf", "layer": "record_layer", "date": "date_event",
               "item": "item", "quantity": "quantity", "money": "money_rub",
               "review": "review_status", "uncertainty": "uncertainty"}
    for line in Path(path).read_text(encoding="utf-8").splitlines():
        if line.startswith("## "):
            if current:
                records.append(EvidenceRecord.from_dict(current))
            current = {"operation_id": line[3:].strip(), "source_id": line[3:].strip()}
        elif current is not None and line.startswith("- ") and ": " in line:
            key, value = line[2:].split(": ", 1)
            field = key_map.get(key)
            if field:
                current[field] = value.strip("`")
    if current:
        records.append(EvidenceRecord.from_dict(current))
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


def audit_operations(records: Iterable[EvidenceRecord]) -> list[dict[str, object]]:
    """Build a non-destructive operation audit for duplicate-safe aggregation."""
    rows = list(records)
    grouped: dict[str, list[tuple[int, EvidenceRecord]]] = {}
    for index, record in enumerate(rows, 1):
        grouped.setdefault(record.operation_id, []).append((index, record))
    audit: list[dict[str, object]] = []
    for operation_id, entries in grouped.items():
        values = {(r.date_event, r.item, r.quantity, r.unit, r.money_rub, r.money_kop)
                  for _, r in entries}
        audit.append({
            "operation_id": operation_id,
            "canonical_record": min(index for index, _ in entries),
            "record_indexes": [index for index, _ in entries],
            "record_count": len(entries),
            "layers": sorted({r.record_layer for _, r in entries}),
            "sources": [r.source_pdf for _, r in entries],
            "review_statuses": sorted({r.review_status for _, r in entries}),
            "has_conflict": len(values) > 1,
        })
    return sorted(audit, key=lambda row: str(row["operation_id"]))


def write_audit(records: Iterable[EvidenceRecord], path: str | Path, format: str = "json") -> None:
    """Persist an operation audit as JSON or a flattened CSV."""
    rows = audit_operations(records)
    target = Path(path)
    if format == "json":
        target.write_text(json.dumps(rows, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        return
    if format != "csv":
        raise ValueError("audit format must be json or csv")
    fieldnames = ["operation_id", "canonical_record", "record_indexes", "record_count",
                  "layers", "sources", "review_statuses", "has_conflict"]
    with target.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        for row in rows:
            flattened = dict(row)
            for key in ("record_indexes", "layers", "sources", "review_statuses"):
                flattened[key] = " | ".join(str(value) for value in flattened[key])
            writer.writerow(flattened)


def write_html_report(records: Iterable[EvidenceRecord], path: str | Path) -> None:
    """Write a self-contained, dependency-free HTML audit report."""
    rows = list(records)
    audits = audit_operations(rows)
    uncertain = sum(record.review_status in {"unreviewed", "uncertain"} for record in rows)
    conflicts = sum(bool(row["has_conflict"]) for row in audits)

    def esc(value: object) -> str:
        return html.escape(str(value), quote=True)

    audit_rows = []
    for row in audits:
        status = "conflict" if row["has_conflict"] else "linked"
        audit_rows.append(
            "<tr><td><code>{}</code></td><td>{}</td><td>{}</td><td>{}</td>"
            "<td>{}</td><td><span class=\"badge {}\">{}</span></td></tr>".format(
                esc(row["operation_id"]), esc(row["record_count"]),
                esc(", ".join(str(value) for value in row["layers"])),
                esc("; ".join(str(value) for value in row["sources"])),
                esc(", ".join(str(value) for value in row["review_statuses"])),
                status, esc(status),
            )
        )
    record_rows = []
    for index, record in enumerate(rows, 1):
        money = " ".join(part for part in (record.money_rub, record.money_kop) if part)
        record_rows.append(
            "<tr><td>{}</td><td><code>{}</code></td><td>{}</td><td>{}</td>"
            "<td>{}</td><td><a href=\"{}\">{}</a></td><td>{}</td></tr>".format(
                index, esc(record.operation_id), esc(record.record_layer),
                esc(record.date_event), esc(" ".join(part for part in (record.quantity, record.unit) if part)),
                esc(record.source_pdf), esc(money or "—"), esc(record.review_status),
            )
        )
    document = f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Archive Evidence Audit</title>
<style>
body{{font:15px/1.5 system-ui,-apple-system,sans-serif;max-width:1180px;margin:2rem auto;padding:0 1rem;color:#17202a;background:#fbfcfe}}
h1,h2{{color:#163d67}} .cards{{display:flex;gap:1rem;flex-wrap:wrap;margin:1rem 0 2rem}}
.card{{background:#eef4fa;border-radius:10px;padding:1rem 1.4rem;min-width:130px}} .number{{font-size:1.8rem;font-weight:700}}
table{{border-collapse:collapse;width:100%;margin:1rem 0 2rem;background:white}} th,td{{border:1px solid #d9e1e8;padding:.55rem;text-align:left;vertical-align:top}} th{{background:#e8f0f7}}
code{{font-family:ui-monospace,SFMono-Regular,monospace}} a{{color:#1769aa}} .badge{{border-radius:1rem;padding:.15rem .5rem;background:#d7e9f8}} .badge.conflict{{background:#ffd9d9;color:#8a1717}}
.note{{background:#fff8df;border-left:4px solid #e2b93b;padding:.8rem 1rem}}
</style></head><body>
<h1>Archive Evidence Audit</h1>
<p class="note">Generated from validated evidence records. Repeated source copies are linked by operation ID; no source record is deleted.</p>
<div class="cards"><div class="card"><div class="number">{len(rows)}</div>records</div>
<div class="card"><div class="number">{len(audits)}</div>operations</div>
<div class="card"><div class="number">{uncertain}</div>needs review</div>
<div class="card"><div class="number">{conflicts}</div>conflicts</div></div>
<h2>Operation chains</h2><table><thead><tr><th>Operation</th><th>Records</th><th>Layers</th><th>Sources</th><th>Review states</th><th>Audit state</th></tr></thead><tbody>{''.join(audit_rows)}</tbody></table>
<h2>Evidence records</h2><table><thead><tr><th>#</th><th>Operation</th><th>Layer</th><th>Event date</th><th>Quantity</th><th>Money</th><th>Review</th></tr></thead><tbody>{''.join(record_rows)}</tbody></table>
</body></html>"""
    Path(path).write_text(document, encoding="utf-8")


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


@dataclass(frozen=True)
class SourceLocator:
    file: str
    page: int | None = None
    x: int | None = None
    y: int | None = None
    width: int | None = None
    height: int | None = None


def parse_locator_details(locator: str) -> SourceLocator:
    """Parse ``file.pdf#page=12&x=10&y=20&w=100&h=80`` locators."""
    match = re.fullmatch(r"([^#]+)(?:#(.+))?", locator.strip())
    if not match:
        raise ValueError(f"invalid source locator: {locator}")
    values: dict[str, int] = {}
    for pair in (match.group(2) or "").split("&"):
        if not pair:
            continue
        key, _, value = pair.partition("=")
        if key in {"page", "x", "y", "w", "h"}:
            if not value.isdigit() or int(value) < 0:
                raise ValueError(f"invalid locator value: {key}={value}")
            values[key] = int(value)
    if "page" in values and values["page"] == 0:
        raise ValueError("PDF pages start at 1")
    return SourceLocator(match.group(1), values.get("page"), values.get("x"), values.get("y"),
                         values.get("w"), values.get("h"))


def parse_locator(locator: str) -> tuple[str, int | None]:
    """Backward-compatible file/page view of a source locator."""
    parsed = parse_locator_details(locator)
    return parsed.file, parsed.page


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

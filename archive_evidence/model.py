from __future__ import annotations

from dataclasses import MISSING, asdict, dataclass, fields
from typing import Any


SCHEMA_VERSION = "1.1"
REQUIRED = ("source_id", "operation_id", "source_pdf")


@dataclass
class EvidenceRecord:
    source_id: str
    operation_id: str
    source_pdf: str
    date_document: str = ""
    date_event: str = ""
    record_type: str = ""
    record_layer: str = "source"  # source, operation, or summary
    item: str = ""
    quantity: str = ""
    unit: str = ""
    money_rub: str = ""
    money_kop: str = ""
    archive_folio: str = ""
    transcription: str = ""
    normalized_text: str = ""
    uncertainty: str = ""
    notes: str = ""
    duplicate_of: str = ""
    review_status: str = "unreviewed"  # unreviewed, reviewed, uncertain, approved
    confidence: str = ""
    reviewed_by: str = ""
    reviewed_at: str = ""
    schema_version: str = SCHEMA_VERSION

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> "EvidenceRecord":
        values: dict[str, Any] = {}
        for field in fields(cls):
            if field.name in data:
                values[field.name] = data[field.name]
            elif field.default is not MISSING:
                values[field.name] = field.default
            else:
                values[field.name] = ""
        return cls(**values)

    def to_dict(self) -> dict[str, str]:
        return {key: str(value) for key, value in asdict(self).items()}

    def validate(self) -> list[str]:
        errors: list[str] = []
        for field in REQUIRED:
            if not getattr(self, field).strip():
                errors.append(f"missing {field}")
        if self.record_layer not in {"source", "operation", "summary"}:
            errors.append("record_layer must be source, operation, or summary")
        if self.review_status not in {"unreviewed", "reviewed", "uncertain", "approved"}:
            errors.append("review_status must be unreviewed, reviewed, uncertain, or approved")
        return errors

    def fingerprint(self) -> tuple[str, str, str, str]:
        """A conservative fingerprint for repeated source copies of one operation."""
        return (
            self.operation_id.strip(),
            self.date_event.strip(),
            self.item.strip().lower(),
            self.quantity.strip().lower(),
        )

from __future__ import annotations

from dataclasses import dataclass, asdict
from typing import Any


REQUIRED = ("source_id", "operation_id", "source_pdf")


@dataclass
class EvidenceRecord:
    source_id: str
    operation_id: str
    source_pdf: str
    date_document: str = ""
    date_event: str = ""
    record_type: str = ""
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

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> "EvidenceRecord":
        values = {field: data.get(field, "") for field in cls.__dataclass_fields__}
        return cls(**values)

    def to_dict(self) -> dict[str, str]:
        return {key: str(value) for key, value in asdict(self).items()}

    def validate(self) -> list[str]:
        errors: list[str] = []
        for field in REQUIRED:
            if not getattr(self, field).strip():
                errors.append(f"missing {field}")
        if self.uncertainty and not self.uncertainty.strip():
            errors.append("uncertainty must be text")
        return errors

    def fingerprint(self) -> tuple[str, str, str, str]:
        """A conservative fingerprint for repeated source copies of one operation."""
        return (
            self.operation_id.strip(),
            self.date_event.strip(),
            self.item.strip().lower(),
            self.quantity.strip().lower(),
        )

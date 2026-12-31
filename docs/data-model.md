# Evidence data model

Each JSONL line is one observation from one source layer. The `operation_id` groups observations that describe the same historical operation while keeping their different source locations.

The minimum traceability fields are:

| Field | Meaning |
|---|---|
| `source_id` | Stable identifier for the archive case or publication |
| `operation_id` | Stable identifier for the historical operation |
| `source_pdf` | PDF filename and page locator |
| `archive_folio` | Archival leaf when it can be read confidently |
| `date_document` | Date written on the record |
| `date_event` | Date or period of the operation described |
| `uncertainty` | What remains unclear in the reading or interpretation |

`date_document` and `date_event` must remain separate. A later annual report can describe an earlier sale. A publication can reproduce an archival operation without being the original document. The toolkit therefore detects repeated `operation_id` values instead of adding them together.

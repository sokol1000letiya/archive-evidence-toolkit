# Workflow

1. Create one JSONL record for each source observation.
2. Keep `record_layer=source` for the literal document, `operation` for the normalized event, and `summary` for a later aggregate.
3. Give every related record the same `operation_id`; this lets `deduplicate` reveal repeated copies without deleting evidence.
4. Run `validate` and `deduplicate` before any totals are calculated.
5. Run `audit` to inspect repeated copies and conflicts without deleting evidence.
6. Run `review` and resolve every `unreviewed` or `uncertain` record against the scan.
7. Export a machine-readable JSON/CSV register and a human-readable Markdown, Obsidian, or DOCX register.
8. Commit the schema and transformation history. Never put private scans, unpublished notes, or dissertation-specific examples in this repository.

## Review states

`unreviewed` means no human check has been recorded. `uncertain` means a reviewer found an unresolved reading. `reviewed` means the source was checked. `approved` means the record is ready for downstream analysis.

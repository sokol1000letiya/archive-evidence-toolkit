# Archive Evidence Toolkit

Archive Evidence Toolkit is a small, reproducible toolkit for turning handwritten archival scans into traceable research data.

It is designed around one rule: a number or quotation is useful only when a researcher can return to the exact source page and see how it was obtained.

The toolkit stores an archival observation together with:

- the source and operation identifiers;
- document and event dates;
- transcription and normalized text;
- quantities and money values;
- PDF page and archival folio locators;
- uncertainty notes;
- an operation identifier used to detect repeated copies of one transaction.

The repository contains code, schemas, tests, and synthetic examples. Research scans and private archival notes are kept outside the public software repository.

## Current release

The command line interface can:

```bash
python -m archive_evidence validate examples/sample_records.jsonl
python -m archive_evidence deduplicate examples/sample_records.jsonl
python -m archive_evidence export examples/sample_records.jsonl --format csv --output /tmp/archive.csv
python -m archive_evidence export examples/sample_records.jsonl --format markdown --output /tmp/archive.md
python -m archive_evidence review examples/sample_records.jsonl
python -m archive_evidence audit examples/sample_records.jsonl --format csv --output /tmp/audit.csv
python -m archive_evidence export examples/sample_records.jsonl --format obsidian --output /tmp/archive.md
python -m archive_evidence export examples/sample_records.jsonl --format docx --output /tmp/archive.docx
python -m archive_evidence import /tmp/archive.csv --format csv --output /tmp/reimported.json
```

The input format is JSON Lines: one evidence record per line. CSV and the compact Obsidian export can be imported back into JSON. A complete synthetic example is in `examples/sample_records.jsonl`.

Source locators can include a PDF page and an optional image rectangle, for example `document.pdf#page=12&x=10&y=20&w=100&h=80`.

`audit` groups records by `operation_id` without deleting repeated source copies. It reports the canonical row, all linked rows, layers, source locators, review states, and whether the operation has conflicting values.

## Why this project exists

Handwritten archival work often mixes three different layers: the original record, the historical operation described by it, and a later summary table. Mixing them causes duplicated totals and citations that cannot be checked. This toolkit keeps those layers connected but distinct.

## Roadmap

- add PDF-image locator helpers;
- add import adapters for Obsidian notes and existing tabular data;
- publish a versioned schema and example corpus with clear reuse rights.

## Maintainer

This is an early research-software release. It is maintained as a general-purpose tool for traceable work with handwritten historical sources.

## License

MIT for the software in this repository. The example records are synthetic and contain no archival scan images.

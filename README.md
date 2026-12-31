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

## Current MVP

The command line interface can:

```bash
python -m archive_evidence validate examples/sample_records.jsonl
python -m archive_evidence deduplicate examples/sample_records.jsonl
python -m archive_evidence export examples/sample_records.jsonl --format csv --output /tmp/archive.csv
python -m archive_evidence export examples/sample_records.jsonl --format markdown --output /tmp/archive.md
```

The input format is JSON Lines: one evidence record per line. A complete example is in `examples/sample_records.jsonl`.

## Why this project exists

Handwritten archival work often mixes three different layers: the original record, the historical operation described by it, and a later summary table. Mixing them causes duplicated totals and citations that cannot be checked. This toolkit keeps those layers connected but distinct.

## Roadmap

- add a review queue for uncertain readings;
- add PDF-image locator helpers;
- add DOCX export with source links;
- add import adapters for Obsidian notes and existing archival tables;
- publish a versioned schema and example corpus with clear reuse rights.

## Maintainer

This is an early research-software release. It is maintained by the project author while it is being tested on archival handwriting from the North Caucasus.

## License

MIT for the software in this repository. The example records are synthetic and contain no archival scan images.

# Synthetic case study: one transaction, three archival layers

This case study is deliberately synthetic. It contains no scan, personal data,
or unpublished archival material. Its purpose is to show how the toolkit keeps
evidence traceable when the same historical operation appears in several
documents.

## The research problem

Suppose a researcher finds three statements about one shipment:

1. a letter records the dispatch;
2. a ledger records the receipt;
3. an annual table repeats the amount in a summary row.

The three rows are evidence of one event, not three independent shipments. A
spreadsheet that simply sums every row will overstate the total. The toolkit
solves this by retaining every source observation while assigning the same
`operation_id` to the related rows.

## Minimal record set

The fixture in `examples/demo_corpus.jsonl` contains this pattern:

```json
{"record_id":"letter-001","record_layer":"source","operation_id":"op-001","source_id":"letter-book","locator":{"document":"synthetic-letter.pdf","page":12},"transcription":"Sent 10 poods of salt","review_status":"reviewed"}
{"record_id":"ledger-001","record_layer":"source","operation_id":"op-001","source_id":"ledger","locator":{"document":"synthetic-ledger.pdf","page":44},"transcription":"Received 10 poods of salt","review_status":"reviewed"}
{"record_id":"summary-001","record_layer":"summary","operation_id":"op-001","source_id":"annual-table","locator":{"document":"synthetic-summary.pdf","page":3},"normalized_quantity":{"value":10,"unit":"pood"},"review_status":"reviewed"}
```

Each source page remains citable. The shared operation identifier tells an
audit that these records should be inspected together rather than added three
times.

## Reproduce the audit

From the repository root:

```bash
python -m archive_evidence validate examples/demo_corpus.jsonl
python -m archive_evidence deduplicate examples/demo_corpus.jsonl
python -m archive_evidence audit examples/demo_corpus.jsonl \
  --format markdown --output /tmp/demo-audit.md
python -m archive_evidence report examples/demo_corpus.jsonl \
  --output /tmp/demo-report.html
```

The audit preserves the letter, ledger and summary as linked evidence. It also
marks the intentionally conflicting synthetic operation and the uncertain
reading, so a reviewer can resolve them against the scan before calculating
totals.

## What a research team gets

- a source register with page-level locators;
- a non-destructive duplicate audit grouped by historical operation;
- explicit conflict and uncertainty flags;
- exports to CSV, JSON, Markdown, Obsidian and DOCX;
- a self-contained HTML report that can be attached to a research note;
- a reproducible synthetic fixture suitable for teaching and CI.

The same workflow can be applied to letters, account books, inventories,
receipts, maps or other handwritten sources. The public repository contains
only synthetic examples; researchers keep scans and restricted notes in their
own secure workspace.

# Research Workflow Pack

This document is the reusable, domain-neutral method for a researcher who wants
to work with handwritten scans using ChatGPT or another assistant. It is not a
replacement for reading the image: the assistant proposes a transcription, and
the researcher approves every value that enters a conclusion.

## The six-stage workflow

1. **Intake** — record collection, item, scan filename, page numbering and
   access restrictions. Never rename away the original identifier.
2. **Evidence capture** — make one record for each observation and preserve the
   exact transcription, normalized Russian text, page locator and uncertainty.
3. **Operation linking** — assign one `operation_id` when a letter, ledger row
   and summary describe the same historical operation. Keep every source row.
4. **Human review** — resolve handwriting, dates, units and currency against the
   page image. Use `uncertain` rather than guessing.
5. **Aggregation** — calculate totals only from an explicitly chosen layer and
   document the rule. Do not sum source copies and summaries together.
6. **Publication** — export tables and narrative separately; every published
   number keeps a PDF page/folio locator and a link to the source record.

## Minimal record rule

Each record should answer: *what is it, where is it, what does it say, how sure
are we, and which other record describes the same operation?* The public schema
is the contract. Private scans remain local and should not be committed.

## Suggested assistant protocol

Ask the assistant to return four blocks: (1) literal reading, (2) modernized
translation, (3) structured fields, and (4) unresolved questions. The assistant
must never silently repair a number or merge two records. When a table repeats a
letter, mark the relationship with `operation_id` and let the audit expose the
duplicate instead of deleting it.

## Privacy and reproducibility

Use synthetic fixtures when sharing a bug or example. Keep personal data and
unpublished scans outside Git, and include a short `README` describing the local
folder layout. A reproducible result is a result another researcher can inspect,
not one that hides the uncertain readings.

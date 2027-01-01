# Archive Evidence Toolkit

**Traceable transcription and provenance for handwritten archives** — a
duplicate-safe research toolkit for archival evidence, source citation and
digital humanities workflows.

[![Tests](https://github.com/sokol1000letiya/archive-evidence-toolkit/actions/workflows/test.yml/badge.svg)](https://github.com/sokol1000letiya/archive-evidence-toolkit/actions/workflows/test.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-blue.svg)](pyproject.toml)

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

## Why it matters

Historical transcription is not only OCR. A single event can appear in a letter,
a ledger and a later summary. If those layers are flattened, totals are easily
counted twice and a future reader cannot tell which number came from which page.
Archive Evidence Toolkit makes that chain explicit:

`source record -> historical operation -> summary`

Each layer keeps its own locator, while `operation_id` lets an audit show related
copies without deleting evidence. Uncertain readings remain visible instead of
being silently promoted to facts. This makes the project useful for archives,
libraries, museums, family-history projects and digital-humanities teams that
need a small, inspectable alternative to an opaque spreadsheet.

## Current release

The command line interface can:

```bash
python -m archive_evidence validate examples/sample_records.jsonl
python -m archive_evidence deduplicate examples/sample_records.jsonl
python -m archive_evidence export examples/sample_records.jsonl --format csv --output /tmp/archive.csv
python -m archive_evidence export examples/sample_records.jsonl --format markdown --output /tmp/archive.md
python -m archive_evidence review examples/sample_records.jsonl
python -m archive_evidence audit examples/sample_records.jsonl --format csv --output /tmp/audit.csv
python -m archive_evidence report examples/demo_corpus.jsonl --output /tmp/archive-report.html
python -m archive_evidence export examples/sample_records.jsonl --format obsidian --output /tmp/archive.md
python -m archive_evidence export examples/sample_records.jsonl --format docx --output /tmp/archive.docx
python -m archive_evidence import /tmp/archive.csv --format csv --output /tmp/reimported.json
python -m archive_evidence init my-archive --name "My Corpus"
```

The input format is JSON Lines: one evidence record per line. CSV and the compact Obsidian export can be imported back into JSON. A complete synthetic example is in `examples/sample_records.jsonl`.

Source locators can include a PDF page and an optional image rectangle, for example `document.pdf#page=12&x=10&y=20&w=100&h=80`.

`audit` groups records by `operation_id` without deleting repeated source copies. It reports the canonical row, all linked rows, layers, source locators, review states, and whether the operation has conflicting values.

`report` creates a self-contained HTML page with operation chains, review counts,
conflict flags and source links. The report has no JavaScript or external assets,
so it can be attached to a research note or opened offline.

## Reproducible demo

The demo is deliberately synthetic and runs without network access or optional
dependencies:

```bash
./scripts/demo.sh
```

It validates the fixture, creates a duplicate-aware audit, builds CSV and
Markdown exports, and prints the output directory. The same commands can be
copied into a notebook, a CI job or a teaching workshop.

For a clean local install:

```bash
python3 -m pip install .
archive-evidence validate examples/sample_records.jsonl
```

The machine-readable contract is in
[schema/evidence-record.schema.json](schema/evidence-record.schema.json), and
the deterministic integrity benchmark runs with
`python3 benchmarks/run_benchmark.py`.

The synthetic audit is built by the included `build-demo` workflow and attached
to each successful Actions run as a downloadable artifact. It contains no
private scans and no external JavaScript or tracking code. GitHub Pages can be
enabled later if a hosted URL is needed.

## Synthetic case study

See [docs/case-study.md](docs/case-study.md) for a complete, domain-neutral
example showing how one transaction can appear in a letter, ledger and annual
summary without being counted three times.

For a ready-to-copy profile introduction, see
[docs/profile-readme-snippet.md](docs/profile-readme-snippet.md).

## Start a new corpus

The repository also includes a domain-neutral [Research Workflow Pack](docs/research-workflow-pack.md),
copy-ready [prompts](prompts/README.md), and a safe starter layout. The `init`
command creates only metadata folders and an empty JSONL file; it never copies
scans or overwrites existing files. Keep unpublished scans in the ignored local
folder and commit only synthetic examples or approved research data.

An optional ChatGPT/MCP adapter is described in
[docs/mcp-architecture.md](docs/mcp-architecture.md). MCP is not required: the
CLI remains the reference workflow and is the safer default for private scans.
If needed, install the isolated extra with
`python -m pip install 'archive-evidence-toolkit[mcp]'` and run
`ARCHIVE_EVIDENCE_ROOT=/path/to/project archive-evidence-mcp`.
See [docs/chatgpt-integration.md](docs/chatgpt-integration.md) for the exact
boundary between the ready local workflow and a future hosted app.
Release details for the current tagged version are in
[docs/release-notes-v0.5.1.md](docs/release-notes-v0.5.1.md).
For the Obsidian workflow, start with
[docs/obsidian-setup.md](docs/obsidian-setup.md) and copy the synthetic
[starter vault](obsidian-vault/README.md).

## Research-software guarantees

- **Traceability:** every numeric or textual observation can point to a PDF page,
  folio and optional image rectangle.
- **Uncertainty is data:** unclear handwriting is recorded as uncertainty and
  review status, not erased by normalization.
- **Duplicate-aware totals:** audits connect repeated copies of one operation;
  they do not silently discard the original records.
- **Round-trip exports:** CSV, JSON, Markdown, Obsidian and DOCX exports are
  generated from the same validated record model.
- **No hidden corpus:** public fixtures are synthetic, so the repository can be
  cloned, tested and reused without access to a private collection.

## Scope and non-goals

This is an evidence-organization toolkit, not an OCR engine, an automatic
historian, or a replacement for reading the scan. Human review remains part of
the workflow. The package does not claim that a normalized value is correct
unless a researcher records and approves that decision.

### Search terms

`handwritten archives` · `archival transcription` · `historical documents` ·
`research data provenance` · `digital humanities` · `source citation` ·
`duplicate-safe audit`

## Why this project exists

Handwritten archival work often mixes three different layers: the original record, the historical operation described by it, and a later summary table. Mixing them causes duplicated totals and citations that cannot be checked. This toolkit keeps those layers connected but distinct.

## Roadmap

See [ROADMAP.md](ROADMAP.md) for the public, versioned plan. Near-term work is
focused on better page-image annotation, larger licensed synthetic fixtures,
and interoperability with research data packages. Feature requests should
include a concrete evidence-traceability use case.

Maintainer automation and Codex usage are documented in
[docs/maintainer-workflow.md](docs/maintainer-workflow.md); the project keeps
human review in the loop for schema, provenance and release decisions.

## Citation

If the toolkit is useful in a paper, teaching package or dataset, cite the
repository using [CITATION.cff](CITATION.cff). Please do not publish private
scans or personal data in an issue or pull request.

## Maintainer

This is an early research-software release. It is maintained as a general-purpose tool for traceable work with handwritten historical sources.

## License

MIT for the software in this repository. The example records are synthetic and contain no archival scan images.

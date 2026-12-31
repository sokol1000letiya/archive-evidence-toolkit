# Open-source program application draft

## Project

**Archive Evidence Toolkit** is an open research-software toolkit for turning handwritten archival scans into traceable datasets. It connects a transcription, normalized text, quantities, money values, uncertainty notes, and exact PDF or archival-folio locators. It also detects when one historical operation appears in more than one source layer, such as a letter, a ledger, and an annual summary.

## Role

Primary maintainer.

## Planned use of Codex

- develop and test importers for archival evidence records;
- review pull requests and improve test coverage;
- build reliable CSV, Markdown, Obsidian, and DOCX exports;
- maintain release notes and documentation;
- help contributors preserve provenance and uncertainty instead of silently changing historical readings.

## Current status

Version 0.4.2 is a public research-software release with a validated evidence
model, thirteen unit tests, duplicate-aware operation audits, CSV/JSON/Markdown/
Obsidian/DOCX exports, a reproducible offline demo, CI, a public roadmap and
contributor/security guidance. The repository intentionally contains only
synthetic, domain-neutral fixtures.

The release also includes a self-contained HTML audit report, a formal JSON
Schema, a deterministic integrity benchmark, a larger synthetic corpus with
intentional conflicts and uncertainty, and a manual PyPI publishing workflow.

No adoption, download, or user numbers are claimed here. They should be added
only when they can be verified from the public repository. The project is
important because it addresses a recurring integrity problem in handwritten
source work: preserving page-level provenance while distinguishing repeated
copies of the same historical operation.

# Changelog

## 0.5.1 - 2027-01-01

- added a reusable, domain-neutral workflow guide and five privacy-aware prompts;
- added `archive-evidence init` for a non-destructive local project scaffold;
- added an optional MCP adapter for local validation, audits, review queues and exports;
- restricted MCP file access to the configured local project root and added `init_project`;
- added synthetic-fixture tests for the MCP local operations.
- documented ChatGPT/other-assistant onboarding and the hosted-app boundary.
- kept the CLI as the reference workflow; no scans or private corpus data were added.

## 0.4.5 - 2027-01-01

- added a public synthetic case study explaining source, operation and summary layers;
- added a social-preview SVG for repository sharing;
- aligned package metadata with the current discoverability release.

## 0.3.0 - 2026-12-03

- Added a reproducible offline synthetic demo script.
- Added research-software positioning, scope and citation guidance.
- Added `CITATION.cff`, public roadmap, security policy and code of conduct.
- Added issue forms and a pull-request checklist focused on provenance/privacy.
- Added a safe maintainer/Codex workflow document.
- Made package metadata more discoverable for research-software users.

## 0.4.0 - 2026-12-03

- added a self-contained HTML audit report and `report` CLI command;
- added an expanded synthetic corpus with intentional conflict and uncertainty;
- added a public JSON Schema and deterministic integrity benchmark;
- added a manual PyPI release workflow and monthly GitHub Actions Dependabot updates;
- added CI checks for report generation and benchmark expectations.

## 0.4.1 - 2026-12-03

- added a workflow for building and downloading the public synthetic HTML demo;
- documented the no-tracking, no-private-data demo artifact.

## 0.4.2 - 2026-12-03

- changed the demo workflow to upload a standalone artifact without requiring
  repository Pages settings;
- kept hosted Pages as an optional deployment path rather than a CI dependency.

## 0.2.0 - 2026-12-31

- Added schema version 1.1 with source/operation/summary layers.
- Added review statuses, confidence, reviewer, and review queue.
- Added JSON, Obsidian, and dependency-free DOCX exports.
- Added source-locator parsing and workflow/schema documentation.
- Replaced all examples with synthetic, domain-neutral records.

## 0.2.1 - 2026-12-31

- Added CSV and Obsidian import adapters.
- Added round-trip tests for tabular and note exports.

## 0.2.2 - 2026-12-31

- Added structured PDF page and image-coordinate locators.
- Added validation for page numbers and bounding-box fields.

## 0.2.3 - 2026-12-31

- Added a non-destructive operation audit for duplicate-safe aggregation.
- Added conflict detection across repeated source layers.

## 0.2.4 - 2026-12-31

- Added JSON/CSV persistence for operation audits.
- Added CI smoke checks for validation and audit commands.

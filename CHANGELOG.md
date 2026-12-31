# Changelog

## 0.1.0 - 2026-12-31

- Added the first evidence record schema.
- Added JSONL validation.
- Added conservative duplicate detection by operation, date, item, and quantity.
- Added CSV and Markdown exports.
- Added synthetic examples and unit tests.
# Changelog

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

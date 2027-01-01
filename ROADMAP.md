# Public roadmap

The roadmap is intentionally small and testable. It describes direction, not a
promise of automatic acceptance or a fixed release date.

## Completed in 0.5.1

- reusable Research Workflow Pack and privacy-aware prompt templates;
- non-destructive `init` starter project command;
- optional local MCP adapter with root-bound paths and synthetic-fixture tests;
- onboarding documentation for ChatGPT and other assistants;
- release notes and a versioned `v0.5.1` tag.

## Next

- add a helper for opening a PDF page and recording a normalized image bounding
  box without changing the source file;
- expand the synthetic fixture with uncertain readings, monetary conversions and
  a three-layer operation audit;
- document a stable `1.1` schema and a migration example for older JSONL files;
- add a machine-readable export suitable for frictionless-data style packages.
- evaluate a hosted MCP/Apps SDK deployment only after privacy, authentication
  and data-retention requirements are approved.

## Later

- optional adapters for common research-data formats;
- a small review UI that never edits the original scan;
- a licensed benchmark of handwriting transcription edge cases.

## Explicit non-goals

- automatic publication of private scans;
- claims of OCR accuracy without a labeled benchmark;
- destructive deduplication that removes source evidence.

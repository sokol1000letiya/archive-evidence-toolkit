# Public roadmap

The roadmap is intentionally small and testable. It describes direction, not a
promise of automatic acceptance or a fixed release date.

## Next

- add a helper for opening a PDF page and recording a normalized image bounding
  box without changing the source file;
- expand the synthetic fixture with uncertain readings, monetary conversions and
  a three-layer operation audit;
- document a stable `1.1` schema and a migration example for older JSONL files;
- add a machine-readable export suitable for frictionless-data style packages.

## Later

- optional adapters for common research-data formats;
- a small review UI that never edits the original scan;
- a licensed benchmark of handwriting transcription edge cases.

## Explicit non-goals

- automatic publication of private scans;
- claims of OCR accuracy without a labeled benchmark;
- destructive deduplication that removes source evidence.

# Synthetic examples

All records in this directory are invented, domain-neutral fixtures. They do
not reproduce a real archive, person, place, currency ledger or dissertation.

- `sample_records.jsonl` is the smallest two-record quickstart.
- `demo_corpus.jsonl` contains three operation chains, a repeated source copy,
  an intentional conflict and an uncertain handwriting reading.

Try the full audit:

```bash
python3 -m archive_evidence validate examples/demo_corpus.jsonl
python3 -m archive_evidence report examples/demo_corpus.jsonl --output /tmp/archive-report.html
```

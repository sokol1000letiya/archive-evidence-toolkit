# Benchmark

The benchmark fixture is intentionally small and deterministic. It checks the
properties that matter for evidence integrity rather than pretending to measure
handwriting OCR accuracy:

- three historical operations are represented;
- one operation has three linked source layers;
- one operation has a conflicting quantity across sources;
- one record remains in the human-review queue;
- no source record is removed by the audit.

Run it with:

```bash
python3 benchmarks/run_benchmark.py
```

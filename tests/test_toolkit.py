import json
import tempfile
import unittest
from pathlib import Path

from archive_evidence.io import duplicates, load_jsonl, parse_locator, review_queue, validate, write_docx, write_markdown


class ToolkitTests(unittest.TestCase):
    def setUp(self):
        self.records = load_jsonl("examples/sample_records.jsonl")

    def test_sample_is_valid(self):
        self.assertEqual(validate(self.records), [])

    def test_duplicate_operation_is_detected(self):
        found = duplicates(self.records)
        self.assertEqual(list(found.values()), [[1, 2]])

    def test_markdown_export_keeps_source_locator(self):
        with tempfile.TemporaryDirectory() as directory:
            target = Path(directory) / "evidence.md"
            write_markdown(self.records, target)
            text = target.read_text(encoding="utf-8")
            self.assertIn("COLLECTION-DEMO-DOC-001.pdf#page=12", text)
            self.assertIn("DEMO-OP-001", text)

    def test_review_queue_only_returns_unreviewed_records(self):
        self.assertEqual(len(review_queue(self.records)), 1)

    def test_locator_parser_and_docx_export(self):
        self.assertEqual(parse_locator("demo.pdf#page=12"), ("demo.pdf", 12))
        with tempfile.TemporaryDirectory() as directory:
            target = Path(directory) / "evidence.docx"
            write_docx(self.records, target)
            self.assertTrue(target.read_bytes().startswith(b"PK"))


if __name__ == "__main__":
    unittest.main()

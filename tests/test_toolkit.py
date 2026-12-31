import json
import tempfile
import unittest
from pathlib import Path

from archive_evidence.io import duplicates, load_jsonl, validate, write_markdown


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
            self.assertIn("I49-O1-D001.pdf#page=12", text)
            self.assertIn("I49-D001-SALT-1811-01", text)


if __name__ == "__main__":
    unittest.main()

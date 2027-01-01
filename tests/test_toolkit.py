import json
import io
import contextlib
import json
import os
import tempfile
import unittest
from unittest import mock
from pathlib import Path

from archive_evidence.cli import main
from archive_evidence.mcp_server import _safe_path, _transport_config, health_status, audit_local, export_local, review_local, validate_local
from archive_evidence.io import (audit_operations, duplicates, load_csv, load_jsonl, load_obsidian, parse_locator,
                                 parse_locator_details,
                                 review_queue, validate, write_csv, write_docx, write_markdown,
                                 write_obsidian, write_audit, write_html_report)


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
        self.assertEqual(parse_locator_details("demo.pdf#page=12&x=10&y=20&w=100&h=80").width, 100)
        with tempfile.TemporaryDirectory() as directory:
            target = Path(directory) / "evidence.docx"
            write_docx(self.records, target)
            self.assertTrue(target.read_bytes().startswith(b"PK"))

    def test_csv_and_obsidian_round_trip(self):
        with tempfile.TemporaryDirectory() as directory:
            csv_path = Path(directory) / "records.csv"
            md_path = Path(directory) / "records.md"
            write_csv(self.records, csv_path)
            write_obsidian(self.records, md_path)
            self.assertEqual(len(load_csv(csv_path)), 2)
            imported = load_obsidian(md_path)
            self.assertEqual([r.operation_id for r in imported], ["DEMO-OP-001", "DEMO-OP-001"])

            json_path = Path(directory) / "records.json"
            json_path.write_text('[{"source_id":"S","operation_id":"O","source_pdf":"demo.pdf"}]', encoding="utf-8")
            self.assertEqual(load_jsonl(json_path)[0].operation_id, "O")

    def test_public_fixture_has_no_project_specific_identifiers(self):
        text = Path("examples/sample_records.jsonl").read_text(encoding="utf-8").lower()
        for forbidden in ("и-49", "i49", "кумыков", "кавказ"):
            self.assertNotIn(forbidden, text)

    def test_operation_audit_is_non_destructive_and_flags_no_conflict(self):
        audit = audit_operations(self.records)
        self.assertEqual(len(audit), 1)
        self.assertEqual(audit[0]["record_indexes"], [1, 2])
        self.assertFalse(audit[0]["has_conflict"])

    def test_operation_audit_exports_json_and_csv(self):
        with tempfile.TemporaryDirectory() as directory:
            json_path = Path(directory) / "audit.json"
            csv_path = Path(directory) / "audit.csv"
            write_audit(self.records, json_path)
            write_audit(self.records, csv_path, "csv")
            self.assertIn("DEMO-OP-001", json_path.read_text(encoding="utf-8"))
            self.assertIn("record_indexes", csv_path.read_text(encoding="utf-8"))

    def test_cli_validate_and_audit_smoke(self):
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            self.assertEqual(main(["validate", "examples/sample_records.jsonl"]), 0)
        self.assertIn("valid: 2 records", output.getvalue())
        with tempfile.TemporaryDirectory() as directory:
            target = Path(directory) / "audit.json"
            with contextlib.redirect_stdout(io.StringIO()):
                self.assertEqual(main([
                    "audit", "examples/sample_records.jsonl",
                    "--format", "json", "--output", str(target),
                ]), 0)
            self.assertIn("DEMO-OP-001", target.read_text(encoding="utf-8"))

    def test_cli_init_is_non_destructive(self):
        with tempfile.TemporaryDirectory() as directory:
            target = Path(directory) / "project"
            with contextlib.redirect_stdout(io.StringIO()):
                self.assertEqual(main(["init", str(target), "--name", "Demo Corpus"]), 0)
            self.assertIn("Demo Corpus", (target / "README.md").read_text(encoding="utf-8"))
            records = target / "data" / "records.jsonl"
            records.write_text("keep this\n", encoding="utf-8")
            with contextlib.redirect_stdout(io.StringIO()):
                self.assertEqual(main(["init", str(target), "--name", "Changed"]), 0)
            self.assertEqual(records.read_text(encoding="utf-8"), "keep this\n")

    def test_mcp_paths_stay_inside_local_root(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            self.assertEqual(_safe_path("data/records.jsonl", root=root), (root / "data/records.jsonl").resolve())
            with self.assertRaises(ValueError):
                _safe_path("../outside.jsonl", root=root)

    def test_remote_mcp_requires_explicit_opt_in_and_token(self):
        with mock.patch.dict(os.environ, {"MCP_TRANSPORT": "streamable-http", "MCP_ALLOW_REMOTE": "0", "MCP_AUTH_TOKEN": ""}, clear=False):
            with self.assertRaises(RuntimeError):
                _transport_config()
        with mock.patch.dict(os.environ, {"MCP_TRANSPORT": "streamable-http", "MCP_ALLOW_REMOTE": "1", "MCP_AUTH_TOKEN": "test-token", "MCP_HOST": "0.0.0.0", "MCP_PORT": "8765"}, clear=False):
            self.assertEqual(_transport_config(), ("streamable-http", "0.0.0.0", 8765))

    def test_transport_config_rejects_unknown_transport(self):
        with mock.patch.dict(os.environ, {"MCP_TRANSPORT": "nope"}, clear=False):
            with self.assertRaises(ValueError):
                _transport_config()

    def test_health_status_is_configuration_only(self):
        with mock.patch.dict(os.environ, {"MCP_TRANSPORT": "stdio", "MCP_HOST": "127.0.0.1", "MCP_PORT": "8000"}, clear=False):
            self.assertTrue(health_status()["ok"])
            self.assertEqual(health_status()["transport"], "stdio")

    def test_mcp_local_operations_use_synthetic_fixture(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            source = root / "records.jsonl"
            source.write_text(Path("examples/sample_records.jsonl").read_text(encoding="utf-8"), encoding="utf-8")
            with contextlib.ExitStack() as stack:
                stack.enter_context(mock.patch.dict(os.environ, {"ARCHIVE_EVIDENCE_ROOT": str(root)}))
                self.assertTrue(validate_local(str(source))["valid"])
                self.assertEqual(len(audit_local(str(source))), 1)
                self.assertEqual(len(review_local(str(source))), 1)
                output = root / "export.md"
                result = export_local(str(source), str(output))
                self.assertTrue(result["written"])
                self.assertTrue(output.exists())

    def test_demo_corpus_benchmark_properties(self):
        records = load_jsonl("examples/demo_corpus.jsonl")
        audits = audit_operations(records)
        self.assertEqual(len(records), 6)
        self.assertEqual(len(audits), 3)
        self.assertEqual(sum(bool(row["has_conflict"]) for row in audits), 1)
        self.assertEqual(len(review_queue(records)), 1)
        self.assertTrue(any(row["record_count"] == 3 for row in audits))

    def test_html_report_is_self_contained_and_auditable(self):
        records = load_jsonl("examples/demo_corpus.jsonl")
        with tempfile.TemporaryDirectory() as directory:
            target = Path(directory) / "report.html"
            write_html_report(records, target)
            text = target.read_text(encoding="utf-8")
            self.assertIn("Archive Evidence Audit", text)
            self.assertIn("DEMO-OP-002", text)
            self.assertIn("conflict", text)
            self.assertIn("demo-letter.pdf#page=4", text)

    def test_public_json_schema_covers_record_fields(self):
        schema = json.loads(Path("schema/evidence-record.schema.json").read_text(encoding="utf-8"))
        fields = set(schema["properties"])
        self.assertTrue({"source_id", "operation_id", "source_pdf", "uncertainty", "review_status"}.issubset(fields))

    def test_obsidian_starter_vault_is_synthetic_and_structured(self):
        root = Path("obsidian-vault")
        expected = [
            root / "README.md",
            root / "Scans/README.md",
            root / "Sources/SRC-DEMO-0001.md",
            root / "Evidence/Operations/OP-DEMO-1812-04-001.md",
            root / "Summaries/Years/YEAR-1812.md",
            root / "Reviews/REVIEW-DEMO-0001.md",
            root / "Templates/Source.md",
            root / "Templates/Operation.md",
            root / "Templates/Year Summary.md",
            root / "Dashboard/Research Dashboard.md",
        ]
        for path in expected:
            self.assertTrue(path.is_file(), path)
        text = "\n".join(path.read_text(encoding="utf-8") for path in expected)
        self.assertIn("source_id: SRC-DEMO-0001", text)
        self.assertIn("operation_id: OP-DEMO-1812-04-001", text)
        self.assertIn("#page=12", text)
        for forbidden in ("и-49", "i49", "private scan", "канамат"):
            self.assertNotIn(forbidden, text.lower())
        self.assertGreaterEqual(text.count("```dataview"), 3)

    def test_remote_deployment_kit_has_no_real_secret_or_scan(self):
        for path in (Path("Dockerfile"), Path("docker-compose.yml"), Path(".env.example"),
                     Path("deploy/nginx-mcp.conf.example"), Path("docs/remote-deployment.md")):
            self.assertTrue(path.is_file(), path)
        env = Path(".env.example").read_text(encoding="utf-8")
        self.assertIn("MCP_AUTH_TOKEN=replace-with-a-long-random-secret", env)
        self.assertNotIn("Bearer sk-", Path("deploy/nginx-mcp.conf.example").read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()

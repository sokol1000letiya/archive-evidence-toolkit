"""Optional MCP adapter for local Archive Evidence Toolkit projects.

This module is intentionally an extra dependency. The CLI remains the reference
workflow, so users who never need ChatGPT integration do not install MCP.
"""

from __future__ import annotations

import json
from pathlib import Path

from .io import audit_operations, load_jsonl, review_queue, validate, write_csv, write_docx, write_json, write_markdown, write_obsidian


def build_server():
    """Build a FastMCP server, importing the optional dependency lazily."""
    try:
        from mcp.server.fastmcp import FastMCP
    except ImportError as exc:  # pragma: no cover - depends on optional package
        raise RuntimeError("install the optional dependency with: pip install 'archive-evidence-toolkit[mcp]'") from exc

    server = FastMCP("archive-evidence-toolkit")

    @server.tool()
    def validate_records(records_path: str) -> str:
        """Validate a local JSONL evidence file without changing it."""
        records = load_jsonl(records_path)
        return json.dumps({"valid": not validate(records), "errors": validate(records), "records": len(records)}, ensure_ascii=False)

    @server.tool()
    def audit_records(records_path: str) -> str:
        """Build a non-destructive duplicate/conflict audit for a local JSONL file."""
        return json.dumps(audit_operations(load_jsonl(records_path)), ensure_ascii=False)

    @server.tool()
    def review_queue_records(records_path: str) -> str:
        """Return records requiring human review; never approves them automatically."""
        return json.dumps([record.to_dict() for record in review_queue(load_jsonl(records_path))], ensure_ascii=False)

    @server.tool()
    def export_records(records_path: str, output_path: str, format: str = "markdown") -> str:
        """Export validated records locally as csv, json, markdown, obsidian or docx."""
        records = load_jsonl(records_path)
        errors = validate(records)
        if errors:
            return json.dumps({"written": False, "errors": errors}, ensure_ascii=False)
        target = Path(output_path)
        writers = {"csv": write_csv, "json": write_json, "markdown": write_markdown,
                   "obsidian": write_obsidian, "docx": write_docx}
        if format not in writers:
            return json.dumps({"written": False, "error": "unsupported format"}, ensure_ascii=False)
        writers[format](records, target)
        return json.dumps({"written": True, "path": str(target), "records": len(records)}, ensure_ascii=False)

    return server


def main() -> None:  # pragma: no cover - transport is provided by optional MCP package
    build_server().run()


if __name__ == "__main__":
    main()

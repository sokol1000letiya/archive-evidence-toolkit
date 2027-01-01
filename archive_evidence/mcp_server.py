"""Optional MCP adapter for local Archive Evidence Toolkit projects.

This module is intentionally an extra dependency. The CLI remains the reference
workflow, so users who never need ChatGPT integration do not install MCP.
"""

from __future__ import annotations

import json
import os
from pathlib import Path

from .cli import initialize_project
from .io import audit_operations, load_jsonl, review_queue, validate, write_csv, write_docx, write_json, write_markdown, write_obsidian


def _safe_path(value: str, *, root: Path | None = None, must_exist: bool = False) -> Path:
    """Resolve a path under the configured local MCP root."""
    base = (root or Path(os.environ.get("ARCHIVE_EVIDENCE_ROOT", Path.cwd()))).resolve()
    raw = Path(value).expanduser()
    target = (base / raw).resolve() if not raw.is_absolute() else raw.resolve()
    if target != base and base not in target.parents:
        raise ValueError(f"path must stay inside ARCHIVE_EVIDENCE_ROOT ({base})")
    if must_exist and not target.is_file():
        raise FileNotFoundError(target)
    return target


def validate_local(records_path: str) -> dict[str, object]:
    records = load_jsonl(_safe_path(records_path, must_exist=True))
    errors = validate(records)
    return {"valid": not errors, "errors": errors, "records": len(records)}


def audit_local(records_path: str) -> list[dict[str, object]]:
    return audit_operations(load_jsonl(_safe_path(records_path, must_exist=True)))


def review_local(records_path: str) -> list[dict[str, str]]:
    return [record.to_dict() for record in review_queue(load_jsonl(_safe_path(records_path, must_exist=True)))]


def export_local(records_path: str, output_path: str, format: str = "markdown") -> dict[str, object]:
    records = load_jsonl(_safe_path(records_path, must_exist=True))
    errors = validate(records)
    if errors:
        return {"written": False, "errors": errors}
    target = _safe_path(output_path)
    writers = {"csv": write_csv, "json": write_json, "markdown": write_markdown,
               "obsidian": write_obsidian, "docx": write_docx}
    if format not in writers:
        return {"written": False, "error": "unsupported format"}
    writers[format](records, target)
    return {"written": True, "path": str(target), "records": len(records)}


def build_server():
    """Build a FastMCP server, importing the optional dependency lazily."""
    try:
        from mcp.server.fastmcp import FastMCP
    except ImportError as exc:  # pragma: no cover - depends on optional package
        raise RuntimeError("install the optional dependency with: pip install 'archive-evidence-toolkit[mcp]'") from exc

    server = FastMCP("archive-evidence-toolkit")

    @server.tool()
    def init_project(directory: str, name: str = "My Archive Project") -> str:
        """Create an empty local project scaffold without overwriting files."""
        target = _safe_path(directory)
        created, skipped = initialize_project(target, name)
        return json.dumps({"path": str(target), "created": created, "skipped": skipped}, ensure_ascii=False)

    @server.tool()
    def validate_records(records_path: str) -> str:
        """Validate a local JSONL evidence file without changing it."""
        return json.dumps(validate_local(records_path), ensure_ascii=False)

    @server.tool()
    def audit_records(records_path: str) -> str:
        """Build a non-destructive duplicate/conflict audit for a local JSONL file."""
        return json.dumps(audit_local(records_path), ensure_ascii=False)

    @server.tool()
    def review_queue_records(records_path: str) -> str:
        """Return records requiring human review; never approves them automatically."""
        return json.dumps(review_local(records_path), ensure_ascii=False)

    @server.tool()
    def export_records(records_path: str, output_path: str, format: str = "markdown") -> str:
        """Export validated records locally as csv, json, markdown, obsidian or docx."""
        return json.dumps(export_local(records_path, output_path, format), ensure_ascii=False)

    return server


def main() -> None:  # pragma: no cover - transport is provided by optional MCP package
    build_server().run()


if __name__ == "__main__":
    main()

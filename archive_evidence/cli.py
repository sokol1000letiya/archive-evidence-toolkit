from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from .io import (audit_operations, duplicates, load_csv, load_jsonl, load_obsidian, review_queue, validate, write_audit, write_csv, write_docx,
                 write_html_report, write_json, write_markdown, write_obsidian)


def initialize_project(directory: str | Path, name: str = "My Archive Project") -> tuple[int, int]:
    """Create a non-destructive local project scaffold."""
    root = Path(directory)
    files = {
        "README.md": f"# {name}\n\nCreated with Archive Evidence Toolkit. Put private scans outside version control.\n\n## Workflow\n\n1. Copy the prompts from the toolkit repository.\n2. Add one JSONL evidence record per observation.\n3. Run `archive-evidence validate data/records.jsonl`.\n4. Review the audit before calculating totals.\n",
        ".gitignore": "data/scans/\ndata/private/\n*.pdf\n*.png\n*.jpg\n.env\n",
        "data/records.jsonl": "# Add one JSON object per line. See schema/evidence-record.schema.json in the toolkit.\n",
        "data/.gitkeep": "",
        "notes/.gitkeep": "",
        "exports/.gitkeep": "",
    }
    created = 0
    skipped = 0
    for relative, content in files.items():
        target = root / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        if target.exists():
            skipped += 1
            continue
        target.write_text(content, encoding="utf-8")
        created += 1
    return created, skipped


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="archive-evidence")
    sub = parser.add_subparsers(dest="command", required=True)

    for name in ("validate", "deduplicate"):
        command = sub.add_parser(name)
        command.add_argument("input")

    init = sub.add_parser("init", help="create a safe, empty research project scaffold")
    init.add_argument("directory", help="directory to create")
    init.add_argument("--name", default="My Archive Project", help="project title")

    review = sub.add_parser("review")
    review.add_argument("input")

    audit = sub.add_parser("audit")
    audit.add_argument("input")
    audit.add_argument("--format", choices=("json", "csv"), default="json")
    audit.add_argument("--output")

    report = sub.add_parser("report")
    report.add_argument("input")
    report.add_argument("--output", required=True)

    import_command = sub.add_parser("import")
    import_command.add_argument("input")
    import_command.add_argument("--format", choices=("csv", "obsidian"), required=True)
    import_command.add_argument("--output", required=True)

    export = sub.add_parser("export")
    export.add_argument("input")
    export.add_argument("--format", choices=("csv", "markdown", "json", "obsidian", "docx"), required=True)
    export.add_argument("--output", required=True)

    args = parser.parse_args(argv)
    if args.command == "init":
        created, skipped = initialize_project(args.directory, args.name)
        print(f"initialized {args.directory} ({created} created, {skipped} existing)")
        return 0
    if args.command == "import":
        records = load_csv(args.input) if args.format == "csv" else load_obsidian(args.input)
        write_json(records, args.output)
        print(f"imported {len(records)} records to {args.output}")
        return 0

    records = load_jsonl(args.input)

    if args.command == "validate":
        errors = validate(records)
        if errors:
            for error in errors:
                print(error, file=sys.stderr)
            return 1
        print(f"valid: {len(records)} records")
        return 0

    if args.command == "deduplicate":
        print(json.dumps(duplicates(records), ensure_ascii=False, indent=2))
        return 0

    if args.command == "review":
        queue = review_queue(records)
        print(json.dumps([record.to_dict() for record in queue], ensure_ascii=False, indent=2))
        return 0

    if args.command == "audit":
        rows = audit_operations(records)
        if args.output:
            write_audit(records, args.output, args.format)
            print(f"wrote {len(rows)} operation audits to {args.output}")
        else:
            print(json.dumps(rows, ensure_ascii=False, indent=2))
        return 0

    if args.command == "report":
        errors = validate(records)
        if errors:
            for error in errors:
                print(error, file=sys.stderr)
            return 1
        write_html_report(records, args.output)
        print(f"wrote HTML report for {len(records)} records to {args.output}")
        return 0

    if args.format == "csv":
        write_csv(records, args.output)
    elif args.format == "markdown":
        write_markdown(records, args.output)
    elif args.format == "json":
        write_json(records, args.output)
    elif args.format == "obsidian":
        write_obsidian(records, args.output)
    else:
        write_docx(records, args.output)
    print(f"wrote {len(records)} records to {args.output}")
    return 0

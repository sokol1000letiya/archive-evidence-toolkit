from __future__ import annotations

import argparse
import json
import sys

from .io import (duplicates, load_jsonl, review_queue, validate, write_csv, write_docx,
                 write_json, write_markdown, write_obsidian)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="archive-evidence")
    sub = parser.add_subparsers(dest="command", required=True)

    for name in ("validate", "deduplicate"):
        command = sub.add_parser(name)
        command.add_argument("input")

    review = sub.add_parser("review")
    review.add_argument("input")

    export = sub.add_parser("export")
    export.add_argument("input")
    export.add_argument("--format", choices=("csv", "markdown", "json", "obsidian", "docx"), required=True)
    export.add_argument("--output", required=True)

    args = parser.parse_args(argv)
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

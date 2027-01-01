# Optional ChatGPT/MCP adapter

The toolkit is useful without a server. The local CLI is the reference
implementation and is the recommended path for unpublished scans. An MCP
adapter is an optional convenience layer: a ChatGPT-compatible client can call
the same deterministic functions without the user memorising shell commands.

## Implemented optional adapter

The repository now includes `archive_evidence.mcp_server`. Install the extra
only when this integration is wanted:

```bash
python -m pip install 'archive-evidence-toolkit[mcp]'
archive-evidence-mcp
```

Set `ARCHIVE_EVIDENCE_ROOT` to the local project directory before starting the
server. Relative paths are resolved under that directory and paths outside it
are rejected. The adapter exposes local-file tools for project initialization,
validation, duplicate-safe auditing, the human review queue and exports. It does
not expose a scan-upload tool and it does not auto-approve uncertain readings.

## Tool surface

| Tool | Purpose | Writes data? |
|---|---|---|
| `init_project` | Create an empty, safe folder scaffold | Yes, local only |
| `validate_records` | Check required fields and allowed states | No |
| `audit_operations` | Group repeated source copies and flag conflicts | No |
| `review_queue` | List records needing a human decision | No |
| `export_records` | Produce CSV, Markdown, Obsidian or DOCX | Yes, local only |

The server should call the same Python functions as the CLI; it must not invent
an independent data model. By default it should accept a local project path,
never upload scans, and require explicit confirmation before overwriting a file.

## Implementation stages

1. Ship the starter kit and prompt pack (this repository).
2. Add a small MCP package behind an optional dependency, with read-only tools
   first and clear input/output JSON schemas.
3. Test it against the synthetic fixtures only.
4. Document authentication, local deployment and data-retention limits before
   any hosted demo is considered.

The repository includes a manual release workflow for building and publishing
to PyPI. Creating a GitHub Release or enabling automatic tagged releases should
be done only after explicitly reviewing the required GitHub Actions permissions.

## Definition of done for a hosted ChatGPT app

The repository's local adapter is not yet a hosted official ChatGPT app. A
future hosted deployment is complete only when it has a public HTTPS endpoint,
authentication and least-privilege storage, a privacy notice, Apps SDK/MCP
validation in a test workspace, and a documented deletion/retention policy.
Until those conditions exist, use the local CLI or local MCP process.

MCP is therefore an adapter, not a requirement and not a substitute for source
criticism. Users can ignore it entirely and still obtain the full workflow.

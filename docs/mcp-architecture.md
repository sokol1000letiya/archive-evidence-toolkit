# Optional ChatGPT/MCP adapter

The toolkit is useful without a server. The local CLI is the reference
implementation and is the recommended path for unpublished scans. An MCP
adapter is an optional convenience layer: a ChatGPT-compatible client can call
the same deterministic functions without the user memorising shell commands.

## Implemented adapter

The repository now includes `archive_evidence.mcp_server`. Install the extra
only when this integration is wanted:

```bash
python -m pip install 'archive-evidence-toolkit[mcp]'
archive-evidence-mcp
```

Set `ARCHIVE_EVIDENCE_ROOT` to the project directory before starting the server.
Relative paths are resolved under that directory and paths outside it are
rejected. The adapter exposes project initialization, validation, duplicate-safe
auditing, the human review queue and exports. It does not expose a scan-upload
tool and it does not auto-approve uncertain readings.

The default is local stdio:

```bash
ARCHIVE_EVIDENCE_ROOT=/path/to/project archive-evidence-mcp
```

For a remote MCP endpoint, opt in explicitly and put the same token in the MCP
client or an authenticating reverse proxy:

```bash
ARCHIVE_EVIDENCE_ROOT=/path/to/project \
MCP_TRANSPORT=streamable-http MCP_ALLOW_REMOTE=1 \
MCP_AUTH_TOKEN='replace-with-a-long-random-secret' \
MCP_HOST=127.0.0.1 MCP_PORT=8000 archive-evidence-mcp
```

Expose it publicly only behind HTTPS and a proxy that validates
`MCP_AUTH_TOKEN` (for example, Caddy, nginx, or a managed MCP gateway). Never
put a real token in Git, a README, or a client-side bundle. `MCP_HOST=0.0.0.0`
is an explicit network exposure decision, not a default.

## Tool surface

| Tool | Purpose | Writes data? |
|---|---|---|
| `health` | Liveness/readiness check; does not read archive data | No |
| `init_project` | Create an empty, safe folder scaffold | Yes, local only |
| `validate_records` | Check required fields and allowed states | No |
| `audit_operations` | Group repeated source copies and flag conflicts | No |
| `review_queue` | List records needing a human decision | No |
| `export_records` | Produce CSV, Markdown, Obsidian or DOCX | Yes, local only |

The server should call the same Python functions as the CLI; it must not invent
an independent data model. By default it should accept a local project path,
never upload scans, and require explicit confirmation before overwriting a file.

## Implementation status

1. Starter kit, prompt pack and optional MCP package are shipped.
2. Local stdio and explicitly enabled streamable HTTP/SSE transports are
   supported.
3. Transport opt-in, token presence, port and host configuration are tested.
4. Public deployment still requires the operator's HTTPS, secret management,
   retention and client approval choices; the repository does not silently
   publish private archives.

The repository includes a manual release workflow for building and publishing
to PyPI. Creating a GitHub Release or enabling automatic tagged releases should
be done only after explicitly reviewing the required GitHub Actions permissions.

## Definition of done for a hosted ChatGPT app

The repository is not an official OpenAI-hosted app. A production hosted
deployment is complete only when the operator supplies a public HTTPS endpoint,
authentication and least-privilege storage, a privacy notice, Apps SDK/MCP
validation in a test workspace, and a documented deletion/retention policy.

The reproducible container and proxy checklist are in
[docs/remote-deployment.md](remote-deployment.md).

MCP is therefore an adapter, not a requirement and not a substitute for source
criticism. Users can ignore it entirely and still obtain the full workflow.

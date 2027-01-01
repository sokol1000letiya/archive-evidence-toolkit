# Remote MCP deployment

The repository includes a reproducible deployment kit. It does not publish
scans or create a public endpoint by itself: the operator chooses the host,
domain, secret and retention policy.

## Local container smoke test

```bash
cp .env.example .env
mkdir -p private-project
docker compose build
docker compose up -d
docker compose ps
docker compose logs --tail=50 archive-evidence-mcp
```

Compose binds port 8000 to localhost. The container healthcheck runs
`python -m archive_evidence.mcp_server --health` without reading the corpus.
`private-project/` is deliberately not copied into the image.

## Public endpoint checklist

1. Choose a VPS or managed container host and create a private project volume.
2. Set a long random `MCP_AUTH_TOKEN` in the host secret manager, never in Git.
3. Use a domain with HTTPS and a reverse proxy or managed MCP gateway that
   validates `Authorization: Bearer <token>` before forwarding to port 8000.
4. Keep the application port private; the included Compose file binds it to
   localhost only.
5. Test `health`, then `validate_records` against a synthetic JSONL fixture
   before adding real scans.
6. Document access, retention/deletion rules and backups.

`deploy/nginx-mcp.conf.example` is a reference, not a secret store. Use your
platform's secret mechanism or an identity-aware gateway. Do not remove
authentication merely to make a client connect.

## MCP clients

Use the HTTPS MCP URL and matching bearer token in the client's connector
settings. Local stdio remains preferred for unpublished scans; remote access
should use only a dedicated project directory, never a home directory or the
whole dissertation vault.

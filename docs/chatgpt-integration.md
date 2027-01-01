# Using the toolkit with ChatGPT or another AI assistant

## Ready today

The repository can be used with any assistant that can follow Markdown
instructions. Download or clone it, run `archive-evidence init`, keep scans in
the ignored local folder, and use the prompts in `prompts/`. The assistant may
propose readings and structured fields; the local CLI validates and audits the
result.

The MCP process exposes the same deterministic operations to a compatible
client. By default it uses local stdio. A remote streamable-HTTP/SSE endpoint
is available only after explicitly setting `MCP_ALLOW_REMOTE=1` and
`MCP_AUTH_TOKEN`; place it behind HTTPS and a token-validating proxy. Set
`ARCHIVE_EVIDENCE_ROOT` to a dedicated project folder and do not give the
process a directory containing unrelated private files.

## What is not included

This repository is not an official OpenAI plugin and does not claim to be a
hosted ChatGPT app. A hosted integration requires a public HTTPS MCP endpoint,
authentication, least-privilege storage, a privacy notice, deletion/retention
rules and client-side approval/testing. None of those should be improvised for
unpublished archival scans.

## Recommended user paths

| User | Recommended path |
|---|---|
| Individual researcher with private scans | Local CLI + prompt pack |
| Research group with a shared approved corpus | Local MCP on a controlled machine |
| Public demo or teaching workshop | Synthetic fixtures only |
| Hosted ChatGPT app | Separate HTTPS deployment after privacy review and client approval |

The source of truth remains the JSONL record model and its page-level locators;
the AI interface is replaceable.

FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1 PIP_NO_CACHE_DIR=1
WORKDIR /app
COPY pyproject.toml README.md ./
COPY archive_evidence ./archive_evidence
RUN python -m pip install --no-cache-dir '.[mcp]' \
    && addgroup --system app \
    && adduser --system --ingroup app app

USER app
ENV ARCHIVE_EVIDENCE_ROOT=/data/project MCP_TRANSPORT=streamable-http \
    MCP_ALLOW_REMOTE=1 MCP_HOST=0.0.0.0 MCP_PORT=8000
VOLUME ["/data/project"]
EXPOSE 8000
HEALTHCHECK --interval=30s --timeout=5s --start-period=20s --retries=3 \
  CMD python -m archive_evidence.mcp_server --health
ENTRYPOINT ["archive-evidence-mcp"]

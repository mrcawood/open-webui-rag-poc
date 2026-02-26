# Deployment Guide

## Prerequisites

- Docker 24.0+
- Minimum 4 GB RAM
- Ports **8080** and **11434** available

## Quick Deploy

```bash
docker compose up -d
```

The service will be available at `http://localhost:8080`.

## Environment Variables

| Variable | Default | Description |
|----------|---------|-------------|
| OLLAMA_BASE_URL | http://127.0.0.1:11434 | Ollama API endpoint |
| RAG_SYSTEM_CONTEXT | True | Inject RAG context in system message for faster responses |

## Health Check

```bash
curl http://localhost:8080/health
```

Expected: HTTP 200 with `{"status":"ok"}`.

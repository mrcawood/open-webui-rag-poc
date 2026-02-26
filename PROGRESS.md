# Project Summary

Open WebUI + RAG proof-of-concept on WSL2 + Ubuntu 24.04 + NVIDIA RTX 4080 (GPU). Stack: Ollama (model runtime), Open WebUI (web UI), Docker. Goals: conversation history, RAG (document retrieval), model switching. Reference: PLAN.md.

# Current State

**Working:**
- Ollama native in WSL2, GPU-accelerated. 8 models pulled (llama3.1, gemma2, qwen2.5, qwen2.5-coder, deepseek-coder-v2, org/qwen2.5-1m).
- Open WebUI in Docker (host network), connects to Ollama at 127.0.0.1:11434. Portal at http://localhost:8080.
- Chat, history persistence, model switching functional. start.sh idempotent (flock, no duplicate starts).
- README, MODELS.md, PROGRESS.md present.

**Phase 4 RAG (deliverables ready):**
- Embeddings model chosen: nomic-embed-text (MODELS.md).
- RAG_SETUP.md with Admin steps; 15 test docs in docs/; 10-question eval in eval/.
- User action: follow RAG_SETUP.md, ingest docs, run eval.

**Incomplete:**
- Phase 5 hardening: no auth/reverse proxy; observability not set up.
- Phase 6 optional: no model routing, no tool router/MCP.

# Key Decisions

- **Plan A chosen:** Ollama + Open WebUI (not LibreChat, not Plan B).
- **Ollama native, Open WebUI in Docker:** Ollama on host for GPU; Open WebUI uses `network_mode: host` to reach Ollama at 127.0.0.1.
- **Docker from official repo:** docker-ce + docker-compose-plugin (Option A in README). `docker.io` lacks compose plugin.
- **TTS:** Kokoro Web API requires separate Docker service; Kokoro.js in-browser overridden by Admin Settings. Use OpenAI engine + Kokoro Web API if TTS needed.
- **Port 8080:** Open WebUI listens on 8080 (host network; no port mapping).

# Active Tasks

- [x] Phase 4: Choose embeddings model (nomic-embed-text; see RAG_SETUP.md)
- [x] Phase 4: Create test documents (15 docs in docs/) and eval suite (eval/)
- [ ] Phase 4: Run setup: ingest docs, run 10-question eval (manual or script)
- [ ] Phase 4: Optionally configure rolling summarization / conversation memory
- [ ] Phase 5: Add auth (reverse proxy or local-only) for production use
- [ ] Phase 5: Document/verify volume persistence; add monitoring (GPU, tokens/sec, latency)
- [ ] Phase 6: Model routing (coder model when prompt has code fences)
- [ ] Phase 6: Optional tool router (MCP) default OFF with explicit confirmation

# Open Questions

- Whether to add Kokoro Web for TTS (requires Docker service + Admin Audio config).
- Whether to add Qdrant if Open WebUI built-in RAG is insufficient.
- Whether to add LiteLLM as local API gateway.

# Technical Context

**Repo:** `~/.launchpad/projects/open-webui-rag-poc/`

**Key files:**
- `start.sh` — starts Ollama + Open WebUI; flock at `/tmp/open-webui-rag-poc_start.lock`
- `docker-compose.yaml` — Open WebUI, network_mode: host, RAG_SYSTEM_CONTEXT=True
- `RAG_SETUP.md` — Phase 4 RAG setup steps
- `docs/` — 15 test documents for RAG ingestion
- `eval/` — 10-question eval suite (run_rag_eval.py, questions.yaml)
- `PLAN.md` — phased plan
- `MODELS.md` — model catalog + embedding model
- `README.md` — setup steps

**Commands:**
```bash
./start.sh                    # start stack
docker compose down           # stop Open WebUI
ollama list                   # list models
ollama pull <model>:<tag>      # add model
curl http://localhost:11434/api/tags   # Ollama health
```

**Configs:** docker-compose.yaml only. No .env. Ollama systemd service may auto-start on boot.

**Dependencies:** Ollama, Docker (docker-ce + compose), NVIDIA drivers in WSL2.

**Assumptions:** User in `docker` group; Ollama installed via install.sh; WSL2 with GPU passthrough.

# Constraints / Requirements

- Sudo required for initial install (Ollama, Docker). Scripts avoid sudo.
- Keep files <200 lines, functions <30 lines where practical.
- Prefer additive updates; minimal changes for stability.

# Recent Changes (Today)

- Phase 4 RAG deliverables: RAG_SETUP.md, docs/ (15 files), eval/ (10 questions + script).
- docker-compose: added RAG_SYSTEM_CONTEXT=True.
- MODELS.md: added nomic-embed-text embedding model.

# Next Steps

1. Follow `RAG_SETUP.md`: pull nomic-embed-text, configure Admin → Documents, ingest `docs/`.
2. Run eval: `python eval/run_rag_eval.py --manual` or use API with `--token` and `--collection-id`.
3. If exposing beyond localhost, add nginx/caddy reverse proxy + auth (Phase 5).

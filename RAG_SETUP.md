# Phase 4 RAG Setup Guide

Step-by-step instructions to enable and validate RAG (Retrieval Augmented Generation) in Open WebUI.

---

## Prerequisites

- Stack running: `./start.sh`
- Admin account in Open WebUI (http://localhost:8080)

---

## Step 1: Pull Embedding Model

```bash
ollama pull nomic-embed-text
```

---

## Step 2: Increase Ollama Context Length (RAG)

Ollama defaults to 2048 tokens, which limits RAG. Increase for your chat model:

1. Open **Admin Panel** → **Settings** → **Models**
2. Find your primary model (e.g. `llama3.1:8b`)
3. Expand **Advanced Params**
4. Set **num_ctx (Ollama)** to `8192` or higher (e.g. `16384` for longer documents)

---

## Step 3: Configure Embeddings in Open WebUI

1. **Admin Panel** → **Settings** → **Documents**
2. Under **RAG Embedding Support**, select embedding model:
   - Choose **Ollama** as provider
   - Model: `nomic-embed-text`
3. (Optional) Adjust chunking:
   - **Chunk Size**: 2000 (default)
   - **Chunk Overlap**: 200
   - **Chunk Min Size Target**: 1000 (merge tiny chunks)
4. Enable **Markdown Header Splitting** for structured docs
5. Save

---

## Step 4: Ingest Test Documents

### Option A: Programmatic (recommended)

```bash
# Get API token from Open WebUI → Settings → Account → API Key
python scripts/ingest_rag_docs.py --token YOUR_API_TOKEN
```

This creates the knowledge base, uploads all files from `docs/`, and adds them. No GUI.

If `create` fails (older Open WebUI), create an empty knowledge base in the UI first, then:

```bash
python scripts/ingest_rag_docs.py --token YOUR_TOKEN --knowledge-id EXISTING_KB_ID
```

### Option B: Manual (GUI)

1. Go to **Workspace** (left sidebar) → **Knowledge** tab
2. Click **Create a knowledge base**
3. Fill the form: Name `phase4-eval`, Description optional, Visibility Private
4. Click **Create Knowledge**
5. Open the new knowledge base, upload all `.md` files from `docs/`
6. Wait for processing (embeddings run in background)

---

## Step 5: Verify RAG in Chat

1. Start a new chat
2. Above the message box, click **#** to attach documents
3. Select the `phase4-eval` knowledge base (or a specific file)
4. Ask: *"What is the launch date of Project Phoenix?"*
5. Response should cite the document and mention **March 2024**

---

## Step 6: Run Evaluation Suite

See `eval/README.md` for the 10 fixed queries and how to run the eval script (hit rate, hallucination, latency).

---

## Troubleshooting

| Issue | Fix |
|-------|-----|
| "No embedding model" | Pull `nomic-embed-text`; refresh Admin → Documents |
| Empty or truncated responses | Increase context length (Step 2) |
| Slow follow-up questions | `RAG_SYSTEM_CONTEXT=True` in docker-compose (already set) |
| File processing fails | Check Admin → Documents for embedding model; ensure Ollama is running |

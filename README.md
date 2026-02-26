# Open WebUI + RAG PoC

Open WebUI with RAG (Retrieval Augmented Generation) proof-of-concept on **WSL2 + Ubuntu 24.04 + NVIDIA RTX 4080** (GPU-accelerated). Includes conversation history and document retrieval.

**Stack:** Ollama (model runtime) + Open WebUI (web UI) + Docker.

---

## Quick Start (after setup)

```bash
./start.sh
```

Then open **http://localhost:8080**

---

## Setup Steps

### Phase 0: Prerequisites

**Environment:** WSL2, Ubuntu 24.04, NVIDIA GPU with drivers.

1. **Verify GPU in WSL2:**
   ```bash
   nvidia-smi
   ```
   You should see your RTX 4080 and driver details.

---

### Phase 2: Install Ollama (requires sudo)

1. **Install:**
   ```bash
   curl -fsSL https://ollama.com/install.sh | sh
   ```

2. **Pull model:**
   ```bash
   ollama pull llama3.1:8b
   ```

3. **Validate:**
   ```bash
   ollama run llama3.1:8b "Write a 10-line bash script that prints GPU info."
   ```

---

### Phase 3: Install Docker (requires sudo)

**Option A — Docker official repo (recommended):**

```bash
sudo apt-get update
sudo apt-get install -y ca-certificates curl gnupg
sudo mkdir -p /etc/apt/keyrings
curl -fsSL https://download.docker.com/linux/ubuntu/gpg | sudo gpg --dearmor -o /etc/apt/keyrings/docker.gpg
echo "deb [arch=$(dpkg --print-architecture) signed-by=/etc/apt/keyrings/docker.gpg] https://download.docker.com/linux/ubuntu $(lsb_release -cs) stable" | sudo tee /etc/apt/sources.list.d/docker.list > /dev/null
sudo apt-get update
sudo apt-get install -y docker-ce docker-ce-cli containerd.io docker-compose-plugin
sudo usermod -aG docker $USER
```

**Option B — Ubuntu packages only:**

```bash
sudo apt-get install -y docker.io
sudo usermod -aG docker $USER
```

Then **log out and back into WSL2**, or run `newgrp docker`.

---

### Phase 3: Deploy Open WebUI

1. **From this project directory:**
   ```bash
   cd /path/to/open-webui-rag-poc
   docker compose up -d
   ```

2. **First run:** Open http://localhost:8080, create an admin account.

3. **Models:** `llama3.1:8b` should appear (Ollama runs on host, Open WebUI connects via `127.0.0.1:11434`).

---

## Architecture

| Component   | Runs on | Port |
|-------------|---------|------|
| Ollama      | WSL2 (native, GPU) | 11434 |
| Open WebUI  | Docker (host network) | 8080 |

Open WebUI uses `network_mode: host` and `OLLAMA_BASE_URL=http://127.0.0.1:11434` so the container reaches Ollama on localhost.

---

## Daily Use

**Start everything:**
```bash
./start.sh
```

**Stop Open WebUI:**
```bash
docker compose down
```

Ollama may run as a systemd service; if not, `ollama serve` starts it. The startup script handles both.

---

## Troubleshooting

| Issue | Fix |
|-------|-----|
| "No models available" | Ensure Ollama is running: `curl http://localhost:11434/api/tags` |
| Port 8080 in use | Change port in `docker-compose.yaml` or stop the conflicting service |
| Docker permission denied | Run `newgrp docker` or log out and back in |
| `docker-compose-plugin` not found | Use Docker official repo (see Phase 3 Option A) |

---

## Phase 4: RAG (Document Retrieval)

See **RAG_SETUP.md** for setup. For programmatic ingestion (no GUI):

```bash
ollama pull nomic-embed-text
# Configure embeddings in Admin → Settings → Documents
python scripts/ingest_rag_docs.py --token YOUR_API_TOKEN
```

Get API token from Open WebUI → Settings → Account.

---

## Files

| File | Purpose |
|------|---------|
| `start.sh` | Startup script — starts Ollama and Open WebUI |
| `docker-compose.yaml` | Open WebUI service definition |
| `RAG_SETUP.md` | Phase 4 RAG setup guide |
| `scripts/ingest_rag_docs.py` | Programmatic RAG document ingestion |
| `docs/` | Test documents for RAG ingestion |
| `eval/` | 10-question eval suite |
| `MODELS.md` | Model catalog + embedding model |
| `PLAN.md` | Full phased implementation plan |

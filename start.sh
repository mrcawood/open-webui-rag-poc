#!/usr/bin/env bash
# Start Ollama and Open WebUI for the Open WebUI + RAG PoC stack.
# Idempotent: safe to run multiple times; only starts what's not running.
# Run from project root: ./start.sh

set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$SCRIPT_DIR"

# Prevent concurrent runs (avoids race conditions on startup)
LOCK_FILE="/tmp/open-webui-rag-poc_start.lock"
exec 9>"$LOCK_FILE"
if ! flock -n 9; then
  echo "Startup already in progress. Exiting."
  exit 0
fi

echo "=== Open WebUI + RAG PoC Startup ==="

# 1. Start Ollama only if not running
ollama_up() { curl -s -f http://localhost:11434/api/tags > /dev/null 2>&1; }

if ollama_up; then
  echo "Ollama already running."
elif pgrep -f "ollama serve" > /dev/null 2>&1; then
  echo "Ollama starting (process exists), waiting..."
  for _ in 1 2 3 4 5; do
    sleep 2
    ollama_up && { echo "Ollama ready."; break; }
  done
  ollama_up || { echo "Ollama process exists but API not responding. Check /tmp/ollama.log"; exit 1; }
else
  echo "Starting Ollama..."
  nohup ollama serve > /tmp/ollama.log 2>&1 &
  sleep 3
  if ollama_up; then
    echo "Ollama started."
  else
    echo "Ollama failed to start. Check /tmp/ollama.log"
    exit 1
  fi
fi

# 2. Start Open WebUI only if not running
if docker ps --format '{{.Names}}' 2>/dev/null | grep -q '^open-webui$'; then
  echo "Open WebUI already running."
else
  echo "Starting Open WebUI..."
  if docker compose version > /dev/null 2>&1; then
    docker compose up -d
  elif command -v docker-compose > /dev/null 2>&1; then
    docker-compose up -d
  else
    echo "Error: docker compose or docker-compose required."
    exit 1
  fi
  sleep 3
fi

# 3. Confirm
echo ""
echo "Status:"
curl -s http://localhost:11434/api/tags | grep -o '"name":"[^"]*"' | head -3 || true
echo ""
echo "Portal: http://localhost:8080"

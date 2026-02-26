# Model Catalog

**Document created:** 2026-02-12  
**Models pulled:** 2026-02-12  
**Reference:** PLAN.md — Model recommendations for RTX 4080 (16GB VRAM)

---

## Overview

Models are pulled via Ollama from the [Ollama Library](https://ollama.com/library). Two profiles: **conversational** (general chat, empathetic) and **coding** (dev assistant, code generation).

**RTX 4080 guidance:** Keep one conversation + one code model loaded; swap between others as needed to avoid VRAM pressure.

---

## Conversational Models

### llama3.1:8b
| Field | Value |
|-------|-------|
| Size | 4.9 GB |
| Source | [ollama.com/library/llama3.1](https://ollama.com/library/llama3.1) |
| Origin | Meta Llama 3.1 8B Instruct |
| Purpose | Strong dialogue baseline, widely supported. Default general chat. |
| Pull | `ollama pull llama3.1:8b` |

---

### gemma2:9b
| Field | Value |
|-------|-------|
| Size | 5.4 GB |
| Source | [ollama.com/library/gemma2](https://ollama.com/library/gemma2) |
| Origin | Google Gemma 2 9B Instruct |
| Purpose | Efficient, good quality for size. General conversation. |
| Pull | `ollama pull gemma2:9b` |

---

### qwen2.5:14b
| Field | Value |
|-------|-------|
| Size | 9.0 GB |
| Source | [ollama.com/library/qwen2.5](https://ollama.com/library/qwen2.5) |
| Origin | Alibaba Qwen2.5 14B Instruct |
| Purpose | Strong general assistant; heavier but higher quality. |
| Pull | `ollama pull qwen2.5:14b` |

---

### org/qwen2.5-1m:7b
| Field | Value |
|-------|-------|
| Size | 4.7 GB |
| Source | [ollama.com/org/qwen2.5-1m](https://ollama.com/org/qwen2.5-1m) |
| Origin | Alibaba Qwen2.5-1M 7B (long-context variant) |
| Purpose | Very long context experiments (~1M tokens). KV cache heavy. |
| Pull | `ollama pull org/qwen2.5-1m:7b` |

---

## Coding Models

### qwen2.5-coder:14b
| Field | Value |
|-------|-------|
| Size | 9.0 GB |
| Source | [ollama.com/library/qwen2.5-coder](https://ollama.com/library/qwen2.5-coder) |
| Origin | Alibaba Qwen2.5-Coder 14B Instruct |
| Purpose | Strong coding model; best “local dev assistant” value. |
| Pull | `ollama pull qwen2.5-coder:14b` |

---

### qwen2.5-coder:7b
| Field | Value |
|-------|-------|
| Size | 4.7 GB |
| Source | [ollama.com/library/qwen2.5-coder](https://ollama.com/library/qwen2.5-coder) |
| Origin | Alibaba Qwen2.5-Coder 7B Instruct |
| Purpose | Lighter, faster coding model; “always-on autocomplete-style chat”. |
| Pull | `ollama pull qwen2.5-coder:7b` |

---

### deepseek-coder-v2:16b
| Field | Value |
|-------|-------|
| Size | 8.9 GB |
| Source | [ollama.com/library/deepseek-coder-v2](https://ollama.com/library/deepseek-coder-v2) |
| Origin | DeepSeek DeepSeek-Coder-V2 16B |
| Purpose | Code-focused; 160K context window. |
| Pull | `ollama pull deepseek-coder-v2:16b` |

---

### mannix/deepseek-coder-v2-lite-instruct
| Field | Value |
|-------|-------|
| Size | 8.9 GB |
| Source | [ollama.com/mannix/deepseek-coder-v2-lite-instruct](https://ollama.com/mannix/deepseek-coder-v2-lite-instruct) |
| Origin | DeepSeek DeepSeek-Coder-V2 Lite Instruct (community) |
| Purpose | Code-focused MoE; GPT4-Turbo–level on code tasks. |
| Pull | `ollama pull mannix/deepseek-coder-v2-lite-instruct` |

---

## Embedding Models (for RAG)

### nomic-embed-text
| Field | Value |
|-------|-------|
| Size | 274 MB |
| Source | [ollama.com/library/nomic-embed-text](https://ollama.com/library/nomic-embed-text) |
| Purpose | RAG embeddings; 8192 token context. Recommended for Open WebUI Documents. |
| Pull | `ollama pull nomic-embed-text` |

**Alternative (newer):** `embeddinggemma`, `qwen3-embedding` — see [Ollama embeddings](https://docs.ollama.com/capabilities/embeddings).

---

## Quick Reference

| Ollama Tag | Profile | Size |
|------------|---------|------|
| llama3.1:8b | Conversation | 4.9 GB |
| gemma2:9b | Conversation | 5.4 GB |
| qwen2.5:14b | Conversation | 9.0 GB |
| org/qwen2.5-1m:7b | Long context | 4.7 GB |
| qwen2.5-coder:14b | Coding | 9.0 GB |
| qwen2.5-coder:7b | Coding | 4.7 GB |
| deepseek-coder-v2:16b | Coding | 8.9 GB |
| mannix/deepseek-coder-v2-lite-instruct | Coding | 8.9 GB |

**Total catalog:** ~56 GB

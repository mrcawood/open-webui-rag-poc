# Phase 4 RAG Evaluation Suite

Measures retrieval hit rate, latency, and supports hallucination review for the Phase 4 RAG setup.

---

## Prerequisites

- Stack running (`./start.sh`)
- Documents ingested into a knowledge collection (see `RAG_SETUP.md`)
- API token from Open WebUI: **Settings → Account → API Key**

---

## Running the Eval

### Option A: Automated (API)

1. Get your collection ID:
   - Create collection `phase4-eval` in Workspace → Documents
   - Upload docs from `docs/`
   - Open browser DevTools → Network; refresh Documents page
   - Inspect API responses for `knowledge` or `workspace` calls to find the collection ID

2. Run the script:

```bash
pip install requests pyyaml   # if not installed
python eval/run_rag_eval.py --token YOUR_API_KEY --collection-id YOUR_COLLECTION_ID
```

3. Review output: hit rate, latency, and per-question HIT/MISS.

### Option B: Manual

1. Print the questions:

```bash
python eval/run_rag_eval.py --manual
```

2. In Open WebUI, attach the `phase4-eval` collection to a chat (#)
3. For each question, paste it, record hit/miss and latency
4. Note any hallucinations (answers that invent facts not in the docs)

---

## Eval Questions Summary

| # | Question | Expected Fact |
|---|----------|---------------|
| 1 | Launch date of Project Phoenix? | March 2024 |
| 2 | CEO of Acme Corp? | Marcus Webb |
| 3 | Local API port? | 3000 |
| 4 | Professional tier price? | $99/month |
| 5 | Password reset link validity? | 24 hours |
| 6 | Encryption key rotation? | 90 days |
| 7 | Austin office open date? | September 2022 |
| 8 | Paid holidays per year? | 15 |
| 9 | Enterprise SLA uptime? | 99.9% |
| 10 | Max file size? | 50 MB |

---

## Success Criteria

- **Hit rate**: ≥ 80% (8/10 questions retrieve correct facts)
- **Hallucination**: Manual review; target 0 fabrications
- **Latency**: Baseline varies by model; record for comparison over time

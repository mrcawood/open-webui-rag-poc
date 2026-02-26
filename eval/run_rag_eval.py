#!/usr/bin/env python3
"""
Phase 4 RAG evaluation script.

Runs 10 fixed queries against an Open WebUI knowledge collection,
measures latency, and checks retrieval hit rate.

Usage:
  # Automated (requires API token and collection ID from Open WebUI):
  python eval/run_rag_eval.py --token YOUR_TOKEN --collection-id COLLECTION_ID

  # Manual mode: print questions for running in the UI:
  python eval/run_rag_eval.py --manual

Collection ID: Create a collection in Workspace → Documents, then find its ID
in the browser's network tab when loading the Documents page.
"""

import argparse
import json
import sys
import time
from pathlib import Path

try:
    import requests
except ImportError:
    print("Error: requests required. Run: pip install requests")
    sys.exit(1)

# Defaults
DEFAULT_BASE_URL = "http://localhost:8080"
DEFAULT_MODEL = "llama3.1:8b"
QUESTIONS_PATH = Path(__file__).parent / "questions.yaml"


def load_questions():
    """Load questions from YAML. Fallback to inline if PyYAML missing."""
    try:
        import yaml
        with open(QUESTIONS_PATH) as f:
            return yaml.safe_load(f)["questions"]
    except Exception:
        # Minimal fallback
        return [
            {"id": 1, "query": "What is the launch date of Project Phoenix?",
             "expected": ["March 2024"], "source": "project-phoenix-overview.md"},
            {"id": 2, "query": "Who is the CEO of Acme Corp?",
             "expected": ["Marcus Webb"], "source": "acme-corp-profile.md"},
            {"id": 3, "query": "What port does the local development API run on?",
             "expected": ["3000", "port 3000"], "source": "api-reference.md"},
            {"id": 4, "query": "What is the monthly price of the Professional tier?",
             "expected": ["$99", "99"], "source": "product-catalog.md"},
            {"id": 5, "query": "How long is the password reset link valid?",
             "expected": ["24 hours", "24 hour"], "source": "faq.md"},
            {"id": 6, "query": "How often are encryption keys rotated?",
             "expected": ["90 days", "every 90"], "source": "security-policy.md"},
            {"id": 7, "query": "When did the Austin office open?",
             "expected": ["September 2022", "Sept 2022"], "source": "office-locations.md"},
            {"id": 8, "query": "How many paid holidays does the company observe per year?",
             "expected": ["15", "fifteen"], "source": "employee-handbook.md"},
            {"id": 9, "query": "What is the Enterprise tier SLA uptime percentage?",
             "expected": ["99.9", "99.9%"], "source": "sla.md"},
            {"id": 10, "query": "What is the maximum file size for document upload?",
             "expected": ["50 MB", "50MB"], "source": "technical-specs.md"},
        ]


def run_query(base_url, token, model, query, collection_id):
    """Send RAG query to Open WebUI chat completions API."""
    url = f"{base_url.rstrip('/')}/api/chat/completions"
    headers = {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json",
    }
    payload = {
        "model": model,
        "messages": [{"role": "user", "content": query}],
        "files": [{"type": "collection", "id": collection_id}],
        "stream": False,
    }
    return requests.post(url, headers=headers, json=payload)


def check_hit(response_text, expected):
    """True if any expected substring (case-insensitive) appears."""
    lower = response_text.lower()
    for exp in expected:
        if exp.lower() in lower:
            return True
    return False


def run_automated(base_url, token, model, collection_id):
    """Run all questions and report metrics."""
    questions = load_questions()
    results = []
    latencies = []

    print("Running RAG eval...")
    for q in questions:
        start = time.perf_counter()
        r = run_query(base_url, token, model, q["query"], collection_id)
        elapsed = time.perf_counter() - start
        latencies.append(elapsed)

        if r.status_code != 200:
            results.append({
                "id": q["id"], "hit": False, "latency_s": elapsed,
                "error": r.status_code, "response": r.text[:200] if r.text else "",
            })
            print(f"  Q{q['id']}: HTTP {r.status_code} ({elapsed:.1f}s)")
            continue

        try:
            data = r.json()
            content = data.get("choices", [{}])[0].get("message", {}).get("content", "")
        except Exception:
            content = ""

        hit = check_hit(content, q["expected"])
        results.append({
            "id": q["id"], "hit": hit, "latency_s": elapsed,
            "response_preview": content[:150].replace("\n", " "),
        })
        status = "HIT" if hit else "MISS"
        print(f"  Q{q['id']}: {status} ({elapsed:.1f}s)")

    hits = sum(1 for x in results if x.get("hit"))
    hit_rate = hits / len(questions) * 100 if questions else 0
    avg_latency = sum(latencies) / len(latencies) if latencies else 0

    print("\n--- Summary ---")
    print(f"Retrieval hit rate: {hits}/{len(questions)} ({hit_rate:.0f}%)")
    print(f"Avg latency: {avg_latency:.2f}s")
    print(f"Total time: {sum(latencies):.1f}s")
    return {"hit_rate": hit_rate, "hits": hits, "total": len(questions), "avg_latency_s": avg_latency}


def run_manual():
    """Print questions for manual evaluation in the UI."""
    questions = load_questions()
    print("=" * 60)
    print("Phase 4 RAG Eval — Manual Mode")
    print("=" * 60)
    print("\n1. In Open WebUI, create a chat and attach the phase4-eval collection (#)")
    print("2. For each question below, paste the query and record:\n   - Hit (Y/N): did the answer contain the expected fact?\n   - Latency: time to first token (approx)\n   - Hallucination (Y/N): did the model invent facts not in the docs?\n")
    print("-" * 60)
    for q in questions:
        print(f"\nQ{q['id']}: {q['query']}")
        print(f"   Expected (any of): {q['expected']}")
        print(f"   Source: {q['source']}")
    print("\n" + "=" * 60)


def main():
    p = argparse.ArgumentParser(description="Phase 4 RAG eval")
    p.add_argument("--token", help="Open WebUI API token (Settings → Account)")
    p.add_argument("--collection-id", help="Knowledge collection ID")
    p.add_argument("--base-url", default=DEFAULT_BASE_URL)
    p.add_argument("--model", default=DEFAULT_MODEL)
    p.add_argument("--manual", action="store_true", help="Print questions for manual eval")
    args = p.parse_args()

    if args.manual:
        run_manual()
        return

    if not args.token or not args.collection_id:
        print("Error: --token and --collection-id required (or use --manual)")
        p.print_help()
        sys.exit(1)

    run_automated(args.base_url, args.token, args.model, args.collection_id)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""
Programmatically create a knowledge base and ingest Phase 4 test documents.

Uses Open WebUI API: create knowledge base, upload files, add to knowledge.
No GUI required.

Usage:
  python scripts/ingest_rag_docs.py --token YOUR_API_TOKEN

  # If create fails (older Open WebUI), create KB in UI first, then:
  python scripts/ingest_rag_docs.py --token YOUR_TOKEN --knowledge-id EXISTING_ID

  # Optional:
  python scripts/ingest_rag_docs.py --token YOUR_TOKEN --name my-kb --docs-dir ./docs

Get API token: Open WebUI → Settings → Account → API Key
"""

import argparse
import sys
import time
from pathlib import Path
from typing import Optional

try:
    import requests
except ImportError:
    print("Error: requests required. Run: pip install requests")
    sys.exit(1)

# Paths
PROJECT_ROOT = Path(__file__).resolve().parent.parent
DOCS_DIR = PROJECT_ROOT / "docs"
DEFAULT_BASE_URL = "http://localhost:8080"


def create_knowledge(base_url: str, token: str, name: str, description: str) -> str:
    """Create knowledge base. Returns knowledge ID."""
    # Try /api/v1/knowledge/create (per API reference)
    url = f"{base_url.rstrip('/')}/api/v1/knowledge/create"
    headers = {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json",
    }
    payload = {"name": name, "description": description or ""}

    r = requests.post(url, headers=headers, json=payload)
    if r.status_code == 404:
        # Fallback: POST /api/v1/knowledge
        url = f"{base_url.rstrip('/')}/api/v1/knowledge"
        r = requests.post(url, headers=headers, json=payload)

    if r.status_code not in (200, 201):
        raise RuntimeError(f"Create knowledge failed: HTTP {r.status_code} - {r.text[:300]}")

    data = r.json()
    kid = data.get("id") or data.get("knowledge_id") or data.get("data", {}).get("id")
    if not kid:
        raise RuntimeError(f"Create knowledge: no id in response: {data}")
    return kid


def upload_file(base_url: str, token: str, path: Path) -> str:
    """Upload file. Returns file ID."""
    url = f"{base_url.rstrip('/')}/api/v1/files/"
    headers = {"Authorization": f"Bearer {token}"}

    with open(path, "rb") as f:
        r = requests.post(url, headers=headers, files={"file": (path.name, f)})

    if r.status_code not in (200, 201):
        raise RuntimeError(f"Upload {path.name} failed: HTTP {r.status_code} - {r.text[:300]}")

    data = r.json()
    fid = data.get("id") or data.get("file_id")
    if not fid:
        raise RuntimeError(f"Upload: no id in response: {data}")
    return fid


def wait_for_processing(base_url: str, token: str, file_id: str, timeout: int = 120) -> None:
    """Poll until file processing completes."""
    url = f"{base_url.rstrip('/')}/api/v1/files/{file_id}/process/status"
    headers = {"Authorization": f"Bearer {token}"}
    start = time.time()

    while time.time() - start < timeout:
        r = requests.get(url, headers=headers)
        if r.status_code != 200:
            raise RuntimeError(f"Status check failed: HTTP {r.status_code}")
        data = r.json()
        status = data.get("status", "").lower()
        if status == "completed":
            return
        if status == "failed":
            raise RuntimeError(f"File processing failed: {data.get('error', data)}")
        time.sleep(2)

    raise TimeoutError(f"File processing did not complete within {timeout}s")


def add_to_knowledge(base_url: str, token: str, knowledge_id: str, file_id: str) -> None:
    """Add processed file to knowledge base."""
    url = f"{base_url.rstrip('/')}/api/v1/knowledge/{knowledge_id}/file/add"
    headers = {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json",
    }
    r = requests.post(url, headers=headers, json={"file_id": file_id})

    if r.status_code not in (200, 201, 204):
        raise RuntimeError(f"Add to knowledge failed: HTTP {r.status_code} - {r.text[:300]}")


def run(
    token: str,
    base_url: str,
    name: str,
    docs_dir: Path,
    existing_knowledge_id: Optional[str] = None,
) -> str:
    """Create KB (or use existing), ingest all docs, return knowledge ID."""
    base_url = base_url.rstrip("/")

    if existing_knowledge_id:
        kid = existing_knowledge_id
        print(f"Using existing knowledge base: {kid}")
    else:
        # 1. Create knowledge base
        print("Creating knowledge base...")
        try:
            kid = create_knowledge(base_url, token, name, "Phase 4 RAG eval test documents")
            print(f"  Created: {kid}")
        except RuntimeError as e:
            print(
                f"  Create failed (API may not support it): {e}\n"
                "  Create a knowledge base in the UI, then run with --knowledge-id <id>"
            )
            raise

    # 2. Find doc files
    extensions = {".md", ".txt", ".pdf", ".docx"}
    files = [f for f in docs_dir.iterdir() if f.is_file() and f.suffix.lower() in extensions]
    if not files:
        raise RuntimeError(f"No documents in {docs_dir}")

    # 3. Upload and add each file
    for i, path in enumerate(sorted(files), 1):
        print(f"  [{i}/{len(files)}] Uploading {path.name}...")
        fid = upload_file(base_url, token, path)
        print(f"         Waiting for processing...")
        wait_for_processing(base_url, token, fid)
        add_to_knowledge(base_url, token, kid, fid)
        print(f"         Added to knowledge base.")

    print(f"\nDone. Ingested {len(files)} files into '{name}' (id: {kid})")
    return kid


def main():
    p = argparse.ArgumentParser(description="Programmatic RAG document ingestion")
    p.add_argument("--token", required=True, help="Open WebUI API token")
    p.add_argument("--base-url", default=DEFAULT_BASE_URL)
    p.add_argument("--name", default="phase4-eval")
    p.add_argument("--docs-dir", type=Path, default=DOCS_DIR)
    p.add_argument(
        "--knowledge-id",
        help="Use existing KB instead of creating (if create API unavailable)",
    )
    args = p.parse_args()

    if not args.docs_dir.is_dir():
        print(f"Error: docs dir not found: {args.docs_dir}")
        sys.exit(1)

    try:
        kid = run(
            args.token,
            args.base_url,
            args.name,
            args.docs_dir,
            existing_knowledge_id=args.knowledge_id,
        )
        print(f"\nRun eval with: python eval/run_rag_eval.py --token <token> --collection-id {kid}")
    except Exception as e:
        print(f"Error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()

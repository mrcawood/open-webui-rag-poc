# Pre-Commit Checklist

Use this before your first commit of the Open WebUI + RAG PoC.

---

## 1. Rename the Repo Directory

The project has been updated to use the name `open-webui-rag-poc`. Rename the directory:

```bash
# From parent of repo (e.g. ~/.launchpad/projects/)
mv chatgpt_clone open-webui-rag-poc
cd open-webui-rag-poc
```

**If you use a remote (GitHub/GitLab):** Rename the repository on the remote to match, then update:

```bash
git remote set-url origin <new-repo-url>
```

---

## 2. Verify What Will Be Committed

```bash
git status
git add -n .   # Dry run: see what would be staged
```

**Excluded by .gitignore:**
- `data/raw/*.tar`, `*.tar.gz`, etc. (raw exports)
- `data/raw/**/*.mbox` (mail exports with PII)

**Double-check:** No sensitive data (API keys, passwords, PII) in tracked files.

---

## 3. Suggested First Commit

```bash
git add README.md PLAN.md PROGRESS.md RAG_SETUP.md MODELS.md COMMIT_CHECKLIST.md
git add start.sh docker-compose.yaml .gitignore .gitattributes
git add docs/ scripts/ eval/
git add logs/   # phase0-report.md and similar

# Only add data/ if you want the structure (README) without raw exports
git add data/raw/README.md data/raw/google/README.md   # if desired

git status   # Review
git commit -m "Initial commit: Open WebUI + RAG PoC (NVIDIA GPU)"
```

---

## 4. Optional: Remove This File After Commit

Once committed, you can delete `COMMIT_CHECKLIST.md` or keep it for future reference.

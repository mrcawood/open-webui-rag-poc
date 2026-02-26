# Phase 0 — Baseline Sanity Report

**Date:** 2026-02-11  
**Environment:** WSL2 + Ubuntu 24.04 + RTX 4080

---

## 1. WSL2 GPU check ✅

```
nvidia-smi
```

**Result:** PASS

| Metric | Value |
|--------|-------|
| GPU | NVIDIA GeForce RTX 4080 |
| Driver | 591.74 |
| CUDA | 13.1 |
| VRAM | 16376 MiB (16 GB) |
| Usage | 2559 MiB / 16376 MiB |
| Temp | 41°C |

GPU is visible and accessible inside WSL2.

---

## 2. CUDA sample check (optional)

```bash
nvcc --version
```

**Result:** Not installed. Optional; can add later if needed:
```bash
sudo apt-get update
sudo apt-get install -y nvidia-cuda-toolkit
```

---

## 3. Container strategy

**Docker status:** Not installed in WSL2.

**Recommendation (from plan):** Docker Desktop (WSL2 backend) + NVIDIA Container Toolkit.

### Options

1. **Docker Desktop on Windows** (recommended)
   - Install Docker Desktop, enable WSL2 integration
   - Add [NVIDIA Container Toolkit](https://docs.nvidia.com/datacenter/cloud-native/container-toolkit/install-guide.html) inside Ubuntu WSL2
   - Phase 2 will validate GPU access from containers

2. **Native Docker in WSL2**
   - `sudo apt install docker.io`
   - Add your user to `docker` group
   - Install NVIDIA Container Toolkit for GPU passthrough

---

## Validation gate

| Check | Status |
|-------|--------|
| `nvidia-smi` works in WSL2 | ✅ |
| Docker can access GPU | ⏳ Phase 2 |

---

## Next step

Proceed to **Phase 1** (choose Plan A or Plan B) and **Phase 2** (install Ollama, validate inference). Install Docker before Phase 3 (web UI).

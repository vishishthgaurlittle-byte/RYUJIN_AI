# Stage 01 — Hardware Resource Budget

**Project:** RYUJIN  
**Stage:** Stage 1  
**Date:** 2026-12-06

---

## 1. Empirically Observed Host Baseline (`task-466`)

- **OS:** Microsoft Windows 10 Home Build 19045
- **CPU:** Intel Core i3-6100T @ 3.20 GHz (2 cores / 4 threads)
- **GPU:** Intel HD Graphics 530 (0 GB dedicated VRAM)
- **Total RAM:** `16,260 MB` (~15.88 GiB)
- **Observed Free RAM at Idle:** `8,674 MB` (~8.47 GiB) — Windows + active apps consume ~7.41 GiB.

---

## 2. Estimated Memory Budgets by Research Workload *(Estimates — Not Yet Benchmarked)*

| Workload | Estimated RAM | Concurrent Safe? | Policy on 16 GB Host |
|---|---|---|---|
| **Static Model Header Inspection (`gguf`, `safetensors`)** | `<100 MB` *(est.)* | Yes | Safe on host at any time |
| **Static Binary Triage (`triage.py`, `pefile`, `DIE`, `PE-bear`)** | `50–250 MB` *(est.)* | Yes | Safe on host |
| **REA MCP Server (`rea-agents@6.7.0`)** | `150–400 MB` *(est.)* | Yes | Keep idle when not inspecting |
| **Ghidra (JVM + GUI)** | `4,000+ MB` *(est.)* | **No** | On-demand only; close browser/heavy apps first |
| **Small Quantized LLM Inference (`0.6B–1.7B Q4`)** | `1,000–2,200 MB` *(est.)* | **Sequential only** | One model loaded at a time |
| **Medium Quantized LLM Inference (`3B–4B Q4/Q5`)** | `3,000–5,000 MB` *(est.)* | **Sequential only** | Close heavy apps; reserve >=2 GB OS headroom |
| **FLUX.2 Klein 4B (`Q4_0` / `Q8_0`)** | `4,000–7,000+ MB` *(est.)* | **High OOM risk** | Evaluate feasibility carefully in Stage 2/3 |

---

## 3. Resource Discipline Rules

1. **Sequential Execution:** Never load multiple models or run Ghidra + LLM inference simultaneously.
2. **2.0 GB OS Safety Floor:** Always maintain at least `~2 GB` free RAM headroom to avoid Windows pagefile thrashing.
3. **Minimal Background Services:** Do not install always-on Docker daemons, databases, or background indexers on the host during research stages.

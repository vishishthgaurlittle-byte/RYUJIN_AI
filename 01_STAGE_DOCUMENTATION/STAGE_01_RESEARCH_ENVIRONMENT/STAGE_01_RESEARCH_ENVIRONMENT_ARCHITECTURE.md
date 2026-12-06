# Stage 01 — Research Environment Architecture

**Project:** RYUJIN  
**Stage:** Stage 1  
**Date:** 2026-12-06  
**Status:** `PROPOSED`

---

## 1. Design Goals & Hardware Reality

Observed host baseline (`task-466`, 2026-12-06):
- **OS:** Microsoft Windows 10 Home Build 19045 (x64)
- **CPU:** Intel Core i3-6100T @ 3.20 GHz (2 cores / 4 threads)
- **RAM:** `16,260 MB` total (`8,674 MB` free at idle observation — OS + background apps use ~7.4 GiB)
- **GPU:** Intel HD Graphics 530 (0 GB dedicated VRAM)

Because free RAM at idle is ~8.47 GiB, the Research HQ architecture **must**:
1. Avoid heavy always-on background services, databases, or multi-GB IDEs during routine inspection.
2. Separate **metadata/header inspection** (zero-copy `mmap` / `<100 MB` RAM) from **inference/decompilation** (heavyweight, sequential only).
3. Keep Antigravity's development tooling strictly separated from RYUJIN's eventual independent runtime.

---

## 2. Five-Component Modular Workbench

### A. Research Control Center (`A:\MASTER AI\RYUJIN_AI\`)
- **Purpose:** Single source of truth for governance, research tasks, notes, evidence logs, tool inventory, version tracking, unresolved questions, and Stage reports.
- **Structure:** `00_PROJECT_GOVERNANCE\`, `01_STAGE_DOCUMENTATION\STAGE_XX_*\`, `02_RESEARCH_AND_REFERENCES\STAGE_XX_REFERENCES\`.

### B. Reverse-Engineering Workbench (`A:\MASTER AI\RE_Engineering_HQ\`)
- **Static Analysis Layer:** REA (`rea-agents@6.7.0` MCP + CLI), `reverse-engineering` skill (`triage.py`, pure stdlib Python), `pefile`/`pyelftools`/`capstone` (future isolated `.venv`), LLVM/Binutils/PE-bear/DIE (on-demand portable only).
- **Deep Decompilation Layer (Deferred/Optional):** Ghidra (requires JDK 21/25 installation) or headless/VM-isolated analysis; IDA Free excluded for commercial/privacy reasons (cloud decompiler).
- **Dynamic Analysis Layer:** Strictly isolated disposable Windows/Linux VM with clean snapshot and fake-net/disabled networking (`RYJ-SEC-002` / `triage.py` execution gate). Never run unknown binaries on host.

### C. AI Model Research Workbench
- **Zero-Load Inspection (Host-Safe):** `gguf` Python library (`GGUFReader` via `mmap`), `safetensors` header reader, `tokenizers` / `transformers` config-only JSON inspection. Inspects architecture, tensor shapes, quantization types, RoPE/attention heads, and vocabularies in milliseconds using `<100 MB` RAM.
- **Runtime / Inference Benchmarking (Stage 3, Sequential Only):** `llama.cpp` CLI (`llama-cli` / `llama-bench`), loading **one** quantized model at a time within the ~8.4 GiB free RAM budget.

### D. Development & Scripting Workbench
- **Verified Present on Host:** `Python 3.14.7`, `Node.js v26.7.0`, `Git 2.53.0.windows.4`, `rustc 1.100.0` / `cargo`, Windows PowerShell 5.1.
- **Isolation Rule:** All future Python research packages (`gguf`, `safetensors`, `pefile`, `capstone`) must be installed in a project-local `.venv`—never globally.

### E. Documentation & Evidence System
Every technical claim or research finding must record:
- Tool name & version
- Official source URL / path
- Research date
- Exact procedure / command
- Observed output / evidence
- Limitations & verification status (`PROPOSED`, `RESEARCHED`, `VERIFIED`, `UNRESOLVED`)

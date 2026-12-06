# Stage 01 — Decision Proposals

**Project:** RYUJIN  
**Stage:** Stage 1  
**Date:** 2026-12-06  
**Rule:** All proposals below are `PROPOSED` only and require explicit User approval.

| Proposal ID | Topic | Proposed Choice | Alternatives | Hardware / Security Rationale | Status |
|---|---|---|---|---|---|
| `PROP-S1-001` | **Primary Model Inspection Stack (Stage 2)** | Isolated Python `.venv` with `gguf`, `safetensors`, `tokenizers` + REA static inspection | `llama.cpp` full load only; custom parser from scratch | Zero-load `mmap` metadata inspection uses `<100 MB` RAM and avoids pickle RCE | `PROPOSED` |
| `PROP-S1-002` | **Primary Local Inference Benchmark Engine (Stage 3)** | Portable Windows x64 `llama.cpp` (`llama-cli` / `llama-bench`) | Ollama; LM Studio; PyTorch CPU | Minimal overhead, no background daemon, exact control over threads & sequential load/unload | `PROPOSED` |
| `PROP-S1-003` | **Primary Static Binary Analysis Stack** | `RE_Engineering_HQ` (`rea-agents@6.7.0` + `triage.py`) + `.venv` (`pefile`, `pyelftools`, `capstone`) + portable `DIE` & `PE-bear` | Ghidra always-on; IDA Free | `<250 MB` RAM vs. Ghidra's 4 GB+ JVM; avoids IDA Free's cloud decompiler & non-commercial EULA | `PROPOSED` |
| `PROP-S1-004` | **Deep Decompilation Policy** | Defer Ghidra + JDK 21/25 installation until a future stage explicitly requires native decompilation | Install JDK + Ghidra now | Avoids ~1.5 GB disk & 4 GB+ RAM commitment in Stage 1 | `PROPOSED` |
| `PROP-S1-005` | **Private GitHub Repository for RYUJIN** | Create/authorize a dedicated private repo (e.g. `RYUJIN_AI`) for stage-by-stage documentation & review | Manual zip sharing; installing `gh` CLI | Currently **blocked**: no `gh` CLI installed and no remote configured in `A:\MASTER AI\RYUJIN_AI\` | `PROPOSED` |

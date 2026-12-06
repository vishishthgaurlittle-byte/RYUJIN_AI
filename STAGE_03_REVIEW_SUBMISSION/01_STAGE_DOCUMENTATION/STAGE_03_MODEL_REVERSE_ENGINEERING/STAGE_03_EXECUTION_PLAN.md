# Stage 03 — Execution Plan

**Project:** RYUJIN | **Stage:** 3 — Model Reverse Engineering & Benchmarking | **Date:** 2026-12-06  
**Baseline:** Stages 0–2 accepted; `A:\MASTER AI\Models\` (`19` `.gguf` files) untouched.

## Execution Steps
1. Create `01_STAGE_DOCUMENTATION\STAGE_03_MODEL_REVERSE_ENGINEERING\` and `02_RESEARCH_AND_REFERENCES\STAGE_03_REFERENCES\`.
2. Check host for any pre-existing GGUF inference runtimes (`llama-cli`, `llama-bench`, `llama-server`, `ollama`, `lms`, `llama_cpp`) without installing anything.
3. Extract exact GGUF architecture, head dimension, KV-cache, RoPE, RMSNorm, and chat-template flags into `02_RESEARCH_AND_REFERENCES\STAGE_03_REFERENCES\stage3_arch_kv_analysis.json`.
4. Author all 20 Stage 3 technical, comparative, and benchmark-methodology documents, strictly separating static/computed facts from unexecuted live benchmarks.
5. Validate all 20 files and present the Stage 3 Final Report.

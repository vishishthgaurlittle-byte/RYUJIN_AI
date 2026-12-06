# Stage 03 — Tool Calling Evaluation

**Evaluation Status:** **STATIC ANALYSIS ONLY / LIVE EVALUATION NOT PERFORMED** (No GGUF inference runtime installed on host).

1. **Static Template Coverage (`stage3_arch_kv_analysis.json`):**
   - **Generative models with `tools` / `<tool_call>` template logic (`11` models):** `Qwen3-0.6B`, `Qwen3-0.6B-tools`* (`UNVERIFIED` provenance), `Qwen3-1.7B` (`Q3_K_M`, `Q4_K_M`), `Qwen3-4B` (`Q4_K_S`, `Q4_K_M`), `qwen2.5-1.5b-instruct`, `Qwen2.5-Coder-1.5B`, `qwen2.5-coder-3b (1)`, `Qwen2.5-Math-1.5B`, `Phi-4-mini-instruct`.
   - **Excluded non-generative model (`1`):** `qwen3-embedding-0.6b-q8_0.gguf` inherits a Qwen3 chat template string containing `"tools"`, **but is an embedding model (`is_generative_tool_capable_candidate: false`) and is NOT counted as a tool-calling model.**
   - **No tool template (`3`):** `SmolLM2-1.7B-Instruct`, `Qwen2.5-VL-3B-Instruct`, `Qwen3-ASR-0.6B`.
2. **Important Distinction:** Chat-template support is a **formatting prerequisite**, not proof of actual tool-calling accuracy. Live JSON-schema & error-recovery testing remains `NOT TESTED`.

# Stage 03 — Tool Calling Evaluation

**Evaluation Status:** **STATIC ANALYSIS ONLY / LIVE EVALUATION NOT PERFORMED** (No GGUF inference runtime installed on host).

1. **Static Template Coverage (`gguf_forensic_metadata.json`):**
   - **Tool-template support detected (`12` models):** `Qwen3-0.6B`, `Qwen3-0.6B-tools`* (`UNVERIFIED` provenance), `Qwen3-1.7B` (Q3/Q4), `Qwen3-4B` (Q4_K_S/M), `qwen2.5-1.5b`, `Qwen2.5-Coder-1.5B/3B`, `Qwen2.5-Math-1.5B`, `Phi-4-mini`, `qwen3-embedding`.
   - **No tool template (`3` LLMs):** `SmolLM2-1.7B-Instruct`, `Qwen2.5-VL-3B-Instruct`, `Qwen3-ASR-0.6B`.
2. **Special Focus (`Qwen3-0.6B-tools-Q4_K_M.gguf`):**
   - `310` tensors (`file_type: 15`, `Q4_K_M`, `396.7 MB`), tied embeddings, `qwen3` architecture. Because its GGUF header lacks `repo_url` / fine-tuner metadata, live JSON-schema & error-recovery verification is mandatory before any future routing role is considered.
3. **Planned Tool-Calling Suite (Pending Runtime):** Tool selection accuracy, valid JSON argument generation, schema adherence, and malformed-tool-error recovery.

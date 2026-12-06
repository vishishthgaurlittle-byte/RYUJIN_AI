# Stage 03 — Transformer Architecture Research

**Project:** RYUJIN | **Stage:** 3 | **Date:** 2026-12-06  
**Evidence Basis:** Direct GGUF v3 header & full tensor-name scans (`gguf_forensic_metadata.json`, `stage3_tensor_flags.json`) + official Hugging Face `config.json` revisions (`stage3_arch_kv_analysis.json`).

## Core Architectural Building Blocks Observed Across Local Models
All 15 text/multimodal LLM GGUFs in `A:\MASTER AI\Models\` use **decoder-only causal Transformer** architectures:
1. **Pre-Norm Residual Stream (RMSNorm):** Direct GGUF observation (`*.attention.layer_norm_rms_epsilon` present in all 15 LLM headers).
2. **SwiGLU Feed-Forward Networks:** Officially documented in Qwen2.5/Qwen3/Phi-4/SmolLM2 architectures and directly observed via GGUF `ffn_gate` / `ffn_up` / `ffn_down` tensor naming.
3. **Rotary Position Embeddings (RoPE):** Direct GGUF observation (`*.rope.freq_base` = `10,000` on Phi-4-mini & Qwen2.5-Math; `130,000` on SmolLM2; `1,000,000` on Qwen2.5 & Qwen3).
4. **Attention & QK-Norm:**
   - **MHA:** `SmolLM2-1.7B` (`32` Q / `32` KV heads).
   - **GQA:** All Qwen2.5 (`12/2`, `16/2`), Qwen3 (`16/8`, `32/8`), and Phi-4-mini (`24/8`).
   - **QK-Norm (`attn_q_norm` & `attn_k_norm`):** Direct full-tensor-table verification (`stage3_tensor_flags.json`) confirms `attn_q_norm` + `attn_k_norm` in **all 8 Qwen3 GGUFs**, and absent in Qwen2.5, Phi-4-mini, and SmolLM2.
5. **Embedding & Output Heads (`AUD-S3-011` Explicit Evidence Statuses):**
   Absence of `output.weight` in a GGUF is **not** treated as standalone proof of tied embeddings, and GGUF conversion can materialize `output.weight` even when upstream `config.json` sets `tie_word_embeddings: true`. Therefore, each model is classified under four explicit statuses in `stage3_arch_kv_analysis.json`:
   - **1. Separate output tensor present (`separate_output_tensor_present`):** `qwen3-0.6b-q4_k_m`, `qwen2.5-1.5b-instruct-q4_k_m`, `Qwen3-1.7B-Q3_K_M`, `Qwen3-1.7B-Q4_K_M`, `qwen2.5-coder-3b-instruct-q4_k_m (1)` (all 5 have `tie_word_embeddings: true` in upstream HF `config.json`, indicating the GGUF converter materialized `output.weight`), and `Qwen3-ASR-0.6B-Q8_0` (`tie_word_embeddings` absent in top-level HF `config.json`).
   - **2. Output tensor absent; tied embeddings inferred (`output_tensor_absent_tied_inferred`):** `Qwen3-0.6B-tools-Q4_K_M` (`output.weight` absent in GGUF; upstream HF repo is unverified).
   - **3. Tied embeddings confirmed by official model configuration (`tied_confirmed_by_official_config`):** `Qwen2.5-Coder-1.5B-Instruct-Q3_K_M`, `Qwen2.5-Math-1.5B-Instruct-Q4_K_M`, `SmolLM2-1.7B-Instruct-Q4_K_M`, `Qwen2.5-VL-3B-Instruct-Q4_K_M`, `phi-4-mini-instruct-q4_k_m`, `Qwen3-4B-Q4_K_S`, `Qwen3-4B-Q4_K_M`, and `qwen3-embedding-0.6b-q8_0` (`output.weight` absent in GGUF **and** `tie_word_embeddings: true` verified in pinned official HF `config.json` revisions; see `STAGE_03_SOURCE_AND_EVIDENCE_REGISTER.md`).
   - **4. Unknown or unresolved (`unknown_or_unresolved`):** `flux-2-klein-4b-q4_0`, `flux-2-klein-4b-Q8_0`, `mmproj-Qwen2.5-VL-3B-Instruct-Q8_0`, `mmproj-Qwen3-ASR-0.6B-Q8_0` (non-LLM DiT / multimodal projector artifacts).

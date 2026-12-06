# Stage 03 — Transformer Architecture Research

**Project:** RYUJIN | **Stage:** 3 | **Date:** 2026-12-06  
**Evidence Basis:** Direct GGUF v3 header & full tensor-name scans (`gguf_forensic_metadata.json`, `stage3_tensor_flags.json`) + official model documentation.

## Core Architectural Building Blocks Observed Across Local Models
All 15 text/multimodal LLM GGUFs in `A:\MASTER AI\Models\` use **decoder-only causal Transformer** architectures:
1. **Pre-Norm Residual Stream (RMSNorm):** Direct GGUF observation (`*.attention.layer_norm_rms_epsilon` present in all 15 LLM headers).
2. **SwiGLU Feed-Forward Networks:** Established by official Qwen2.5/Qwen3/Phi-4/SmolLM2 documentation and GGUF `ffn_gate` / `ffn_up` / `ffn_down` tensor naming.
3. **Rotary Position Embeddings (RoPE):** Direct GGUF observation (`*.rope.freq_base` = `10,000` on Phi-4-mini & Qwen2.5-Math; `130,000` on SmolLM2; `1,000,000` on Qwen2.5 & Qwen3).
4. **Attention & QK-Norm:**
   - **MHA:** `SmolLM2-1.7B` (`32` Q / `32` KV heads).
   - **GQA:** All Qwen2.5 (`12/2`, `16/2`), Qwen3 (`16/8`, `32/8`), and Phi-4-mini (`24/8`).
   - **QK-Norm (`attn_q_norm` & `attn_k_norm`):** Direct full-tensor-table verification (`stage3_tensor_flags.json`) confirms `attn_q_norm` + `attn_k_norm` in **all 8 Qwen3 GGUFs**, and absent in Qwen2.5, Phi-4-mini, and SmolLM2.
5. **Embedding & Output Heads (`output.weight` Verification):**
   - Full tensor-name scan (`inspect_gguf_safe.py`) verified `output.weight` **absent** (tied embeddings) in: `Phi-4-mini`, `Qwen2.5-Coder-1.5B`, `Qwen2.5-Math-1.5B`, `Qwen2.5-VL-3B`, `Qwen3-0.6B-tools`, `Qwen3-4B` (`Q4_K_S`/`Q4_K_M`), `qwen3-embedding-0.6b`, and `SmolLM2-1.7B`.
   - Verified `output.weight` **present** (untied) in: `qwen2.5-1.5b`, `qwen2.5-coder-3b (1)`, `qwen3-0.6b`, `Qwen3-1.7B` (`Q3_K_M`/`Q4_K_M`), and `Qwen3-ASR-0.6B`.

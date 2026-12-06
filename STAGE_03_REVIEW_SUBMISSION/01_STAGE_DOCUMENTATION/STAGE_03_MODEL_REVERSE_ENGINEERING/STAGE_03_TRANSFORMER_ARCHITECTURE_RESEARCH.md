# Stage 03 — Transformer Architecture Research

**Project:** RYUJIN | **Stage:** 3 | **Date:** 2026-12-06

## Core Architectural Building Blocks Observed Across Local Models
All 15 text/multimodal LLM GGUFs in `A:\MASTER AI\Models\` use **decoder-only causal Transformer** architectures with:
1. **Pre-Norm Residual Stream (RMSNorm):** Normalizes activations before attention and FFN sublayers using Root Mean Square Layer Normalization (`attention.layer_norm_rms_epsilon` present in all 15 LLM headers), avoiding mean-centering overhead.
2. **SwiGLU Feed-Forward Networks:** Gate + Up + Down projections (`ffn_gate`, `ffn_up`, `ffn_down`) with SiLU/Swish gating.
3. **Rotary Position Embeddings (RoPE):** Encodes relative token positions by rotating Q/K vectors (`rope.freq_base` = `10,000` on Phi-4-mini/Qwen2.5-Math, `130,000` on SmolLM2, `1,000,000` on Qwen2.5/Qwen3).
4. **Attention Variants:**
   - **MHA (Multi-Head Attention):** `SmolLM2-1.7B` (`32` Q heads / `32` KV heads).
   - **GQA (Grouped-Query Attention):** All Qwen2.5 (`12/2`, `16/2`), Qwen3 (`16/8`, `32/8`), and Phi-4-mini (`24/8`) models share KV heads across query groups to shrink KV-cache RAM.
5. **Embedding & Output Heads:** Token embedding table (`token_embd.weight`) and LM head (`output.weight`, tied in smaller models such as `Qwen3-0.6B-tools`, `Qwen2.5-Coder-1.5B`, `Qwen2.5-Math-1.5B`, and `SmolLM2-1.7B` where tensor count is 1 less than untied peers).

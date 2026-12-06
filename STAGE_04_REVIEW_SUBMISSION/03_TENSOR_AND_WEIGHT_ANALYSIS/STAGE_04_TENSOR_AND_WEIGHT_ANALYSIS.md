# STAGE 04 — Tensor and Weight Analysis

**Source Evidence:** `stage4_tensor_forensics.json` (`VERIFIED_FROM_TENSOR_METADATA`).

## 1. Per-Layer Tensor Anatomy Comparison
- **Qwen3 (`blk.i`):** `11` tensors/layer (`attn_norm`, `attn_q`, `attn_k`, `attn_v`, `attn_q_norm`, `attn_k_norm`, `attn_output`, `ffn_norm`, `ffn_gate`, `ffn_up`, `ffn_down`).
- **Qwen2.5 (`blk.i`):** `12` tensors/layer (no `q_norm`/`k_norm`, adds `attn_q.bias`, `attn_k.bias`, `attn_v.bias`).
- **Phi-4-mini (`blk.i`):** `6` tensors/layer (fused `attn_qkv.weight`, `attn_output.weight`, `attn_norm.weight`, `ffn_norm.weight`, fused `ffn_up.weight`, `ffn_down.weight`).
- **SmolLM2 (`blk.i`):** `9` tensors/layer (`attn_norm`, `attn_q`, `attn_k`, `attn_v`, `attn_output`, `ffn_norm`, `ffn_gate`, `ffn_up`, `ffn_down`).

## 2. Precision & Block-Quantization Reality
- Across all `Q4_K_M` / `Q3_K_M` GGUFs, `RMSNorm` (`*_norm.weight`) and biases remain `F32`, embeddings/output heads use `Q6_K`/`Q4_K`/`Q8_0`, and linear projections use `Q4_K`/`Q3_K`/`Q8_0`.
- **Implication:** Direct tensor-value arithmetic on quantized GGUF blocks introduces severe rounding noise and mismatched scale factors; upstream **BF16/FP16 Safetensors** are mandatory for any authorized future weight merging or initialization.

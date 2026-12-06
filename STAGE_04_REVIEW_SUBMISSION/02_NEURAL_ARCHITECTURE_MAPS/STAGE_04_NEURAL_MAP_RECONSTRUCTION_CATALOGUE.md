# STAGE 04 — Neural Map Reconstruction Catalogue

*Evidence labels strictly follow Section 6: `VERIFIED_FROM_TENSOR_METADATA`, `VERIFIED_FROM_CONFIG`, `VERIFIED_FROM_DIRECT_TENSOR_INSPECTION`, `RECONSTRUCTED_FROM_MULTIPLE_SOURCES`, `INFERRED`, `UNKNOWN`.*

## 1. Qwen3 Block Topology (`VERIFIED_FROM_TENSOR_METADATA` + `VERIFIED_FROM_CONFIG`)
Applies to `Qwen3-0.6B`, `Qwen3-1.7B`, `Qwen3-4B`:
```mermaid
flowchart LR
  IN["token_embd.weight [vocab, H]"] --> B0["blk.i: attn_norm (RMSNorm)"]
  B0 --> QKV["attn_q / attn_k / attn_v (no bias)"]
  QKV --> QKN["attn_q_norm & attn_k_norm (QK-Norm)"]
  QKN --> ROPE["RoPE (freq_base=1,000,000)"]
  ROPE --> GQA["GQA Attention -> attn_output"]
  B0 -->|Residual| ADD1(("+"))
  GQA --> ADD1
  ADD1 --> FN["ffn_norm (RMSNorm)"]
  FN --> SWI["SwiGLU: ffn_gate * silu + ffn_up -> ffn_down"]
  ADD1 -->|Residual| ADD2(("+"))
  SWI --> ADD2
  ADD2 --> ON["output_norm -> output.weight (tied in HF config)"]
```

## 2. Qwen2.5 Block Topology (`VERIFIED_FROM_TENSOR_METADATA` + `VERIFIED_FROM_CONFIG`)
Applies to `Qwen2.5-1.5B`, `Qwen2.5-Coder-1.5B/3B`, `Qwen2.5-Math-1.5B`:
- Identical pre-norm RMSNorm + SwiGLU + RoPE + GQA (`2` KV heads) structure, **except** QKV projections include explicit `attn_q.bias`, `attn_k.bias`, `attn_v.bias` (`VERIFIED_FROM_TENSOR_METADATA`) and there are **no** `attn_q_norm`/`attn_k_norm` tensors.

## 3. Phi-4-mini (`phi3` GGUF) vs. SmolLM2 (`llama` GGUF) (`VERIFIED_FROM_TENSOR_METADATA`)
- **Phi-4-mini:** Fuses Q/K/V into `attn_qkv.weight` and Gate/Up into `ffn_up.weight` (`196` total tensors across `32` layers), with `200,064` vocab.
- **SmolLM2-1.7B:** Unfused `attn_q/k/v` without QKV bias or QK-Norm, `32` Q / `32` KV heads (MHA), `24` layers, `49,152` vocab.

## 4. Multimodal Pathways (`Qwen2.5-VL-3B` & `Qwen3-ASR-0.6B`)
```mermaid
flowchart LR
  IMG["Image / Audio Input"] --> ENC["mmproj Encoder (ViT / Audio Encoder)"]
  ENC --> PROJ["Multimodal Projector (F32/Q8_0)"]
  PROJ --> TOK["Visual / Audio Tokens"]
  TXT["Text Tokens"] --> EMB["token_embd.weight"]
  TOK --> DEC["LLM Decoder (qwen2vl M-RoPE / qwen3vl Thinker)"]
  EMB --> DEC
```

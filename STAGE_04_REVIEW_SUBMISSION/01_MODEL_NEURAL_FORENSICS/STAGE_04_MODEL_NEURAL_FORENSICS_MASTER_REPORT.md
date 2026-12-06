# STAGE 04 — Model Neural Forensics Master Report

**Source Evidence:** `stage4_tensor_forensics.json` (direct GGUF v3 tensor-table parse across all 19 `.gguf` files) + `stage3_arch_kv_analysis.json` + pinned Hugging Face `config.json` revisions.

## 1. Directly Observed Tensor & Parameter Summary

| Model File | GGUF Arch | Tensors | Total Tensor Elements | Tensor Types | Key Structural Observations |
|---|---|---:|---:|---|---|
| `qwen3-0.6b-q4_k_m.gguf` | `qwen3` | 311 | 751,632,384 | Q4_K: 169, F32: 113, Q6_K: 29 | 28L, 1024H, 16Q/8KV, `attn_q_norm`/`attn_k_norm`, `output.weight` materialized |
| `Qwen3-0.6B-tools-Q4_K_M.gguf` | `qwen3` | 310 | 596,049,920 | Q4_K: 168, F32: 113, Q6_K: 29 | Same 28L/1024H backbone; `output.weight` absent (`UNVERIFIED` repo) |
| `Qwen3-1.7B-Q4_K_M.gguf` | `qwen3` | 311 | 2,031,739,904 | Q4_K: 169, F32: 113, Q6_K: 29 | 28L, 2048H, 16Q/8KV, `attn_q_norm`/`attn_k_norm`, `output.weight` materialized |
| `Qwen3-4B-Q4_K_M.gguf` | `qwen3` | 398 | 4,022,468,096 | Q4_K: 216, F32: 145, Q6_K: 37 | 36L, 2560H, 32Q/8KV, `attn_q_norm`/`attn_k_norm`, `output.weight` absent (HF `tie=true`) |
| `qwen2.5-1.5b-instruct-q4_k_m.gguf` | `qwen2` | 339 | 1,777,088,000 | Q4_K: 169, F32: 141, Q6_K: 29 | 28L, 1536H, 12Q/2KV, QKV biases, `output.weight` materialized |
| `Qwen2.5-Coder-1.5B-Instruct-Q3_K_M.gguf` | `qwen2` | 338 | 1,543,714,304 | Q3_K: 112, F32: 141, Q4_K: 81 | Exact same 28L/1536H base as `Qwen2.5-1.5B`, `output.weight` absent |
| `Qwen2.5-Math-1.5B-Instruct-Q4_K_M.gguf` | `qwen2` | 338 | 1,543,714,304 | Q4_K: 168, F32: 141, Q6_K: 29 | Exact same 28L/1536H base as `Qwen2.5-1.5B`, `output.weight` absent |
| `qwen2.5-coder-3b-instruct-q4_k_m (1).gguf` | `qwen2` | 435 | 3,397,103,616 | Q4_K: 217, F32: 181, Q6_K: 37 | 36L, 2048H, 16Q/2KV, `output.weight` materialized |
| `Qwen2.5-VL-3B-Instruct-Q4_K_M.gguf` | `qwen2vl` | 434 | 3,085,938,688 | Q4_K: 216, F32: 181, Q6_K: 37 | 36L, 2048H, M-RoPE; paired with `mmproj` (519 tensors, 668.7M elems) |
| `phi-4-mini-instruct-q4_k_m.gguf` | `phi3` | 196 | 3,836,021,856 | Q4_K: 80, F32: 67, Q5_K: 32, Q6_K: 17 | 32L, 3072H, 24Q/8KV, fused `attn_qkv.weight` & `ffn_up.weight`, 200K vocab |
| `SmolLM2-1.7B-Instruct-Q4_K_M.gguf` | `llama` | 218 | 1,711,376,384 | Q4_K: 144, F32: 49, Q6_K: 25 | 24L, 2048H, 32Q/32KV MHA, 49K vocab, `output.weight` absent |
| `Qwen3-ASR-0.6B-Q8_0.gguf` | `qwen3vl` | 311 | 751,632,384 | Q8_0: 198, F32: 113 | 28L/1024H thinker; paired with `mmproj` (302 tensors, 187.7M elems) |
| `qwen3-embedding-0.6b-q8_0.gguf` | `qwen3` | 310 | 595,776,512 | Q8_0: 197, F32: 113 | 28L/1024H, 151,669 vocab, contrastive objective |
| `flux-2-klein-4b-Q8_0.gguf` | `UNKNOWN` | 149 | 3,875,544,576 | Q8_0: 80, BF16: 69 | DiT image diffusion transformer; missing VAE & text encoder |

## 2. GGUF Format Limitation for Weight Editing (`Section 5.4`)
Local `.gguf` files are **quantized inference containers** (`Q4_K`, `Q3_K`, `Q8_0`). Lossy 3-bit/4-bit block quantization cannot be used directly for high-precision weight merging or gradient training; any authorized future weight initialization or merging experiment must pull upstream **BF16/FP16 Safetensors** from the pinned official Hugging Face revisions.

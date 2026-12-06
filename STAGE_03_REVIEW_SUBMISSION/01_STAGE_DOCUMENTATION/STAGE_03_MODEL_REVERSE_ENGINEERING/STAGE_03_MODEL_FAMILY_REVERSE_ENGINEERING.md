# Stage 03 — Model Family Reverse Engineering

**Source Evidence:** `gguf_forensic_metadata.json` & `stage3_arch_kv_analysis.json`.

| Family | Models in Collection | `arch` | Layers | `emb` / `ffn` | Heads (Q/KV) | `hdim` | Key Architectural Variations |
|---|---|---|---|---:|---|---:|---|
| **Qwen3** | `0.6B`, `0.6B-tools`*, `1.7B` (Q3/Q4), `4B` (Q4_K_S/M), `Embedding-0.6B` | `qwen3` | 28 (0.6B/1.7B), 36 (4B) | `1024/3072`, `2048/6144`, `2560/9728` | `16/8`, `32/8` | 128 | QK-Norm tensors + `8` KV heads; *`0.6B-tools` provenance `UNVERIFIED` |
| **Qwen3-ASR** | `Qwen3-ASR-0.6B-Q8_0` + `mmproj` | `qwen3vl` + `clip` | 28 | `1024/3072` | `16/8` | 128 | Audio encoder projector (`188M`) feeding `qwen3vl` decoder |
| **Qwen2.5** | `1.5B`, `Coder-1.5B`, `Coder-3B`, `Math-1.5B` | `qwen2` | 28 (1.5B), 36 (3B) | `1536/8960`, `2048/11008` | `12/2`, `16/2` | 128 | Aggressive `2`-KV-head GQA; Math uses `rope=10000` (4K ctx) vs `1M` (32K) |
| **Qwen2.5-VL** | `Qwen2.5-VL-3B` + `mmproj` | `qwen2vl` + `clip` | 36 | `2048/11008` | `16/2` | 128 | M-RoPE / vision projector (`669M`), 128K declared ctx |
| **Phi-4-mini** | `phi-4-mini-instruct-q4_k_m` | `phi3` | 32 | `3072/8192` | `24/8` | 128 | 200K vocab (`200,064`), 131K declared ctx, `rope=10000` |
| **SmolLM2** | `SmolLM2-1.7B-Instruct-Q4_K_M` | `llama` | 24 | `2048/8192` | **`32/32` (MHA)** | 64 | Full MHA (no GQA), 49,152 vocab, 8K ctx |
| **FLUX.2 Klein** | `flux-2-klein-4b` (`q4_0`, `Q8_0`) | `UNKNOWN` (DiT) | N/A | N/A | N/A | N/A | 149-tensor diffusion transformer only; **missing VAE & text encoder** |

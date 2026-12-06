# Stage 03 — Attention and KV-Cache Analysis

**Source Evidence:** `stage3_arch_kv_analysis.json` & `stage3_tensor_flags.json` (computed from GGUF v3 headers; **theoretical decoder KV cache only**, not measured runtime RSS).

**Formulas:**
- **FP16 KV Bytes/Token:** $2 \times L \times H_{\text{kv}} \times d_{\text{head}} \times 2$
- **Q8_0 KV Bytes/Token:** $2 \times L \times H_{\text{kv}} \times d_{\text{head}} \times \frac{34}{32}$ *(each 32-element Q8_0 block occupies `34` bytes: `32` int8 values + `1` FP16 scale)*

| Model | $L$ | $H_{\text{kv}}$ | $d_{\text{head}}$ | FP16 / Tok | FP16 @ 4K | Q8_0 / Tok | Q8_0 @ 4K | Scope / Caveat |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| `qwen2.5-1.5b` / `Coder-1.5B` / `Math-1.5B` | 28 | 2 | 128 | `28,672 B` | `112.0 MiB` | `15,232 B` | **`59.5 MiB`** | Decoder KV only |
| `qwen2.5-coder-3b (1)` / `Qwen2.5-VL-3B` | 36 | 2 | 128 | `36,864 B` | `144.0 MiB` | `19,584 B` | **`76.5 MiB`** | *VL excludes vision encoder, `mmproj` (`669M`), & activations* |
| `Qwen3-0.6B` / `0.6B-tools` / `1.7B` | 28 | 8 | 128 | `114,688 B` | `448.0 MiB` | `60,928 B` | **`238.0 MiB`** | Decoder KV only |
| `Qwen3-ASR-0.6B` | 28 | 8 | 128 | `114,688 B` | `448.0 MiB` | `60,928 B` | **`238.0 MiB`** | *Excludes audio encoder, `mmproj` (`188M`), & activations* |
| `qwen3-embedding-0.6b` | 28 | 8 | 128 | `114,688 B` | `448.0 MiB` | `60,928 B` | **`238.0 MiB`** | *Theoretical single-pass forward only; not persistent autoregressive KV* |
| `Phi-4-mini` | 32 | 8 | 128 | `131,072 B` | `512.0 MiB` | `69,632 B` | **`272.0 MiB`** | Decoder KV only |
| `Qwen3-4B` (`Q4_K_S`, `Q4_K_M`) | 36 | 8 | 128 | `147,456 B` | `576.0 MiB` | `78,336 B` | **`306.0 MiB`** | Decoder KV only |
| `SmolLM2-1.7B` *(MHA)* | 24 | **32** | 64 | `196,608 B` | `768.0 MiB` | `104,448 B` | **`408.0 MiB`** | Highest KV/token (no GQA) |

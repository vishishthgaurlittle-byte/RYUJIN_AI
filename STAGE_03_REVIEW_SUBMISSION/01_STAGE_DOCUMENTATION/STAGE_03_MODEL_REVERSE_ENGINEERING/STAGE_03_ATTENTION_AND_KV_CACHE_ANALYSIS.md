# Stage 03 — Attention and KV-Cache Analysis

**Formula (Computed from GGUF Headers):**  
$$\text{KV Bytes/Token (FP16)} = 2 \times L \times H_{\text{kv}} \times d_{\text{head}} \times 2$$

| Model | Layers ($L$) | KV Heads ($H_{\text{kv}}$) | $d_{\text{head}}$ | FP16 KV / Token | FP16 @ 4K Ctx | FP16 @ 32K Ctx | Q8_0 @ 4K Ctx |
|---|---:|---:|---:|---:|---:|---:|---:|
| `qwen2.5-1.5b` / `Coder-1.5B` / `Math-1.5B` | 28 | 2 | 128 | `28,672 B` | **`112.0 MiB`** | `896.0 MiB` | `56.0 MiB` |
| `qwen2.5-coder-3b` / `Qwen2.5-VL-3B` | 36 | 2 | 128 | `36,864 B` | **`144.0 MiB`** | `1,152.0 MiB` | `72.0 MiB` |
| `Qwen3-0.6B` / `0.6B-tools` / `1.7B` / `ASR` / `Emb` | 28 | 8 | 128 | `114,688 B` | **`448.0 MiB`** | `3,584.0 MiB` | `224.0 MiB` |
| `Phi-4-mini` | 32 | 8 | 128 | `131,072 B` | **`512.0 MiB`** | `4,096.0 MiB` | `256.0 MiB` |
| `Qwen3-4B` (`Q4_K_S`, `Q4_K_M`) | 36 | 8 | 128 | `147,456 B` | **`576.0 MiB`** | `4,608.0 MiB` | `288.0 MiB` |
| `SmolLM2-1.7B` *(MHA)* | 24 | **32** | 64 | `196,608 B` | **`768.0 MiB`** | `6,144.0 MiB` | `384.0 MiB` |

**Key Architectural Finding:** `Qwen2.5` (`2` KV heads) uses **4x less KV-cache RAM per token** than `Qwen3` (`8` KV heads) and **6.86x less** than `SmolLM2-1.7B` (`32` KV heads). On a `16 GB` host with `~7.3–8.5 GiB` free RAM, 32K+ contexts on Qwen3-4B (`4.5 GiB` KV alone) or Phi-4-mini (`16 GiB` at 128K) are infeasible; practical local context budgets are **2K–8K tokens** (or Q8_0 KV quantization).

# Stage 03 — Model Comparison Matrix

*Architectural & KV values are **observed/computed from GGUF headers** (`stage3_arch_kv_analysis.json`, `stage3_tensor_flags.json`). Tied-embedding status combines direct GGUF tensor scan with official Hugging Face `config.json` (`tie_word_embeddings`). Live tok/s is `NOT TESTED` pending runtime approval.*

| Model | Size (GiB) | Quant | Arch | Tied-Embedding Evidence Status | FP16 / Q8_0 @ 4K | Max Ctx | Gen Tool Template? | License | Hardware Fit |
|---|---:|---|---|---|---:|---:|---|---|---|
| `qwen3-0.6b-q4_k_m` | 0.45 | Q4_K_M | `qwen3` | Separate `output.weight` present (HF `tie=true`) | 448 / 238 MiB | 40,960 | Yes | Apache-2.0 | High |
| `Qwen3-0.6B-tools` | 0.37 | Q4_K_M | `qwen3` | `output.weight` absent; tied inferred (unverified repo) | 448 / 238 MiB | 40,960 | Yes | `UNVERIFIED` | High |
| `qwen2.5-1.5b-instruct` | 1.04 | Q4_K_M | `qwen2` | Separate `output.weight` present (HF `tie=true`) | 112 / 59.5 MiB | 32,768 | Yes | Apache-2.0 | High |
| `Qwen2.5-Coder-1.5B` | 0.77 | Q3_K_M | `qwen2` | Tied confirmed (`output.weight` absent + HF `tie=true`) | 112 / 59.5 MiB | 32,768 | Yes | Apache-2.0 | High |
| `Qwen2.5-Math-1.5B` | 0.92 | Q4_K_M | `qwen2` | Tied confirmed (`output.weight` absent + HF `tie=true`) | 112 / 59.5 MiB | 4,096 | Yes | Apache-2.0 | High |
| `Qwen3-1.7B-Q3_K_M` | 1.00 | Q3_K_M | `qwen3` | Separate `output.weight` present (HF `tie=true`) | 448 / 238 MiB | 40,960 | Yes | Apache-2.0 | High |
| `Qwen3-1.7B-Q4_K_M` | 1.19 | Q4_K_M | `qwen3` | Separate `output.weight` present (HF `tie=true`) | 448 / 238 MiB | 40,960 | Yes | Apache-2.0 | High |
| `SmolLM2-1.7B-Instruct` | 0.98 | Q4_K_M | `llama` | Tied confirmed (`output.weight` absent + HF `tie=true`) | 768 / 408 MiB | 8,192 | No | Apache-2.0 | Moderate (high KV) |
| `qwen2.5-coder-3b (1)` | 1.96 | Q4_K_M | `qwen2` | Separate `output.weight` present (HF `tie=true`) | 144 / 76.5 MiB | 32,768 | Yes | Apache-2.0 | Conditional (seq.) |
| `Qwen2.5-VL-3B` + `mmproj` | 2.58 | Q4/Q8 | `qwen2vl` | Tied confirmed (`output.weight` absent + HF `tie=true`) | 144 / 76.5 MiB* | 128,000 | No | Qwen Research | Conditional (seq.) |
| `phi-4-mini-instruct` | 2.32 | Q4_K_M | `phi3` | Tied confirmed (`output.weight` absent + HF `tie=true`) | 512 / 272 MiB | 131,072 | Yes | MIT | Conditional (seq.) |
| `Qwen3-4B-Q4_K_S` | 2.22 | Q4_K_S | `qwen3` | Tied confirmed (`output.weight` absent + HF `tie=true`) | 576 / 306 MiB | 40,960 | Yes | Apache-2.0 | Conditional (seq.) |
| `Qwen3-4B-Q4_K_M` | 2.33 | Q4_K_M | `qwen3` | Tied confirmed (`output.weight` absent + HF `tie=true`) | 576 / 306 MiB | 40,960 | Yes | Apache-2.0 | Conditional (seq.) |
| `Qwen3-ASR-0.6B` + `mmproj` | 0.95 | Q8_0 | `qwen3vl` | Separate `output.weight` present (HF `tie` absent) | 448 / 238 MiB* | 65,536 | No | Apache-2.0 | High (seq.) |
| `qwen3-embedding-0.6b` | 0.60 | Q8_0 | `qwen3` | Tied confirmed (`output.weight` absent + HF `tie=true`) | 448 / 238 MiB** | 32,768 | **No (Embedding)** | Apache-2.0 | High |
| `flux-2-klein-4b-q4_0` / `Q8` | 2.10 / 4.01 | Q4_0 / Q8_0 | DiT | Unknown / Unresolved (non-LLM DiT) | N/A | N/A | N/A | Apache-2.0 | **Not Suitable** |

*\*Decoder KV only; excludes encoder, projector, & activations. \*\*Theoretical single-pass forward only.*

# STAGE 04 — Architecture Reproduction and Modification

## 1. Reusable Architectural Mechanisms Evaluated
| Mechanism | Source Model(s) | Purpose | CPU / 16 GB RAM Impact | RYUJIN Design Decision |
|---|---|---|---|---|
| **Pre-Norm RMSNorm** | All 15 LLMs | Stabilizes deep residual training with lower compute than LayerNorm | Negligible overhead (`F32` 1D vectors) | **Reproduce** |
| **GQA (`2`–`4` KV heads)** | Qwen2.5 (`2` KV), Qwen3 (`8` KV) | Compresses KV-cache RAM & bandwidth by `4x`–`8x` vs MHA | **Critical:** `Qwen2.5-1.5B` (`2` KV) held `2.18 t/s` @ `d=4096` vs `0.93 t/s` for `Qwen3-0.6B` (`8` KV) | **Reproduce & Modify:** Use **GQA with `2` or `4` KV heads** (not `8` or `32`!) |
| **QK-Norm (`attn_q_norm`/`k_norm`)** | Qwen3 | Prevents attention logit growth & stabilizes FP16/BF16 training | Tiny `head_dim` RMSNorm overhead | **Reproduce** in RYUJIN-Core |
| **SwiGLU FFN** | All 15 LLMs | Gated SiLU FFN (`ffn_gate`, `ffn_up`, `ffn_down`) | Dominant FLOP/bandwidth cost | **Reproduce** |
| **RoPE (`freq_base=1,000,000`)** | Qwen2.5 / Qwen3 | Long-context rotary extrapolation without learned pos-embed table | Zero parameter overhead | **Reproduce** |
| **Tied Input/Output Embeddings** | HF configs (`tie_word_embeddings=true`) | Saves `vocab * H` parameters (~`233M`–`307M` params at `151K`–`200K` vocab) | Saves ~`150–250 MB` RAM at `Q4_K_M` | **Reproduce** |

## 2. Proposed Modifications Requiring New Training
Changing KV-head count (e.g., `8` → `2` or `4`), hidden width, layer depth, or replacing a `151K` tokenizer with a `100K`–`200K` Hindi-optimized tokenizer **invalidates existing learned weights** and requires full or continued pretraining / multi-teacher distillation.

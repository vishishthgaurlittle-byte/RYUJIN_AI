# STAGE 04 — Original RYUJIN Neural Architecture Specification

**Architecture Name:** `RYUJIN-Core-1.6B-v1` (Candidate B: Unified Intelligence Core + Sequential Specialist Branches)  
**Design Status:** `PROPOSED` (Blueprint Only — No Implementation Authorized)

## 1. Core Topology & Parameter Budget
- **Type:** Decoder-only causal Transformer
- **Layers ($L$):** `28`
- **Hidden Dimension ($H$):** `1536`
- **Intermediate FFN Dimension ($I$):** `8960` (SwiGLU: `gate`, `up`, `down`)
- **Attention:** Grouped-Query Attention (GQA) with **`12` Query heads** and **`2` KV heads** (`head_dim = 128`) — chosen directly from Stage 3 empirical proof that `2` KV heads hold `2.18 t/s` @ `4096` context (`59.5 MiB` `Q8_0` KV @ 4K) vs. `0.93 t/s` on `8`-KV-head models.
- **Normalization & Stability:** Pre-norm `RMSNorm` (`eps = 1e-6`) + **QK-Norm** (`attn_q_norm`, `attn_k_norm`, reproduced from Qwen3 to stabilize BF16/FP16 training).
- **Positional Encoding:** RoPE (`freq_base = 1,000,000`, target operational context `4,096`–`8,192` on CPU).
- **Embeddings:** Tied input/output embeddings (`tie_word_embeddings = true`), saving `~233M` parameters (`~150 MB` RAM at `Q4_K_M`).
- **Estimated Total Parameters:** `~1.54B` (at `151,936` vocab) to `~1.62B` (at `200,064` Hindi-efficient vocab).

## 2. Originality & Honest Attribution Assessment (`Section 11.5`)
- **Reproduced Mechanisms:** Pre-norm RMSNorm, SwiGLU, RoPE `1M`, GQA-2KV (from Qwen2.5), and QK-Norm (from Qwen3). We explicitly do **not** claim these standard Transformer blocks are novel.
- **What Is Original to RYUJIN:**
  1. **Hardware-Driven Hybrid Topology:** Combining Qwen2.5's `2`-KV-head memory-bandwidth efficiency with Qwen3's QK-Norm stability and (optionally) a Hindi/Hinglish-compact `200K`-class vocabulary (`2.25` vs `4.55` Devanagari tokens/word), specifically engineered for dual-channel DDR4-2133 2C/4T CPU inference.
  2. **Unified Multi-Teacher Knowledge + Learned Identity:** Distilling reasoning (`Qwen3-4B`), coding (`Qwen2.5-Coder-3B`), math (`Qwen2.5-Math-1.5B`), and multilingual fluency (`Phi-4-mini`) together with an original, non-derivative RYUJIN personality corpus and DPO preference alignment.
  3. **Memory-Interface Conditioning Tokens:** Dedicated special tokens (`<|mem_query|>`, `<|mem_ctx|>`, `<|tool_call|>`, `<|tool_result|>`) reserved at the model boundary for future Stage 8 encrypted memory integration.

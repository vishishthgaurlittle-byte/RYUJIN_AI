# RYUJIN — Weight Transfer Experiment Plan

**Rule:** Original `.gguf` files in `A:\MASTER AI\Models\` are NEVER modified. All weight experiments operate strictly on isolated copies.

1. **Experiment `WT-01` (Shape & Parameter Verification — Local M1):** Verify `RyujinTransformer` parameter counting, tied vs. untied embedding shapes, and `Safetensors` save/load round-trip on `RYUJIN-Proto-12M`.
2. **Experiment `WT-02` (TIES/Linear Merge Feasibility — Future Cloud GPU / Safetensors):** Upon separate approval to fetch official BF16 `Qwen2.5-1.5B` (`Base`, `Instruct`, `Coder-1.5B`, `Math-1.5B`), compute task vectors $\tau_i = \theta_i - \theta_{\text{base}}$, run TIES sign-conflict resolution, and measure perplexity & coding/math pass rates vs. single checkpoints.
3. **Experiment `WT-03` (QK-Norm Initialization Bridge):** When adding Qwen3-style `attn_q_norm`/`attn_k_norm` (`1.0` initialized `RMSNorm`) onto a `2`-KV GQA core, measure short-horizon stabilization during continued pretraining/distillation.

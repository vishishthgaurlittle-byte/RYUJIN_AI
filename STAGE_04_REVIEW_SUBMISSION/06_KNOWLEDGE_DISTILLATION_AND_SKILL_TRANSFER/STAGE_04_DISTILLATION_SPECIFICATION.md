# STAGE 04 — Distillation Specification

## 1. Why Sequence-Level & Cross-Tokenizer Distillation Is Required
- White-box logit/KL distillation ($\mathcal{L}_{\text{KL}}(P_{\text{teacher}} \| P_{\text{student}})$) requires **identical tokenizers and vocabularies**.
- Because `Phi-4-mini` (`200,064` vocab), `Qwen2.5/Qwen3` (`151,936` vocab), and `SmolLM2` (`49,152` vocab) use **incompatible tokenizers**, averaging raw teacher logits is mathematically invalid without vocabulary projection/OT alignment.
- **Selected Multi-Teacher Pipeline:**
  1. **Black-Box / Sequence-Level & Rationale Distillation:** Teachers generate verified solutions, reasoning traces, code + tests, and multilingual explanations; RYUJIN trains on verified target sequences ($\mathcal{L}_{\text{CE}}$) + DPO preference pairs.
  2. **Optional White-Box Logit Distillation (Same-Tokenizer Subset):** If RYUJIN adopts a `Qwen`-compatible vocabulary or projection layer, white-box top-$k$ forward/reverse KL distillation can be applied from `Qwen3-4B` / `Qwen2.5-Coder-3B` on external GPU compute.

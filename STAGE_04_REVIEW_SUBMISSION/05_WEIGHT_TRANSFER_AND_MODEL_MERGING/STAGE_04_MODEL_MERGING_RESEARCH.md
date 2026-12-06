# STAGE 04 — Model Merging Research

**Primary References:** TIES-Merging (`arXiv:2306.01708`), Git Re-Basin (`arXiv:2209.04836`), DARE, SLERP, Task Arithmetic.

## 1. Method Applicability to RYUJIN Inventory
- **Task Arithmetic / TIES-Merging / DARE:** Valid **only** when source models share an identical architecture and common pretraining initialization (`θ_base`, e.g., `Qwen2.5-1.5B` → `Instruct`, `Coder-1.5B`, `Math-1.5B` in BF16 Safetensors). TIES resolves sign conflicts (`sgn`) and trims low-magnitude task vectors (`τ_i = θ_i - θ_base`) before disjoint mean aggregation.
- **SLERP (Spherical Linear Interpolation):** Useful for 2-model interpolation along the same trajectory (`Qwen2.5-1.5B-Instruct` ↔ `Qwen2.5-Coder-1.5B`), but degrades when interpolating across >2 disparate specialists without task-vector trimming.
- **Git Re-Basin (Permutation Alignment):** Demonstrated primarily on vision/MLP/ResNet basins; **cross-architecture LLM merging via permutation matching remains experimental (`NOT_VERIFIED`)** when layer counts, KV heads, and vocabularies differ (`Phi-4-mini` vs `Qwen3` vs `SmolLM2`).
- **Conclusion:** Use **TIES/DARE-TIES** only within aligned same-ancestry checkpoints (as a potential initialization/teacher experiment in BF16), and use **multi-teacher knowledge distillation** to unify cross-family intelligence (`Phi-4-mini` + `Qwen3-4B` + `Qwen2.5-Coder-3B` + `Qwen2.5-Math`) into the original `RYUJIN-Core` architecture.

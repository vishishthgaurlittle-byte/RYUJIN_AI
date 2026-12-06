# STAGE 04 — Neural Weight Transfer Master Report

**Supporting Artifacts:** `STAGE_04_TENSOR_COMPATIBILITY_MATRIX.csv`, `STAGE_04_WEIGHT_TRANSFER_FEASIBILITY.json`.

## 1. Summary of Tensor Compatibility Classifications (9-Category Taxonomy)
1. **`TRANSFER_AFTER_CONVERSION` (`Qwen2.5-1.5B-Instruct` + `Qwen2.5-Coder-1.5B` + `Qwen2.5-Math-1.5B`):**
   - **Evidence:** `stage4_tensor_forensics.json` confirms identical `28` layers, `1536` hidden, `8960` FFN, `12` Q / `2` KV heads, `151,936` vocab, and shared `Qwen2.5-1.5B` base ancestry.
   - **Constraint:** Local `.gguf` files are lossy `Q4_K_M`/`Q3_K_M` quantizations (`output.weight` materialized on Instruct, absent on Coder/Math). Merging requires pulling official **BF16 Safetensors** (`Qwen/Qwen2.5-1.5B-Instruct`, `Qwen2.5-Coder-1.5B-Instruct`, `Qwen2.5-Math-1.5B-Instruct`) and applying **TIES-Merging** or **DARE-TIES** relative to the `Qwen/Qwen2.5-1.5B` base checkpoint.
2. **`REQUIRES_ADDITIONAL_TRAINING` (`Qwen2.5-Coder-3B` ↔ `Qwen2.5-VL-3B`):** Same `36L/2048H/16Q/2KV` decoder dimensions, but VL uses M-RoPE and visual-token conditioning.
3. **`NOT_VERIFIED` (`Qwen3-0.6B` ↔ `Qwen3-0.6B-tools`):** Matching `28L/1024H` shapes, but `Qwen3-0.6B-tools` provenance and license are `UNVERIFIED` (excluded from production transfer).
4. **`SEPARATE_SPECIALIST_COMPONENT` (`Qwen3-Embedding-0.6B`, `Qwen3-ASR-0.6B` + `mmproj`, `Qwen2.5-VL` `mmproj`):** Contrastive embedding / multimodal encoder weights cannot be naively averaged into a causal LM.
5. **`KNOWLEDGE_DISTILLATION_ONLY` (Cross-Family: `Phi-4-mini`, `SmolLM2-1.7B`, `Qwen3-4B`/`1.7B` ↔ `Qwen2.5-1.5B`):** Incompatible layer counts, hidden dims, fused QKV (`phi3`), MHA (`SmolLM2`), QK-Norm (`Qwen3` vs `Qwen2.5`), and vocabularies (`49K` vs `151K` vs `200K`).
6. **`NOT_FEASIBLE` (`FLUX.2-klein-4B` ↔ Causal LMs):** DiT image diffusion transformer; incompatible paradigm.

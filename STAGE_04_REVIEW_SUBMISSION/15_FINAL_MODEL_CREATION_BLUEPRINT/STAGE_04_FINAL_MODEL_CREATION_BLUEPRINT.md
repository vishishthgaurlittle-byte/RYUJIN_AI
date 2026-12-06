# STAGE 04 — Final Original RYUJIN Model Creation Blueprint

**Controlling Specification:** `RYUJIN-Core-1.6B-v1` (Version `1.0.0-blueprint`, Stage 04 `PROPOSED` — **Implementation NOT Authorized**)

1. **Recommended Architecture (`Candidate B`):** Unified `1.54B–1.62B` causal Transformer core (`28` layers, `1536` hidden, `8960` SwiGLU FFN, **`12` Q / `2` KV GQA**, `RMSNorm` + `QK-Norm`, `RoPE 1M`, tied embeddings) + sequential specialist branches (`Qwen3-Embedding-0.6B` retrieval, `Qwen3-ASR-0.6B` audio, `Qwen2.5-VL-3B` research-only vision, optional remote `FLUX.2-klein-4B`).
2. **What Is Reproduced / Transferred / Distilled / Original:**
   - **Reproduced:** `2`-KV GQA (Qwen2.5), `QK-Norm` (Qwen3), `SwiGLU`, `RMSNorm`, `RoPE 1M`.
   - **Optional Compatible Weight Init (`TRANSFER_AFTER_CONVERSION`):** BF16 `TIES`-merge of `Qwen2.5-1.5B` (`Instruct` + `Coder-1.5B` + `Math-1.5B`) if retaining `151,936` Qwen vocab (derivative-initialized, documented honestly).
   - **Multi-Teacher Distillation (`KNOWLEDGE_DISTILLATION_ONLY`):** Sequence/rationale distillation from `Qwen3-4B`, `Phi-4-mini`, `Qwen2.5-Coder-3B`, and `Qwen2.5-Math-1.5B` with automated code/math/boilerplate verification.
   - **Original Engineering:** Hardware-driven `2`-KV + `QK-Norm` + memory-interface token design, optional `200K`-class Hindi-efficient vocabulary (`2.25` vs `4.55` Devanagari tok/word), and 100% original RYUJIN personality corpus + DPO alignment.
3. **Training & Compute Plan:** External cloud GPU (`1x–4x A100 80GB`) for BF16 distillation + SFT + DPO; export to `GGUF Q4_K_M` (`~1.05 GiB`, `59.5 MiB` `Q8_0` KV @ 4K, `~1.93 GB` peak WS) for local CPU-only (`-ngl 0 -t 2`) execution on i3-6100T / 16 GB RAM.
4. **Separate Future Authorization Gates:** (a) User acceptance of Stage 4; (b) `DEC-003` & `DEC-008` approval (external GPU budget + tokenizer choice); (c) Stage 5+ pilot build authorization.

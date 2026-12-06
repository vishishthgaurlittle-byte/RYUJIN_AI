# STAGE 04 — Original RYUJIN Architecture Candidates

| Candidate | Description | Weight Reuse | Multi-Teacher Distillation | Local 16 GB CPU Fit | Verdict |
|---|---|---|---|---|---|
| **A. Fully Unified From-Scratch (`RYUJIN-1.5B-KV2`)** | Original `28L`, `1536H`, `12Q/2KV` GQA + QK-Norm + SwiGLU + RoPE (`1M`) + Hindi-balanced BPE, trained from scratch | None | Full sequence/rationale distillation | **Excellent** (~1.0 GiB Q4_K_M, ~59.5 MiB KV @ 4K) | **High compute cost** ($10K–$50K+ for full pretraining) |
| **B. Unified Core + Specialist Branches (`RYUJIN-Hybrid-1.5B` — Recommended)** | `1.5B`–`1.8B` GQA-2KV + QK-Norm unified core (for language, reasoning, coding, math, tools, personality) + sequential specialist branches (`Qwen2.5-VL-3B`, `Qwen3-ASR-0.6B`, `Qwen3-Embedding-0.6B`, optional remote `FLUX.2`) | Partial (`Qwen2.5-1.5B` BF16 TIES init if keeping Qwen2.5 topology, OR fresh init for QK-Norm + Hindi vocab) | **Primary:** Multi-teacher (`Qwen3-4B` + `Phi-4-mini` + `Coder-3B` + `Math-1.5B`) + Original RYUJIN Personality SFT/DPO | **Optimal** (`~1.1 GiB` core + `~60 MiB` KV @ 4K; `>= 4.5 GiB` free RAM) | **PRIMARY RECOMMENDED CANDIDATE** |
| **C. Monolithic Multimodal Unified (`3B+`)** | Single checkpoint absorbing ViT, ASR, Embedding, and LLM | Low | High | **Poor** (`>= 3.5–4.8 GiB` WS; `< 2 t/s` on i3-6100T) | Rejected for Phase 2 CPU baseline |
| **D. Pure Router / Prompt Wrapper** | No original training; routes between stock GGUFs | 100% stock | None | Moderate | **REJECTED** (violates Section 0 vision) |

# STAGE 04 — RYUJIN Training and Learning Master Plan

## 1. Three Candidate Training Plans Compared

| Plan | Initialization | Core Method | External GPU Needed? | Originality & Provenance |
|---|---|---|---|---|
| **Plan A (From Scratch)** | Random weights (`RYUJIN-Core-1.6B`) | Pretraining on curated corpus + multi-teacher distillation + SFT + DPO | **Yes** (`8x H100/A100` for weeks; ~$10K–$40K+) | 100% original learned parameters; highest cost |
| **Plan B (Hybrid Compatible Weight-Init — Recommended Practical Path)** | BF16 `TIES`-merged `Qwen2.5-1.5B` (`Instruct` + `Coder-1.5B` + `Math-1.5B`) | Continued pretraining / multi-teacher distillation (`Qwen3-4B`, `Phi-4-mini`, `Coder-3B`) + Original RYUJIN Personality SFT + DPO | **Yes** (modest cloud GPU, e.g. `1x–4x A100 80GB` for days; ~$150–$800) | Derivative-initialized core re-trained with multi-teacher skills + original RYUJIN identity (documented honestly) |
| **Plan C (Original Architecture + Multi-Teacher Distillation)** | Fresh `RYUJIN-Core-1.6B` (`2`-KV GQA + QK-Norm + Hindi-optimal vocab) | Logit/sequence distillation + SFT + DPO | **Yes** (`4x–8x A100/H100`) | 100% original architecture & parameters; moderate-high cost |

## 2. Recommended Staged Pipeline (Pending Separate Build Authorization)
1. **Stage 05+ Pilot (Low-Cost Validation):** Test `TIES`-merge + multi-teacher SFT/DPO on a small external GPU (`1x A100 80GB`) and export to `GGUF Q4_K_M` / `Q8_0` for local i3-6100T benchmarking.
2. **Stage 15 Full Scale:** Scale multi-teacher distillation + DPO once pilot metrics pass acceptance gates.

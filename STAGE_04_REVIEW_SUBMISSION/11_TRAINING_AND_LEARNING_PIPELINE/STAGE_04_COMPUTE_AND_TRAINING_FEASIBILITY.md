# STAGE 04 — Compute and Training Feasibility

**Host Reality Check:** Intel i3-6100T (2C/4T), 16 GB DDR4-2133, 0 GB VRAM **cannot** perform full pretraining, BF16 multi-teacher distillation, or full-parameter SFT of a 1.5B–1.6B model.

| Training Mode (`1.6B` Params) | Weights (BF16) | Gradients + AdamW States | Activations (seq=2048) | Total VRAM Needed | Feasible on Local Host? |
|---|---:|---:|---:|---:|---|
| **Full Pretraining / Full SFT (AdamW)** | ~3.2 GB | ~19.2 GB | ~6–12 GB | **~28–35 GB+** | **NO** (requires `1x A100 40/80GB` or `H100`) |
| **QLoRA (4-bit base + BF16 LoRA)** | ~1.0 GB | ~0.5–1.5 GB | ~4–6 GB | **~6–9 GB VRAM** | **NO** (host has 0 GB VRAM; CPU training is ~100x too slow) |
| **Inference / Quantized Eval (`Q4_K_M`)** | ~1.0 GB | 0 | ~0.9 GB (incl. KV) | **~1.9 GB RAM** | **YES** (`3.0–5.9 t/s` measured locally) |

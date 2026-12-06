# STAGE 04 — Unified vs. Hybrid Architecture Comparison

| Dimension | Pure Monolithic Unified | Modular Multi-Model (No Core Training) | **Unified Core + Specialist Branches (Candidate B)** |
|---|---|---|---|
| **Originality** | High | None (wrapper) | **High** (original unified core + learned RYUJIN personality & distilled skills) |
| **16 GB CPU Latency** | Degrades sharply >2B (`0.67–1.84 t/s`) | High cold-start switching | **Balanced:** `1.5B–1.8B` `2-KV` core stays `~3–6 t/s` (`2.18+ t/s` @ 4K) |
| **Multimodal & Retrieval** | Forces ViT/ASR into every text turn | Separate | **Sequential on-demand** (`Qwen2.5-VL`, `Qwen3-ASR`, `Qwen3-Embedding`) |
| **Training Feasibility** | Very high cost if >3B | Zero | **Feasible** via continued pretraining / multi-teacher distillation on cloud GPU |

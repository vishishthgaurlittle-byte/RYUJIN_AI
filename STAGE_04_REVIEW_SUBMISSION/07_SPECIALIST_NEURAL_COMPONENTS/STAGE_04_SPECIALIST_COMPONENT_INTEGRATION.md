# STAGE 04 — Specialist Neural Components and Integration

**Principle:** Do not force incompatible specialist networks into a single monolithic checkpoint if doing so degrades capability or exceeds 16 GB RAM.

| Specialist | Local Assets | Architecture Role | Integration Strategy for RYUJIN |
|---|---|---|---|
| **Coding (`Qwen2.5-Coder-1.5B/3B`)** | `Q3_K_M` / `Q4_K_M` | Causal LM (`qwen2`) | **Distill** coding/debugging into `RYUJIN-Core` (and optional TIES merge if Qwen2.5-1.5B ancestry) |
| **Mathematics (`Qwen2.5-Math-1.5B`)** | `Q4_K_M` | Causal LM (`qwen2`) | **Distill** verified symbolic/math reasoning into `RYUJIN-Core` |
| **Vision (`Qwen2.5-VL-3B` + `mmproj`)** | `Q4_K_M` + `Q8_0` (668.7M ViT/proj) | ViT + M-RoPE decoder | **Retain as Separate Specialist** (`llama-mtmd-cli` sequential load) or attach ViT+projector adapter in future multimodal phase |
| **Audio (`Qwen3-ASR-0.6B` + `mmproj`)** | `Q8_0` + `Q8_0` (187.7M audio enc) | Audio encoder + ASR thinker | **Retain as Separate ASR Specialist** (cannot be converted to TTS; real speech WER still requires validation) |
| **Embeddings (`Qwen3-Embedding-0.6B`)** | `Q8_0` (1024-d) | Contrastive encoder | **Retain as Separate Retrieval Specialist** (`llama-server --embedding`); do not merge into causal LM head |
| **Image Gen (`FLUX.2-klein-4B`)** | `Q4_0` / `Q8_0` (missing VAE/TE) | DiT flow-matching | **Separate Optional / Remote Specialist** (`NOT TESTABLE` on current CPU/0-VRAM host) |

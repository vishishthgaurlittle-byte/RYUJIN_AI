# Stage 03 — Benchmark Results

**Live Inference Benchmarks Performed:** `0` (`NOT TESTED`)  
**Reason:** No GGUF inference runtime is installed on the host, and installing/running `llama.cpp` requires separate user approval. **No tok/s, latency, or quality scores are fabricated.**

## Capability Coverage & Test Plan Reconciliation

| Capability Category | Representative Model(s) | Runtime / Component Support | Stage 3 Status |
|---|---|---|---|
| **General Instruction & Reasoning** | `qwen3-0.6b-q4_k_m`, `Qwen3-1.7B-Q4_K_M`, `qwen2.5-1.5b-instruct`, `Qwen3-4B-Q4_K_M` | `llama-bench` + `llama-cli` | `NOT TESTED` *(in 4-model Phase A priority queue)* |
| **Coding** | `Qwen2.5-Coder-1.5B-Q3_K_M`, `qwen2.5-coder-3b (1)` | `llama-bench` + `llama-cli` | `NOT TESTED` *(Phase B specialist follow-up)* |
| **Mathematics** | `Qwen2.5-Math-1.5B-Instruct-Q4_K_M` (`4K` max ctx) | `llama-bench` + `llama-cli` | `NOT TESTED` *(Phase B specialist follow-up)* |
| **Tool-Call Formatting** | `Qwen3-0.6B-tools`* (`UNVERIFIED` provenance), `Qwen3-1.7B-Q4_K_M`, `qwen2.5-1.5b` | `llama-cli` (`--temp 0` JSON schema prompt) | `NOT TESTED` *(Phase B specialist follow-up)* |
| **Embedding** | `qwen3-embedding-0.6b-q8_0.gguf` | `llama-embedding` / `llama-server --embedding` | `NOT TESTED` *(separate embedding CLI pass)* |
| **Speech Recognition (ASR)** | `Qwen3-ASR-0.6B-Q8_0` + `mmproj-Qwen3-ASR-0.6B-Q8_0` | `llama-mtmd-cli` (verify audio support in `b13024`) | `NOT TESTED` *(requires audio fixture & `mtmd` verify)* |
| **Vision-Language (VLM)** | `Qwen2.5-VL-3B-Instruct` + `mmproj-Qwen2.5-VL-3B-Instruct-Q8_0` | `llama-mtmd-cli` (`>= 5.8 GiB` free RAM) | `NOT TESTED` *(requires image fixture & sequential RAM)* |
| **Image Generation (Diffusion)** | `flux-2-klein-4b-q4_0` / `Q8_0` | Missing VAE & text encoder + no GPU VRAM | **`NOT TESTABLE ON CURRENT HARDWARE`** |

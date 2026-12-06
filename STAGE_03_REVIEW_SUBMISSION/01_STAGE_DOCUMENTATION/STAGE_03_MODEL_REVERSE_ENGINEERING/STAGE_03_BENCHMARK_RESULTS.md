# Stage 03 — Benchmark Results

**Live Inference Benchmarks Performed:** `0` (`NOT PERFORMED`)  
**Reason:** No GGUF inference runtime (`llama-cli`, `llama-bench`, `llama-server`, `ollama`, `lms`, `llama_cpp`) is installed on the host, and installing runtimes requires separate user approval. **No tok/s, latency, or quality scores are fabricated.**

## Test Scope Classification by Model

| Model | Stage 3 Classification | Live Benchmark Status | Static / Computed Evidence Recorded |
|---|---|---|---|
| `qwen3-0.6b-q4_k_m.gguf` | **LIMITED BENCHMARK** *(planned)* | `PENDING_RUNTIME_INSTALL` | `arch=qwen3`, `28L`, `448 MiB` KV@4K |
| `Qwen3-0.6B-tools-Q4_K_M.gguf` | **LIMITED BENCHMARK** *(planned)* | `PENDING_RUNTIME_INSTALL` | `arch=qwen3`, `28L`, `448 MiB` KV@4K, provenance `UNVERIFIED` |
| `Qwen3-1.7B-Q3_K_M.gguf` / `Q4_K_M` | **FULL BENCHMARK** *(planned)* | `PENDING_RUNTIME_INSTALL` | `arch=qwen3`, `28L`, `448 MiB` KV@4K |
| `Qwen3-4B-Q4_K_S.gguf` / `Q4_K_M` | **LIMITED BENCHMARK** *(planned, sequential)* | `PENDING_RUNTIME_INSTALL` | `arch=qwen3`, `36L`, `576 MiB` KV@4K |
| `qwen3-embedding-0.6b-q8_0.gguf` | **LIMITED BENCHMARK** *(planned)* | `PENDING_RUNTIME_INSTALL` | `arch=qwen3`, `1024`-dim, `Q8_0` |
| `Qwen3-ASR-0.6B-Q8_0.gguf` + `mmproj` | **LIMITED BENCHMARK** *(planned)* | `PENDING_RUNTIME_INSTALL` | `qwen3vl` + `clip` (`188M`), `0.95 GiB` |
| `qwen2.5-1.5b-instruct-q4_k_m.gguf` | **FULL BENCHMARK** *(planned)* | `PENDING_RUNTIME_INSTALL` | `arch=qwen2`, `28L`, `112 MiB` KV@4K |
| `Qwen2.5-Coder-1.5B` / `Coder-3B` | **FULL / LIMITED** *(planned)* | `PENDING_RUNTIME_INSTALL` | `112 MiB` / `144 MiB` KV@4K |
| `Qwen2.5-Math-1.5B-Instruct-Q4_K_M` | **LIMITED BENCHMARK** *(planned)* | `PENDING_RUNTIME_INSTALL` | `4,096` max ctx, `112 MiB` KV@4K |
| `Qwen2.5-VL-3B-Instruct` + `mmproj` | **LIMITED BENCHMARK** *(planned)* | `PENDING_RUNTIME_INSTALL` | `qwen2vl` + `clip` (`669M`), `144 MiB` KV@4K |
| `phi-4-mini-instruct-q4_k_m.gguf` | **LIMITED BENCHMARK** *(planned)* | `PENDING_RUNTIME_INSTALL` | `phi3`, `32L`, `512 MiB` KV@4K |
| `SmolLM2-1.7B-Instruct-Q4_K_M.gguf` | **LIMITED BENCHMARK** *(planned)* | `PENDING_RUNTIME_INSTALL` | `llama` MHA (`32/32`), `768 MiB` KV@4K |
| `flux-2-klein-4b-q4_0.gguf` & `Q8_0` | **NOT TESTABLE ON CURRENT HARDWARE** | `NOT_TESTABLE` | Static GGUF v3 DiT only; missing VAE/TE + no GPU VRAM |

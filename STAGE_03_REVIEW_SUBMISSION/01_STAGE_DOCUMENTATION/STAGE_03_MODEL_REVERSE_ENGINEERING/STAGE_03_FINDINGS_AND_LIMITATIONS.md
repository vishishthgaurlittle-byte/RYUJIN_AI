# Stage 03 — Findings and Limitations

1. **`FIND-S3-001` (Medium — Missing Inference Runtime):** No GGUF inference runtime (`llama.cpp`, `ollama`, `llama_cpp`) is installed on the host. Live tok/s, cold-load time, and quality benchmarks could not be executed without violating the no-install boundary.
2. **`FIND-S3-002` (High — KV-Cache Architectural Divergence):** Computed GGUF KV-cache math shows `Qwen2.5` (`2` KV heads, `112 MiB`@4K) is **4x** more KV-memory-efficient than `Qwen3` (`8` KV heads, `448 MiB`@4K) and **6.86x** more efficient than `SmolLM2-1.7B` (`32` KV heads MHA, `768 MiB`@4K).
3. **`FIND-S3-003` (Medium — Advertised vs. Usable Context):** Phi-4-mini (`131K`) and Qwen2.5-VL (`128K`) cannot allocate their maximum contexts on a `16 GB` host (`Phi-4-mini` 128K FP16 KV alone = `16 GiB`).
4. **`FIND-S3-004` (Inherited Stage 2 Findings):** `Qwen3-0.6B-tools` provenance remains `UNVERIFIED`, and `flux-2-klein-4b` remains `NOT TESTABLE ON CURRENT HARDWARE` (missing VAE/TE + no GPU VRAM).

# Stage 03 — Quantization Research

1. **Formats Observed in Collection:**
   - **Unquantized / Reference (`F32`, `F16`, `BF16`):** Used for 1D norms/biases (`F32` in all LLMs) and `BF16` tensors in `flux-2-klein-4b`.
   - **`Q8_0` (8-bit):** Used in `mmproj-*`, `Qwen3-ASR-0.6B`, `qwen3-embedding-0.6b`, and `flux-2-klein-4b-Q8_0`. Near-lossless quality; ~2x size of Q4.
   - **`Q4_K_M` / `Q4_K_S` (4-bit K-quants):** Mixed-precision blocks (`Q4_K` + `Q6_K`/`Q5_K` on sensitive attention/output tensors). Best size-to-quality trade-off for `16 GB` CPU hosts.
   - **`Q3_K_M` (3-bit K-quant):** Used in `Qwen3-1.7B-Q3_K_M` and `Qwen2.5-Coder-1.5B-Q3_K_M`; saves ~15–20% RAM over Q4_K_M at higher perplexity/syntax-error risk.
   - **`Q4_0`:** Legacy 4-bit block quant used in `flux-2-klein-4b-q4_0`.
2. **Paired Quantization Comparison Candidates (For Future Live Benchmarking):**
   - `Qwen3-1.7B`: `Q3_K_M` (`1.00 GiB`) vs `Q4_K_M` (`1.19 GiB`)
   - `Qwen3-4B`: `Q4_K_S` (`2.22 GiB`, Unsloth) vs `Q4_K_M` (`2.33 GiB`, AWQ-named base)
   - `FLUX.2-klein-4B`: `Q4_0` (`2.10 GiB`) vs `Q8_0` (`4.01 GiB`) — static comparison only on current hardware.

# Stage 03 — Benchmark Methodology

**Status:** Reproducible protocol defined; **awaiting separate authorization to download and run portable `llama.cpp` (`b13024`, pre-release)**.

1. **Pre-Run RAM Admission & Safety Floor:**
   - Maintain **`>= 2,000 MB` free physical RAM** at all times (abort immediately if approached).
   - Required free RAM before launch: `0.6B >= 3.5 GiB`, `1.5B–1.7B >= 4.5 GiB`, `3B >= 5.8 GiB`, **`4B >= 6.5 GiB` (`6,656 MiB`)**.
2. **Throughput & Context-Depth Benchmarking (`llama-bench`):**
   - Verified against `llama.cpp` `b13024` `tools/llama-bench/README.md`: `llama-bench` uses **`-d` (`--n-depth`)** to prefill KV cache context depth (it does **not** use `-c`).
   - **Baseline (`d=0`):** `.\llama-bench.exe -m "<MODEL>" -p 512 -n 128 -d 0 -t 2,4 -ngl 0 -r 3 -o json` (effective context: `512` for `pp`, `128` for `tg`).
   - **Context-Depth (`d=2048`, and `d=4096` for `<=1.7B` if RAM allows):** `.\llama-bench.exe -m "<MODEL>" -p 512 -n 128 -d 2048 -t 2 -ngl 0 -r 3 -o json` (effective context: `2,560` for `pp`, `2,176` for `tg`).
3. **Quality / Instruction Evaluation (`llama-cli -c`):**
   - `.\llama-cli.exe -m "<MODEL>" -c 2048 -t 2 -ngl 0 --temp 0 -n 256 --no-display-prompt -f "<PROMPT_FILE>"` (and `-c 4096` where RAM permits).
4. **Sequential Single-Model Rule:** One model per run; verify process exit and free RAM recovery before next run.

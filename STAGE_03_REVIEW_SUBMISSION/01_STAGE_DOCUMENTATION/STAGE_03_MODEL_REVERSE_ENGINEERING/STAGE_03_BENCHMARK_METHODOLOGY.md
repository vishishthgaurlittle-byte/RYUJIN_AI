# Stage 03 — Benchmark Methodology

**Status:** Reproducible benchmark protocol defined; **awaiting separate authorization to install portable `llama.cpp` (`llama-bench` / `llama-cli`)**.

1. **Controlled Parameters (Fair Comparison):**
   - Threads: `-t 2` (physical cores) and `-t 4` (SMT) tested identically across all models.
   - Context: `-c 2048` (baseline) and `-c 4096` (extended); `-ngl 0` (CPU-only).
   - Sampling: Greedy (`--temp 0`) for reproducible accuracy; identical prompt suite per domain.
   - Sequential Isolation: Only **one** model loaded per run; verify free RAM `>= 4,000 MB` before launch and `<= 2,000 MB` floor never breached.
2. **Metrics to Capture (When Authorized):**
   - Cold-start load time (ms), peak process working-set / private bytes (MiB), prompt-processing `pp512` (tok/s), generation `tg128` (tok/s), CPU %, and clean exit/cancellation.
3. **Standardized Prompt Suite:** General instruction/summarization, 3-step logic/planning, Python debugging, arithmetic/algebra, and strict JSON tool-call selection.

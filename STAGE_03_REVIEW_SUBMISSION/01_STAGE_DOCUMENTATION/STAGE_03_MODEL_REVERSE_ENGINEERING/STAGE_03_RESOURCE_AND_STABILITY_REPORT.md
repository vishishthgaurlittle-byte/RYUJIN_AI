# Stage 03 — Resource and Stability Report

**Observed Host RAM Before Stage 3:** `7,509 MB` (`7.33 GiB`) free out of `16,260 MB` (`15.88 GiB`) total.

1. **Memory Safety Threshold:** Maintain `>= 2,000 MB` free RAM at all times (`~5.3 GiB` maximum safe budget for any single model + KV cache + runtime overhead when idle RAM is `7.33 GiB`).
2. **Stability Findings (Static):**
   - `0.6B`–`1.7B` Qwen2.5/Qwen3 models (`0.37–1.19 GiB` weights + `112–448 MiB` KV@4K) fit well inside the `5.3 GiB` ceiling.
   - `3B`–`4B` models (`1.96–2.58 GiB` weights + `144–576 MiB` KV@4K) approach `3–4 GiB` total RSS and **must** run sequentially with `ctx <= 4096`.
   - `32K+` context windows on Qwen3 (`3.5–4.5 GiB` KV), Phi-4-mini (`4.0–16.0 GiB` KV), or SmolLM2 (`6.0 GiB` KV@32K) will exhaust free RAM and trigger severe Windows pagefile thrashing.
   - No stress tests or inference runs were executed in Stage 3 (awaiting runtime approval).

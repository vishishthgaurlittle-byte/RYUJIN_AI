# Stage 03 — Resource and Stability Report

**Observed Host RAM Before Stage 3:** `7,509 MB` (`7.33 GiB`) free out of `16,260 MB` (`15.88 GiB`) total.

1. **Mandatory Free-RAM Safety Floor:** **Always maintain `>= 2,000 MB` (`~1.95 GiB`) free physical RAM.** Abort any benchmark immediately if free RAM approaches `2,000 MB`.
2. **Pre-Run RAM Admission Thresholds (Consistent Across All Stage 3 Plans):**
   - **0.6B class** (`~0.8–1.2 GiB` est. peak RSS): Require **`>= 3.5 GiB`** free RAM before launch.
   - **1.5B–1.7B class** (`~1.3–2.5 GiB` est. peak RSS): Require **`>= 4.5 GiB`** free RAM before launch.
   - **3B class** (`~2.6–3.6 GiB` est. peak RSS): Require **`>= 5.8 GiB`** free RAM before launch.
   - **4B class (`Qwen3-4B-Q4_K_M`, `~3.2–4.4 GiB` est. peak RSS):** Require **`>= 6.5 GiB` (`6,656 MiB`)** free RAM before launch (ensures `6.5 - 4.4 = 2.1 GiB > 2,000 MB` safety floor).
3. **Stability Rules:** Sequential single-model execution only; `c <= 4096` (or `c = 2048` for 3B–4B); no long stress tests; zero live runs executed in Stage 3.

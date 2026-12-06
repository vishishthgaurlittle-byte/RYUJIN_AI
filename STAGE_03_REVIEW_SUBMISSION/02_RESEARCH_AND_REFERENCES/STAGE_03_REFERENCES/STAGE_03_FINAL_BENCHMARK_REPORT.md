# RYUJIN — Stage 03 Final Benchmark Report

**Project:** RYUJIN_AI | **Stage:** 03 (`NOT ACCEPTED — READY FOR FINAL USER ACCEPTANCE REVIEW`)  
**Runtime:** `ggml-org/llama.cpp` `b13024` (`1.1.1-dev`, commit `2ed8d0971`, pre-release), `llama-b13024-bin-win-cpu-x64.zip` (`25,631,335` bytes, SHA-256 `d081e58e8c7428774e6bb512cc0c68f35bb274c145e49186369edb1ddba7364a`), CPU backend `ggml-cpu-haswell.dll`, `-ngl 0`.  
**Host:** Windows 10 Home Build 19045, Intel Core i3-6100T (2C/4T @ 3.20 GHz), Intel HD 530 (0 GB VRAM), 16 GB DDR4-2133 RAM.

---

## 1. Live Throughput Results (`llama-bench`: **TESTED**)

*All `-d 0` tests and `<=1.7B` `-d 2048` tests used `3` repetitions (`-p 128 -n 32`). `>=3B` `-d 2048` and `d=4096` tests used `1` repetition. Mean, median, and `[min, max]` range are reported from `stage3_live_benchmark_results.json`.*

| Model | `pp128` t=2 Mean / Med `[Range]` | `pp128` t=4 Mean / Med `[Range]` | `tg32` t=2 Mean / Med `[Range]` | `tg32` t=4 Mean / Med `[Range]` | `tg32` @ `d=2048` t=4 | `tg32` @ `d=4096` t=4 | Cold Start (s) | Peak WS (MB) | Min Free RAM (MB) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `qwen3-0.6b-q4_k_m` | 31.42 / 25.15 `[20.86, 48.27]` | 40.70 / 43.61 `[32.48, 46.02]` | 11.36 / **13.58** `[6.86, 13.63]` | 9.92 / 12.52 `[4.68, 12.58]` | 2.13 / 1.72 `[1.62, 3.05]` | 0.93 *(1 rep)* | 12.91 | 1,621.90 | 5,018.11 |
| `qwen2.5-1.5b-instruct-q4_k_m` | 11.71 / 10.89 `[8.87, 15.36]` | 14.81 / 15.23 `[12.65, 16.55]` | 3.08 / **2.87** `[2.77, 3.59]` | 3.05 / 2.56 `[2.21, 4.38]` | 2.40 / **2.41** `[2.19, 2.60]` | **2.18** *(1 rep)* | 7.55 | 1,925.84 | 4,437.96 |
| `Qwen3-1.7B-Q4_K_M` | 14.09 / 14.92 `[11.80, 15.55]` | 13.55 / 13.76 `[11.01, 15.89]` | 4.18 / **4.23** `[2.75, 5.58]` | 3.38 / 3.30 `[2.78, 4.07]` | 1.65 / 1.71 `[1.37, 1.86]` | — | 9.66 | 2,314.69 | 4,245.14 |
| `SmolLM2-1.7B-Instruct-Q4_K_M` | 13.22 / 13.75 `[11.50, 14.41]` | 12.65 / 12.91 `[11.21, 13.84]` | 3.23 / **3.24** `[2.49, 3.96]` | 2.89 / 2.76 `[2.67, 3.24]` | 1.29 / 1.25 `[1.21, 1.41]` | — | 5.96 | 2,642.41 | 4,037.35 |
| `Qwen2.5-Coder-1.5B-Q3_K_M` | 16.84 / 16.37 `[16.11, 18.02]` | 24.48 / 24.72 `[23.99, 24.74]` | 5.90 / **6.23** `[4.97, 6.50]` | 3.98 / 3.70 `[2.26, 6.00]` | 2.83 / **2.91** `[2.59, 2.99]` | — | 6.56 | 1,286.41 | 5,561.99 |
| `Qwen2.5-Math-1.5B-Instruct-Q4_K_M` | 14.64 / 15.44 `[10.67, 17.82]` | 15.10 / 15.89 `[12.35, 17.07]` | 3.71 / 3.47 `[3.32, 4.35]` | 3.80 / **4.04** `[2.87, 4.48]` | 2.61 / 2.08 `[2.04, 3.70]` | — | 14.36 | 1,797.05 | 5,059.37 |
| `qwen2.5-coder-3b-instruct-q4_k_m (1)` | 7.95 / 7.15 `[7.09, 9.60]` | 10.14 / 10.26 `[9.52, 10.62]` | 2.51 / 2.63 `[1.83, 3.05]` | 2.50 / **2.70** `[2.07, 2.73]` | 1.59 *(1 rep)* | — | 22.64 | 3,421.56 | 3,892.48 |
| `phi-4-mini-instruct-q4_k_m` | 6.54 / 6.08 `[5.89, 7.65]` | 7.56 / 7.20 `[6.78, 8.69]` | 1.80 / 1.79 `[1.74, 1.86]` | 1.84 / **1.86** `[1.53, 2.13]` | 0.86 *(1 rep)* | — | 32.53 | 4,318.94 | 3,300.46 |
| `Qwen3-4B-Q4_K_M` | 5.32 / 5.29 `[5.14, 5.54]` | 6.44 / 6.47 `[5.66, 7.20]` | 1.94 / **1.88** `[1.45, 2.47]` | 1.51 / 1.49 `[1.38, 1.66]` | 0.67 *(1 rep)* | — | 26.00 | 4,828.80 | 2,704.66 |

**Interpretation (`AUD-S3-019`):**
- **Observed Thread Scaling:** On this 2-core / 4-thread i3-6100T, `-t 4` improved mean `pp128` on 7 of 9 models, whereas `-t 2` equaled or outperformed `-t 4` on mean `tg32` for 7 of 9 models.
- **Hypothesis (Not Directly Measured):** DDR4-2133 memory-bandwidth saturation combined with HyperThreading synchronization overhead is a *likely explanation* for `-t 2` beating `-t 4` on `tg32`; direct hardware memory-bandwidth performance counters were **not** recorded.

---

## 2. Quality Evaluation (`HEURISTIC_SCREENING` vs. `v2.0` / `v3.0` Post-Log Re-Evaluation)

**Important Classifications (`AUD-S3-018`, `AUD-S3-021`, `AUD-S3-022`, `AUD-S3-023`):**
- Historical `stage3_quality_evaluation_results.json`: **`HEURISTIC_SCREENING — NOT A VALIDATED QUALITY RANKING`**.
- Post-log `v2.0` / `v3.0` datasets (`stage3_quality_reevaluation_v2.json` & `stage3_quality_reevaluation_v3.json`): **`LIMITED POST-LOG STRUCTURAL AND RULE-BASED EVALUATION — NOT A VALIDATED QUALITY BENCHMARK`** (no overall model score or ranking is computed).
- **Per-Dimension Classifications & Limitations (`AUD-S3-021`, `AUD-S3-022`, `AUD-S3-023`):**
  - `Q-GEN-01`: **`LIMITED REQUIREMENT-KEYWORD SCREEN — NOT SEMANTICALLY VALIDATED`**.
  - `Q-RSN-01`: Rule-based final-answer check requiring Carol to be identified as shortest (not merely mentioned in `<think>`).
  - `Q-MTH-01`: **`LIMITED EXACT-ANSWER CHECK — NOT A GENERAL MATHEMATICAL EVALUATOR`** (regex `\b36\b` only).
  - `Q-COD-01`: **`LOCAL_SUBPROCESS_TEST_PASS — NOT SANDBOX-VERIFIED`** (`AUD-S3-021`, High): `eval_code_in_sandbox()` in `re_evaluate_stage3_quality.py` ran generated Python in a normal local Windows subprocess with a 5s timeout and **no** OS/filesystem/network/privilege isolation (`v3.0` did not re-execute any generated code).
  - `Q-TOL-01`: **`STRUCTURED OUTPUT GENERATION TESTED — LIVE TOOL EXECUTION NOT TESTED`**.
  - `Q-LNG-01`: Script/repetition screen only; non-repetitive Hindi/Hinglish outputs remain **`NOT_VALIDATED_SEMANTIC`**.
  - **Token Counts (`AUD-S3-023`):** `llama-cli b13024` logs print `[ Prompt: X t/s | Generation: Y t/s ]` without token counts (`gen_tokens = TOKEN_COUNT_UNAVAILABLE`), so truncation is classified as **`UNCLOSED_THINKING_TRUNCATION`** where unclosed `[Start thinking]` is directly observed in the log.

| Model | Hist. Heuristic | `Q-GEN-01` | `Q-RSN-01` | `Q-MTH-01` | `Q-COD-01` (`v3` Non-Sandboxed) | `Q-TOL-01` (Strict Raw JSON) | `Q-LNG-01` |
|---|---:|---|---|---|---|---|---|
| `qwen3-0.6b-q4_k_m` | `8/12` | PASS | `UNCLOSED_THINKING_TRUNCATION` | `UNCLOSED_THINKING_TRUNCATION` | `UNCLOSED_THINKING_TRUNCATION` | **PASS_STRICT_RAW_JSON** | `UNCLOSED_THINKING_TRUNCATION` |
| `Qwen3-0.6B-tools-Q4_K_M` | `4/4` | PASS | — | — | — | `FAIL_FENCED_OR_PROSE` | — |
| `qwen2.5-1.5b-instruct-q4_k_m` | `10/12` | PASS | PASS | FAIL | FAIL | `FAIL_FENCED_OR_PROSE` | `NOT_VALIDATED_SEMANTIC` |
| `Qwen3-1.7B-Q4_K_M` | `6/12` | `UNCLOSED_THINKING_TRUNCATION` | `UNCLOSED_THINKING_TRUNCATION` | `UNCLOSED_THINKING_TRUNCATION` | `UNCLOSED_THINKING_TRUNCATION` | `FAIL_MALFORMED` | `UNCLOSED_THINKING_TRUNCATION` |
| `SmolLM2-1.7B-Instruct-Q4_K_M` | `9/12` | PASS | PASS | FAIL | **`LOCAL_SUBPROCESS_TEST_PASS — NOT SANDBOX-VERIFIED`** | **PASS_STRICT_RAW_JSON** | `NOT_VALIDATED_SEMANTIC` |
| `Qwen2.5-Coder-1.5B-Q3_K_M` | `8/12` | FAIL | PASS | FAIL | FAIL | `FAIL_FENCED_OR_PROSE` | `FAIL_NO_DEVANAGARI` |
| `Qwen2.5-Math-1.5B-Instruct-Q4_K_M` | `5/12` | FAIL | PASS | FAIL | FAIL | `FAIL_MALFORMED` | `FAIL_NO_DEVANAGARI` |
| `qwen2.5-coder-3b-instruct-q4_k_m (1)` | `9/12` | PASS | PASS | FAIL | **`LOCAL_SUBPROCESS_TEST_PASS — NOT SANDBOX-VERIFIED`** | `FAIL_FENCED_OR_PROSE` | `FAIL_REPETITION` |
| `phi-4-mini-instruct-q4_k_m` | `10/12` | PASS | PASS | FAIL | FAIL | `FAIL_FENCED_OR_PROSE` | `NOT_VALIDATED_SEMANTIC` |
| `Qwen3-4B-Q4_K_M` | `5/12` | `UNCLOSED_THINKING_TRUNCATION` | `UNCLOSED_THINKING_TRUNCATION` | `UNCLOSED_THINKING_TRUNCATION` | `UNCLOSED_THINKING_TRUNCATION` | `UNCLOSED_THINKING_TRUNCATION` | `UNCLOSED_THINKING_TRUNCATION` |

*Note: Unclosed `[Start thinking]` truncation does **not** prove inability to solve those tasks if given a larger token budget.*

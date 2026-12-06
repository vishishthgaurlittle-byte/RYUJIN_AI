# RYUJIN — Stage 03 Final Benchmark Report

**Project:** RYUJIN_AI | **Stage:** 03 (`NOT ACCEPTED — READY FOR FINAL USER ACCEPTANCE REVIEW`)  
**Runtime:** `ggml-org/llama.cpp` `b13024` (`1.1.1-dev`, commit `2ed8d0971`, pre-release), `llama-b13024-bin-win-cpu-x64.zip` (`25,631,335` bytes, SHA-256 `d081e58e8c7428774e6bb512cc0c68f35bb274c145e49186369edb1ddba7364a`), CPU backend `ggml-cpu-haswell.dll`, `-ngl 0`.  
**Host:** Windows 10 Home Build 19045, Intel Core i3-6100T (2C/4T @ 3.20 GHz), Intel HD 530 (0 GB VRAM), 16 GB DDR4-2133 RAM.

---

## 1. Live Throughput Results (`llama-bench`, `-p 128 -n 32`, `3` reps at `-d 0` & `<=1.7B` `-d 2048`)

| Model | `pp128` t=2 (t/s) | `pp128` t=4 (t/s) | `tg32` t=2 (t/s) | `tg32` t=4 (t/s) | `tg32` @ `d=2048` t=4 | `tg32` @ `d=4096` t=4 | Cold Start (s) | Peak WS (MB) | Min Free RAM (MB) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `qwen3-0.6b-q4_k_m` | 31.42 | 40.70 | **11.36** | 9.92 | 2.13 | 0.93 | 12.91 | 1,621.90 | 5,018.11 |
| `qwen2.5-1.5b-instruct-q4_k_m` | 11.71 | 14.81 | **3.08** | 3.05 | **2.40** | **2.18** | 7.55 | 1,925.84 | 4,437.96 |
| `Qwen3-1.7B-Q4_K_M` | 14.09 | 13.55 | **4.18** | 3.38 | 1.65 | — | 9.66 | 2,314.69 | 4,245.14 |
| `SmolLM2-1.7B-Instruct-Q4_K_M` | 13.22 | 12.65 | **3.23** | 2.89 | 1.29 | — | 5.96 | 2,642.41 | 4,037.35 |
| `Qwen2.5-Coder-1.5B-Q3_K_M` | 16.84 | 24.48 | **5.90** | 3.98 | 2.83 | — | 6.56 | 1,286.41 | 5,561.99 |
| `Qwen2.5-Math-1.5B-Instruct-Q4_K_M` | 14.64 | 15.10 | 3.71 | **3.80** | 2.61 | — | 14.36 | 1,797.05 | 5,059.37 |
| `qwen2.5-coder-3b-instruct-q4_k_m (1)` | 7.95 | 10.14 | **2.51** | 2.50 | 1.59 | — | 22.64 | 3,421.56 | 3,892.48 |
| `phi-4-mini-instruct-q4_k_m` | 6.54 | 7.56 | 1.80 | **1.84** | 0.86 | — | 32.53 | 4,318.94 | 3,300.46 |
| `Qwen3-4B-Q4_K_M` | 5.32 | 6.44 | **1.94** | 1.51 | 0.67 | — | 26.00 | 4,828.80 | 2,704.66 |

**Key Empirical Findings:**
1. **`-t 2` vs `-t 4`:** Prompt processing (`pp128`) generally scales with `-t 4`, whereas token generation (`tg32`) is **DDR4-2133 memory-bandwidth-bound** — `-t 2` matched or beat `-t 4` on 7 of 9 models (`11.36` vs `9.92` on `Qwen3-0.6B`; `5.90` vs `3.98` on `Qwen2.5-Coder-1.5B`).
2. **KV-Cache Context Scaling:** `Qwen2.5-1.5B` (`2` KV heads) retained **`2.40 t/s` at `d=2048`** and **`2.18 t/s` at `d=4096`**, outperforming `Qwen3-0.6B` (`8` KV heads: `2.13` → `0.93 t/s`) and `SmolLM2-1.7B` (`32` KV heads: `1.29 t/s` at `d=2048`).
3. **Safety Floor:** All 9 models stayed safely above the `2,000 MB` free RAM floor (lowest observed: `2,704.66 MB` during `Qwen3-4B-Q4_K_M`).

---

## 2. Deterministic Quality Evaluation (`llama-cli -st --temp 0 --seed 42 -n 160`)

| Model | Total | `Q-GEN-01` | `Q-RSN-01` | `Q-MTH-01` | `Q-COD-01` | `Q-TOL-01` | `Q-LNG-01` | Notes |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| `qwen2.5-1.5b-instruct-q4_k_m` | **10 / 12** | 2 | 2 | 0 | 2 | 2 | 2 | Clean JSON tool call, code, Hindi/Hinglish |
| `phi-4-mini-instruct-q4_k_m` | **10 / 12** | 2 | 2 | 0 | 2 | 2 | 2 | Strongest overall 3.8B-class quality |
| `SmolLM2-1.7B-Instruct-Q4_K_M` | **9 / 12** | 2 | 2 | 0 | 2 | 2 | 1 | Weak Devanagari Hindi |
| `qwen2.5-coder-3b-instruct-q4_k_m (1)` | **9 / 12** | 2 | 2 | 0 | 2 | 2 | 1 | Clean Python & JSON |
| `qwen3-0.6b-q4_k_m` | **8 / 12** | 2 | 2 | 0 | 0 | 2 | 2 | `<think>` consumed `160`-token cap on coding/math |
| `Qwen2.5-Coder-1.5B-Q3_K_M` | **8 / 12** | 1 | 2 | 0 | 2 | 2 | 1 | Strong Python & JSON |
| `Qwen3-1.7B-Q4_K_M` | **6 / 12** | 2 | 2 | 0 | 0 | 0 | 2 | `<think>` consumed `160`-token cap before final output |
| `Qwen2.5-Math-1.5B-Instruct-Q4_K_M` | **5 / 12** | 1 | 2 | 0 | 1 | 0 | 1 | Missed combinatorics exact `36` within `160` tokens |
| `Qwen3-4B-Q4_K_M` | **5 / 12** | 1 | 2 | 0 | 0 | 0 | 2 | `<think>` consumed `160`-token cap before final output |
| `Qwen3-0.6B-tools-Q4_K_M` | **4 / 4** | 2 | — | — | — | 2 | — | Valid JSON on `Q-TOL-01`; provenance `UNVERIFIED` |

*Note: All Qwen3 models emitted `<think>...</think>` blocks by default, which exhausted the `160`-token cap on multi-step `Q-MTH-01` and `Q-COD-01` prompts. `Q-MTH-01` (`C(4,2)*C(6,1)=36`) also failed strict `36` matching across other models within `160` tokens.*

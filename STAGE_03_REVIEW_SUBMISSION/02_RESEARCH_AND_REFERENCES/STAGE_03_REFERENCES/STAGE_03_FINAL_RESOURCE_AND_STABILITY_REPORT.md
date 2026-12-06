# RYUJIN — Stage 03 Final Resource and Stability Report

**Hardware Baseline:** Windows 10 Build 19045, Intel i3-6100T (2C/4T @ 3.20 GHz), Intel HD 530 (0 GB VRAM), 16 GB DDR4-2133 RAM.  
**Safety Floor:** `>= 2,000 MB` free physical RAM.

## 1. Measured Memory & Stability Summary (`llama-bench` & `llama-completion`)

*Note: Continuous `0.2s` `GlobalMemoryStatusEx` polling was enforced during `run_stage3_benchmarks.py` (`llama-bench` & `llama-completion`). Specialist runs (`run_stage3_specialists.py`) used **pre-run RAM admission gates only** and did **not** continuously poll the `2,000 MB` floor (`AUD-S3-020`).*

| Model | GGUF File (GiB) | Pre-Run Free RAM (GiB) | Gate (GiB) | Measured Peak WS (MB) | Min Free RAM (MB) | Crashes / Aborts |
|---|---:|---:|---:|---:|---:|---|
| `qwen3-0.6b-q4_k_m` | 0.45 | 6.41 | 3.5 | 1,621.90 | 5,018.11 | 0 |
| `qwen2.5-1.5b-instruct-q4_k_m` | 1.04 | 6.48 | 4.5 | 1,925.84 | 4,437.96 | 0 |
| `Qwen3-1.7B-Q4_K_M` | 1.19 | 6.19 | 4.5 | 2,314.69 | 4,245.14 | 0 |
| `SmolLM2-1.7B-Instruct-Q4_K_M` | 0.98 | 6.40 | 4.5 | 2,642.41 | 4,037.35 | 0 |
| `Qwen2.5-Coder-1.5B-Q3_K_M` | 0.77 | 6.55 | 4.5 | 1,286.41 | 5,561.99 | 0 |
| `Qwen2.5-Math-1.5B-Instruct-Q4_K_M` | 0.92 | 6.71 | 4.5 | 1,797.05 | 5,059.37 | 0 |
| `qwen2.5-coder-3b-instruct-q4_k_m (1)` | 1.96 | 6.89 | 5.8 | 3,421.56 | 3,892.48 | 0 |
| `phi-4-mini-instruct-q4_k_m` | 2.32 | 7.04 | 5.8 | 4,318.94 | 3,300.46 | 0 |
| `Qwen3-4B-Q4_K_M` | 2.33 | 7.25 | 6.5 | **4,828.80** | **2,704.66** | 0 |

## 2. Bottlenecks & Safe Execution Profiles (No Permanent Selection)
1. **Observed Threading Behavior:** `-t 2` matched or beat `-t 4` on mean `tg32` for 7 of 9 models. DDR4-2133 memory-bandwidth saturation + HyperThreading synchronization overhead is classified as a **likely explanation / hypothesis** (direct memory-bandwidth counters were not recorded).
2. **Process Working Set vs. File Size:** Peak working set includes `mmap`/weight buffers + `FP16` default KV cache in `llama-bench` + compute scratchpad, validating the conservative `>= 6.5 GiB` gate for `Qwen3-4B` (`min_free = 2,704.66 MB` vs `2,000 MB` floor).
3. **Safe CPU Profiles:** Sequential loading only; `-ngl 0`; `-c 2048` default (`-c 4096` safe on `Qwen2.5-1.5B`); `-t 2` for interactive generation; `flux-2-klein-4b` remains **`NOT TESTABLE`**.

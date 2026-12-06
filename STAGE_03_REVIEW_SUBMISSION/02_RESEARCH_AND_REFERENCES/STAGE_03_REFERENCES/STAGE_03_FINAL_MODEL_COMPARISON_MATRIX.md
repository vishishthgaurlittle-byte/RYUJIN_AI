# RYUJIN — Stage 03 Final Model Comparison Matrix

*Combines directly observed GGUF metadata (`stage3_arch_kv_analysis.json`), live `llama-bench` measurements (`stage3_live_benchmark_results.json`), deterministic quality scores (`stage3_quality_evaluation_results.json`), tokenizer fertility (`stage3_tokenizer_fertility_results.json`), and specialist tests (`stage3_specialist_evaluation_results.json`).*

| Model | Size (GiB) | Quant | Status | `tg32` Best (t/s) | `d=2048` `tg32` | Peak WS (MB) | Quality | `HI_DEV` Tokens | Safe CPU Profile |
|---|---:|---|---|---:|---:|---:|---:|---:|---|
| `qwen3-0.6b-q4_k_m` | 0.45 | Q4_K_M | **TESTED** | 11.36 (t=2) | 2.13 | 1,621.90 | 8/12 | 91 | `-t 2 -c 2048` |
| `Qwen3-0.6B-tools-Q4_K_M` | 0.37 | Q4_K_M | **TESTED (Qual)** | — | — | — | 4/4 (GEN/TOL) | 91 | `UNVERIFIED` provenance |
| `qwen2.5-1.5b-instruct-q4_k_m` | 1.04 | Q4_K_M | **TESTED** | 3.08 (t=2) | **2.40** | 1,925.84 | **10/12** | 91 | `-t 2 -c 2048–4096` |
| `Qwen2.5-Coder-1.5B-Q3_K_M` | 0.77 | Q3_K_M | **TESTED** | 5.90 (t=2) | 2.83 | 1,286.41 | 8/12 | 91 | `-t 2 -c 2048` |
| `Qwen2.5-Math-1.5B-Q4_K_M` | 0.92 | Q4_K_M | **TESTED** | 3.80 (t=4) | 2.61 | 1,797.05 | 5/12 | 91 | `-t 4 -c 2048` |
| `Qwen3-1.7B-Q4_K_M` | 1.19 | Q4_K_M | **TESTED** | 4.18 (t=2) | 1.65 | 2,314.69 | 6/12 | 91 | `-t 2 -c 2048` |
| `Qwen3-1.7B-Q3_K_M` | 1.00 | Q3_K_M | **TESTED (Tok)** | — | — | — | — | 91 | Superseded by Q4_K_M |
| `SmolLM2-1.7B-Instruct-Q4_K_M` | 0.98 | Q4_K_M | **TESTED** | 3.23 (t=2) | 1.29 | 2,642.41 | 9/12 | 108 | `-t 2 -c 2048` |
| `qwen2.5-coder-3b-instruct` | 1.96 | Q4_K_M | **TESTED** | 2.51 (t=2) | 1.59 | 3,421.56 | 9/12 | 91 | Sequential (`>=5.8 GiB`) |
| `phi-4-mini-instruct-q4_k_m` | 2.32 | Q4_K_M | **TESTED** | 1.84 (t=4) | 0.86 | 4,318.94 | **10/12** | **45** | Sequential (`>=5.8 GiB`) |
| `Qwen3-4B-Q4_K_M` | 2.33 | Q4_K_M | **TESTED** | 1.94 (t=2) | 0.67 | 4,828.80 | 5/12 | 91 | Sequential (`>=6.5 GiB`) |
| `Qwen3-4B-Q4_K_S` | 2.22 | Q4_K_S | **TESTED (Tok)** | — | — | — | — | 91 | Superseded by Q4_K_M |
| `Qwen2.5-VL-3B` + `mmproj` | 2.58 | Q4/Q8 | **TESTED (Vision)** | — | — | — | Pass (PNG) | 91 | `llama-mtmd-cli` seq. |
| `Qwen3-ASR-0.6B` + `mmproj` | 0.95 | Q8_0 | **TESTED (Compat)** | — | — | — | Real WER `NOT TESTED` | 91 | `llama-mtmd-cli --audio` |
| `qwen3-embedding-0.6b-q8_0` | 0.60 | Q8_0 | **TESTED (Embed)** | — | — | — | 1024-d, cos 0.76 vs 0.29 | 91 | `llama-server --embedding` |
| `flux-2-klein-4b-q4_0` / `Q8` | 2.10 / 4.01 | Q4_0 / Q8_0 | **NOT TESTABLE** | — | — | — | — | N/A | Missing VAE/TE & GPU |

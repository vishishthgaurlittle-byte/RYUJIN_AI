# RYUJIN — Stage 03 Final Model Comparison Matrix

*Status labels strictly distinguish: Live Throughput (`TESTED`), Quality (`HEURISTIC_SCREENING` + `v2.0`/`v3.0` `LIMITED POST-LOG STRUCTURAL AND RULE-BASED EVALUATION — NOT A VALIDATED QUALITY BENCHMARK`; `Q-COD-01` passes are `LOCAL_SUBPROCESS_TEST_PASS — NOT SANDBOX-VERIFIED`), Tokenizer Fertility (`TESTED`, corrected `HI_DEV` tokens/word), Embeddings (`MINIMAL SMOKE TEST`), Vision (`SYNTHETIC IMAGE SMOKE TEST`), ASR (`AUDIO-PATH COMPATIBILITY ONLY; REAL SPEECH WER NOT TESTED`), Tool Calling (`STRUCTURED OUTPUT GENERATION ONLY; LIVE EXECUTION NOT TESTED`), and FLUX (`NOT TESTABLE`).*

| Model | Size (GiB) | Quant | Throughput Status | `tg32` Best Mean / Med (t/s) | `d=2048` `tg32` | Peak WS (MB) | Quality (`v2.0` Re-Eval Summary) | `HI_DEV` Tok (`Tok/Word`) | Specialist / Notes |
|---|---:|---|---|---:|---:|---:|---|---:|---|
| `qwen3-0.6b-q4_k_m` | 0.45 | Q4_K_M | **TESTED** | 11.36 / 13.58 (t=2) | 2.13 | 1,621.90 | 2 PASS (`GEN`, `TOL` strict), 4 `UNCLOSED_THINKING_TRUNCATION` | 91 (4.55) | `-t 2 -c 2048` |
| `Qwen3-0.6B-tools-Q4_K_M` | 0.37 | Q4_K_M | **NOT TESTED** (`llama-bench`) | — | — | — | `GEN` PASS, `TOL` `FAIL_FENCED_OR_PROSE` | 91 (4.55) | `UNVERIFIED` provenance |
| `qwen2.5-1.5b-instruct-q4_k_m` | 1.04 | Q4_K_M | **TESTED** | 3.08 / 2.87 (t=2) | **2.40** | 1,925.84 | 2 PASS (`GEN`, `RSN`), 3 FAIL, 1 `NOT_VALIDATED_SEMANTIC` | 91 (4.55) | `-t 2 -c 2048–4096` |
| `Qwen2.5-Coder-1.5B-Q3_K_M` | 0.77 | Q3_K_M | **TESTED** | 5.90 / 6.23 (t=2) | 2.83 | 1,286.41 | 1 PASS (`RSN`), 5 FAIL | 91 (4.55) | `-t 2 -c 2048` |
| `Qwen2.5-Math-1.5B-Instruct-Q4_K_M` | 0.92 | Q4_K_M | **TESTED** | 3.80 / 4.04 (t=4) | 2.61 | 1,797.05 | 1 PASS (`RSN`), 5 FAIL | 91 (4.55) | `-t 4 -c 2048` |
| `Qwen3-1.7B-Q4_K_M` | 1.19 | Q4_K_M | **TESTED** | 4.18 / 4.23 (t=2) | 1.65 | 2,314.69 | 5 `UNCLOSED_THINKING_TRUNCATION`, 1 `FAIL_MALFORMED` | 91 (4.55) | `-t 2 -c 2048` |
| `Qwen3-1.7B-Q3_K_M` | 1.00 | Q3_K_M | **NOT TESTED** (`llama-bench`) | — | — | — | — | 91 (4.55) | Tokenizer tested only |
| `SmolLM2-1.7B-Instruct-Q4_K_M` | 0.98 | Q4_K_M | **TESTED** | 3.23 / 3.24 (t=2) | 1.29 | 2,642.41 | 3 PASS (`GEN`, `RSN`, `TOL` strict), 1 `LOCAL_SUBPROCESS_TEST_PASS — NOT SANDBOX-VERIFIED` (`COD`), 1 FAIL, 1 `NOT_VALIDATED_SEMANTIC` | 108 (5.40) | `-t 2 -c 2048` |
| `qwen2.5-coder-3b-instruct` | 1.96 | Q4_K_M | **TESTED** | 2.51 / 2.63 (t=2) | 1.59 | 3,421.56 | 2 PASS (`GEN`, `RSN`), 1 `LOCAL_SUBPROCESS_TEST_PASS — NOT SANDBOX-VERIFIED` (`COD`), 3 FAIL (`LNG` loop) | 91 (4.55) | Sequential (`>=5.8 GiB`) |
| `phi-4-mini-instruct-q4_k_m` | 2.32 | Q4_K_M | **TESTED** | 1.84 / 1.86 (t=4) | 0.86 | 4,318.94 | 2 PASS (`GEN`, `RSN`), 3 FAIL, 1 `NOT_VALIDATED_SEMANTIC` | **45 (2.25)** | Sequential (`>=5.8 GiB`) |
| `Qwen3-4B-Q4_K_M` | 2.33 | Q4_K_M | **TESTED** | 1.94 / 1.88 (t=2) | 0.67 | 4,828.80 | 6 `UNCLOSED_THINKING_TRUNCATION` | 91 (4.55) | Sequential (`>=6.5 GiB`) |
| `Qwen3-4B-Q4_K_S` | 2.22 | Q4_K_S | **NOT TESTED** (`llama-bench`) | — | — | — | — | 91 (4.55) | Tokenizer tested only |
| `Qwen2.5-VL-3B` + `mmproj` | 2.58 | Q4/Q8 | **SYNTHETIC IMAGE SMOKE TEST** | — | — | — | Synthetic 64x64 red-square PNG passed (`60.19s`) | 91 (4.55) | `llama-mtmd-cli` seq. |
| `Qwen3-ASR-0.6B` + `mmproj` | 0.95 | Q8_0 | **AUDIO-PATH COMPATIBILITY ONLY** | — | — | — | 0.5s synthetic silence (`silence_1s.wav`); **WER `NOT TESTED`** | 91 (4.55) | `505 ms` audio encode |
| `qwen3-embedding-0.6b-q8_0` | 0.60 | Q8_0 | **MINIMAL SMOKE TEST** | — | — | — | 1024-d, L2 `1.0`, cos `0.7569` vs `0.2863` (2 pairs) | 91 (4.55) | `llama-server --embedding` |
| `flux-2-klein-4b-q4_0` / `Q8` | 2.10 / 4.01 | Q4_0 / Q8_0 | **NOT TESTABLE** | — | — | — | — | N/A | Missing VAE/TE & GPU |

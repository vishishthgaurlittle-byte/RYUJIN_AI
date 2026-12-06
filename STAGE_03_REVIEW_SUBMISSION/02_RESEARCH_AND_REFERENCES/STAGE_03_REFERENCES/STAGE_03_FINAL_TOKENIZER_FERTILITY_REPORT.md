# RYUJIN — Stage 03 Final Tokenizer Fertility Report

**Status:** **TESTED** *(Arithmetic corrected per `AUD-S3-017` to match `stage3_tokenizer_fertility_results.json` & `run_stage3_tokenizer_fertility.py`)*  
**Source Evidence:** `stage3_tokenizer_fertility_results.json`, `stage3_tokenizer_fertility_results.csv`  
**Tooling:** `llama-tokenize.exe` (`llama.cpp b13024`, `--ids`) across all **15** text/multimodal/embedding GGUF tokenizers.

## 1. Fixed 4-Probe Semantic Set (`v1.0`)

*Note: `word_count` is measured strictly as Python whitespace-separated tokens (`len(text.split())`), not linguistically validated word segmentation.*

| Probe ID | Language | Characters (`len(text)`) | Whitespace-Separated Words (`len(text.split())`) | UTF-8 Bytes |
|---|---|---:|---:|---:|
| `EN` | English | 90 | 15 | 90 |
| `HI_DEV` | Hindi (Devanagari) | 107 | 20 | 247 |
| `HINGLISH` | Hinglish (Latin) | 108 | 19 | 108 |
| `CODEMIX` | Code-Mixed Hinglish + Python | 99 | 16 | 99 |

## 2. Per-Model Tokenizer Fertility Matrix (All 15 GGUFs)

| # | Model File | `EN` Tok (Tok/Word) | `HI_DEV` Tok (Tok/Word, `vs EN`) | `HINGLISH` Tok (Tok/Word, `vs EN`) | `CODEMIX` Tok (Tok/Word, `vs EN`) |
|---:|---|---:|---:|---:|---:|
| 1 | `qwen3-0.6b-q4_k_m.gguf` | 28 (1.867) | 91 (4.550, 3.250x) | 36 (1.895, 1.286x) | 30 (1.875, 1.071x) |
| 2 | `Qwen3-0.6B-tools-Q4_K_M.gguf` | 28 (1.867) | 91 (4.550, 3.250x) | 36 (1.895, 1.286x) | 30 (1.875, 1.071x) |
| 3 | `qwen2.5-1.5b-instruct-q4_k_m.gguf` | 28 (1.867) | 91 (4.550, 3.250x) | 36 (1.895, 1.286x) | 30 (1.875, 1.071x) |
| 4 | `Qwen2.5-Coder-1.5B-Instruct-Q3_K_M.gguf` | 28 (1.867) | 91 (4.550, 3.250x) | 36 (1.895, 1.286x) | 30 (1.875, 1.071x) |
| 5 | `Qwen2.5-Math-1.5B-Instruct-Q4_K_M.gguf` | 28 (1.867) | 91 (4.550, 3.250x) | 36 (1.895, 1.286x) | 30 (1.875, 1.071x) |
| 6 | `Qwen3-1.7B-Q3_K_M.gguf` | 28 (1.867) | 91 (4.550, 3.250x) | 36 (1.895, 1.286x) | 30 (1.875, 1.071x) |
| 7 | `Qwen3-1.7B-Q4_K_M.gguf` | 28 (1.867) | 91 (4.550, 3.250x) | 36 (1.895, 1.286x) | 30 (1.875, 1.071x) |
| 8 | `SmolLM2-1.7B-Instruct-Q4_K_M.gguf` | 29 (1.933) | 108 (5.400, 3.724x) | 41 (2.158, 1.414x) | 31 (1.938, 1.069x) |
| 9 | `qwen2.5-coder-3b-instruct-q4_k_m (1).gguf` | 28 (1.867) | 91 (4.550, 3.250x) | 36 (1.895, 1.286x) | 30 (1.875, 1.071x) |
| 10 | `Qwen2.5-VL-3B-Instruct-Q4_K_M.gguf` | 28 (1.867) | 91 (4.550, 3.250x) | 36 (1.895, 1.286x) | 30 (1.875, 1.071x) |
| 11 | `phi-4-mini-instruct-q4_k_m.gguf` | **24 (1.600)** | **45 (2.250, 1.875x)** | **33 (1.737, 1.375x)** | **27 (1.688, 1.125x)** |
| 12 | `Qwen3-4B-Q4_K_S.gguf` | 28 (1.867) | 91 (4.550, 3.250x) | 36 (1.895, 1.286x) | 30 (1.875, 1.071x) |
| 13 | `Qwen3-4B-Q4_K_M.gguf` | 28 (1.867) | 91 (4.550, 3.250x) | 36 (1.895, 1.286x) | 30 (1.875, 1.071x) |
| 14 | `Qwen3-ASR-0.6B-Q8_0.gguf` | 28 (1.867) | 91 (4.550, 3.250x) | 36 (1.895, 1.286x) | 30 (1.875, 1.071x) |
| 15 | `qwen3-embedding-0.6b-q8_0.gguf` | 28 (1.867) | 91 (4.550, 3.250x) | 36 (1.895, 1.286x) | 30 (1.875, 1.071x) |

## 3. Summary & Caveats
- **Hindi Devanagari Tokens/Word:** `Phi-4-mini` (`45 / 20 = 2.25`), Qwen2.5/Qwen3 (`91 / 20 = 4.55`), `SmolLM2-1.7B` (`108 / 20 = 5.40`).
- **Caveat:** Lower token count reduces KV-cache and prefill cost, but does **not** by itself prove higher linguistic quality (see `Q-LNG-01` semantic limitations).

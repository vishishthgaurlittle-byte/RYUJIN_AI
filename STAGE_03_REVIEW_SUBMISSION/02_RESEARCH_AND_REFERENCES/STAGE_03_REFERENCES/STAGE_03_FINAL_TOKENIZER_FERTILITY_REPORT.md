# RYUJIN — Stage 03 Final Tokenizer Fertility Report

**Source Evidence:** `stage3_tokenizer_fertility_results.json`, `stage3_tokenizer_fertility_results.csv`  
**Tooling:** `llama-tokenize.exe` (`llama.cpp b13024`, `--ids`) across all **15** text/multimodal/embedding GGUF tokenizers.

## 1. Fixed 4-Probe Semantic Set (`v1.0`)
1. `EN` (`92` chars, `15` words): `"Explain why quantizing KV-cache memory from FP16 to Q8_0 saves RAM at 2048 context length."`
2. `HI_DEV` (`95` chars, `18` words, `231` UTF-8 bytes): `"समझाएं कि 2048 कॉन्टेक्स्ट लंबाई पर FP16 से Q8_0 में KV-कैश मेमोरी को क्वांटाइज़ करने से RAM क्यों बचती है।"`
3. `HINGLISH` (`100` chars, `18` words): `"Samjhao ki 2048 context length par FP16 se Q8_0 mein KV-cache memory quantize karne se RAM kaise bachti hai."`
4. `CODEMIX` (`95` chars, `15` words): `"Is \`for i in range(10):\` loop ko optimize karke fast banao aur \`kv_bytes\` calculation explain karo."`

## 2. Measured Tokenizer Fertility Matrix

| Model Family (Tested GGUFs) | Vocab Size | `EN` Tokens | `HI_DEV` Tokens (`vs EN`) | `HINGLISH` Tokens (`vs EN`) | `CODEMIX` Tokens (`vs EN`) | `HI_DEV` Tokens/Word |
|---|---:|---:|---:|---:|---:|---:|
| **Phi-4-mini** (`phi-4-mini-instruct-q4_k_m`) | `200,064` | **24** | **45** (`1.875x`) | **33** (`1.375x`) | **27** (`1.125x`) | **2.50** |
| **Qwen2.5 / Qwen3** (all 13 Qwen GGUFs) | `151,936` / `151,669` | 28 | 91 (`3.250x`) | 36 (`1.286x`) | 30 (`1.071x`) | 5.06 |
| **SmolLM2-1.7B** (`SmolLM2-1.7B-Instruct-Q4_K_M`) | `49,152` | 29 | 108 (`3.724x`) | 41 (`1.414x`) | 31 (`1.069x`) | 6.00 |

## 3. Key Findings
- **Hindi Devanagari Expansion:** `Phi-4-mini` (`200K` vocab) is **2.02x** more token-compact on Devanagari Hindi (`45` tokens) than Qwen2.5/Qwen3 (`91` tokens) and **2.40x** more compact than `SmolLM2-1.7B` (`108` tokens).
- **Hinglish & Code-Mixing:** Hinglish expands token count by `1.29x–1.41x` vs. English across all families; code-mixed Hinglish + Python remains compact (`27–31` tokens).
- **Caveat:** Lower token count reduces KV-cache and prefill cost, but does not by itself guarantee higher answer quality.

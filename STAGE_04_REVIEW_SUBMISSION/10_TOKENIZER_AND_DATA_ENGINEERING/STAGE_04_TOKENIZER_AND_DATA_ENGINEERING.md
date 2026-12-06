# STAGE 04 — Tokenizer and Data Engineering Specification

## 1. Tokenizer Strategy (Informed by Stage 3 Empirical Measurements)
Stage 3 measured exact token counts (`HI_DEV` 107 chars / 20 whitespace words):
- `Phi-4-mini` (`200,064` vocab): **`45` tokens** (`2.25` tok/word)
- `Qwen2.5 / Qwen3` (`151,936` vocab): **`91` tokens** (`4.55` tok/word)
- `SmolLM2-1.7B` (`49,152` vocab): **`108` tokens** (`5.40` tok/word)

**Architectural Trade-off:**
- **Path 1 (Compatible Weight-Init Path):** Keep Qwen2.5 `151,936` BPE tokenizer if initializing from `TIES`-merged `Qwen2.5-1.5B` BF16 Safetensors (preserves embedding & LM-head weights).
- **Path 2 (Hindi-Optimal Fresh/Continued-Pretrain Path):** Adopt a `200K`-class multilingual BPE tokenizer (or extend Qwen tokenizer + re-initialize new embedding rows) for **2x lower Devanagari Hindi KV/prefill cost** — requires full/continued pretraining on external GPU compute.
- **Reserved Special Tokens:** `<|im_start|>`, `<|im_end|>`, `<|tool_call|>`, `<|tool_result|>`, `<|mem_query|>`, `<|mem_ctx|>`, `<|think|>`, `<|/think|>`.

## 2. Dataset Provenance, Cleaning & Anti-Contamination
- Deduplication (MinHash LSH), PII/secret scrubbing, benchmark decontamination (MMLU, GSM8K, HumanEval n-gram exclusion), license verification, and strict train/val/test splits.

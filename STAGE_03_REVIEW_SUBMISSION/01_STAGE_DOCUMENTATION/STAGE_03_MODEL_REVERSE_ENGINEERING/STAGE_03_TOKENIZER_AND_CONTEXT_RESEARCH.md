# Stage 03 — Tokenizer and Context Research

**Source Evidence:** `gguf_forensic_metadata.json` & `stage3_arch_kv_analysis.json`.

1. **Tokenizer Families:**
   - All 15 LLM GGUFs use byte-level BPE (`tokenizer.ggml.model: gpt2`).
   - **Qwen2.5 / Qwen3:** `151,936` vocab (`151,669` in `qwen3-embedding-0.6b`). High multilingual efficiency (strong English/Chinese, reasonable Devanagari/Hindi & Hinglish byte-fallback/subword coverage, though Hinglish code-mixing splits more tokens than English—exact fertility requires Stage 3+ live tokenizer runs).
   - **Phi-4-mini:** `200,064` vocab (`o200k`-style large multilingual vocabulary).
   - **SmolLM2-1.7B:** `49,152` vocab (compact English/code-focused BPE; higher token count on Hindi/Devanagari).
2. **Chat Templates & Tool Formatting:**
   - All 15 text/multimodal LLMs embed `tokenizer.chat_template` (ChatML `<|im_start|>`/`<|im_end|>` for Qwen, `<|user|>`/`<|assistant|>` for Phi-4-mini).
   - `tools` / `<tool_call>` template logic detected in **12** models (`Qwen3-*`, `Qwen2.5-1.5B/Coder/Math`, `Phi-4-mini`, `qwen3-embedding`); absent in `SmolLM2-1.7B`, `Qwen2.5-VL-3B`, and `Qwen3-ASR-0.6B`.
3. **Advertised vs. Practical Context:**
   - Declared max contexts (`131,072` Phi-4-mini, `128,000` Qwen2.5-VL, `40,960` Qwen3, `32,768` Qwen2.5) **cannot** be treated as operational capacity on `16 GB` DDR4-2133 CPU-only hardware due to KV-cache RAM and $O(n^2)$ prefill latency on 2 cores / 4 threads.

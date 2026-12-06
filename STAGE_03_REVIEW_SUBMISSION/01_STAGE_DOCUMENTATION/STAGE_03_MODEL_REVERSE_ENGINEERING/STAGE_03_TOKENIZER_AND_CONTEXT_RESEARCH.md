# Stage 03 — Tokenizer and Context Research

**Source Evidence:** `gguf_forensic_metadata.json`, `stage3_arch_kv_analysis.json`, and official Hugging Face model repositories (retrieved `2026-12-06`).

## 1. Tokenizer Metadata Observed in GGUF

- All 15 text/multimodal LLM GGUFs use byte-level BPE (`tokenizer.ggml.model: gpt2`).
- **Observed Vocabulary Sizes (`tokenizer.ggml.tokens` / embedding dim):**
  - **Qwen2.5 / Qwen3:** `151,936` tokens (`151,669` in `qwen3-embedding-0.6b-q8_0.gguf`).
  - **Phi-4-mini:** `200,064` tokens.
  - **SmolLM2-1.7B:** `49,152` tokens.

## 2. Chat Templates & Tool-Template Count (`AUD-S3-010`)

- All 15 text/multimodal/embedding GGUFs embed `tokenizer.chat_template` (ChatML `<|im_start|>`/`<|im_end|>` for Qwen; `<|user|>`/`<|assistant|>` for Phi-4-mini).
- **Tool-Template String Breakdown (`tools` / `<tool_call>`):**
  - **11 generative tool-template candidates:** `qwen3-0.6b-q4_k_m`, `Qwen3-0.6B-tools-Q4_K_M`, `qwen2.5-1.5b-instruct-q4_k_m`, `Qwen2.5-Coder-1.5B-Instruct-Q3_K_M`, `Qwen2.5-Math-1.5B-Instruct-Q4_K_M`, `Qwen3-1.7B-Q3_K_M`, `Qwen3-1.7B-Q4_K_M`, `qwen2.5-coder-3b-instruct-q4_k_m (1)`, `phi-4-mini-instruct-q4_k_m`, `Qwen3-4B-Q4_K_S`, and `Qwen3-4B-Q4_K_M`.
  - **1 embedding model with tool-related template text:** `qwen3-embedding-0.6b-q8_0.gguf` contains tool-related template text inherited from Qwen3 chat formatting, but it is **not** a generative tool-calling candidate (`is_generative_tool_capable_candidate: false`).
  - **3 generative/multimodal models without tool-template strings:** `SmolLM2-1.7B-Instruct-Q4_K_M`, `Qwen2.5-VL-3B-Instruct-Q4_K_M`, and `Qwen3-ASR-0.6B-Q8_0`.
- **Actual tool-calling performance:** **`NOT TESTED`** (pending runtime approval).

## 3. Multilingual Support & Tokenizer Fertility (`AUD-S3-012`)

- **Directly Observed in GGUF:** Vocabulary sizes (`151,936`, `200,064`, `49,152`) and `gpt2` byte-level BPE model type.
- **Officially Documented Multilingual Support:**
  - Qwen2.5 (`Qwen/Qwen2.5-1.5B-Instruct`) and Qwen3 (`Qwen/Qwen3-0.6B`, `Qwen/Qwen3-1.7B`, `Qwen/Qwen3-4B`) officially document multilingual support across 29+ / 100+ languages including English and Hindi.
  - `microsoft/Phi-4-mini-instruct` officially documents multilingual support using a `200,064`-token vocabulary.
  - `HuggingFaceTB/SmolLM2-1.7B-Instruct` targets primarily English and code with a compact `49,152`-token vocabulary.
- **Token-Efficiency Hypotheses (Unverified):**
  - Larger multilingual vocabularies (`151,936` / `200,064`) are *hypothesized* to achieve lower token-per-word fertility on Hindi (Devanagari) and Hinglish than `49,152`-token `SmolLM2-1.7B`.
  - Code-mixed Hinglish (Romanized Hindi + English) is *hypothesized* to fragment into more subword tokens than pure English across all BPE tokenizers.
- **Measured Tokenizer Fertility:** **`NOT TESTED`**. No live tokenization counts have been executed in Stage 3.

### Reproducible Future Tokenizer Test Specification
When runtime/tokenizer execution is authorized, measure exact token counts (`tokens / words` and `tokens / UTF-8 byte`) across all target GGUFs using the following fixed 4-category probe set (no model weights inference required, `llama-tokenize` or GGUF vocab tokenizer only):
1. **English (Technical):** `"Explain how KV-cache quantization from FP16 to Q8_0 reduces RAM usage at 4096 context."`
2. **Hindi (Devanagari):** `"कृपया बताएं कि सीमित रैम वाले कंप्यूटर पर छोटे भाषा मॉडल कैसे चलाए जा सकते हैं।"`
3. **Hinglish (Romanized Code-Mixed):** `"Bhai, 16GB RAM aur i3-6100T pe Qwen3-4B Q4_K_M slow chalega ya theek?"`
4. **Technical Code-Mixed (Hinglish + Python):** `"Is `for i in range(10):` loop ko optimize karke fast banao aur time complexity batao."`

## 4. Advertised vs. Practical Context

- Declared max contexts (`131,072` Phi-4-mini, `128,000` Qwen2.5-VL, `40,960` Qwen3, `32,768` Qwen2.5) **cannot** be treated as operational capacity on `16 GB` DDR4-2133 CPU-only hardware due to KV-cache RAM and $O(n^2)$ prefill latency on 2 cores / 4 threads.

# RYUJIN — Tokenizer Specification

- **Prototype Tokenizer (M2):** Custom **byte-level BPE** trained via Hugging Face `tokenizers` (`0.23.2`) on our local multilingual (English, Hindi Devanagari, Hinglish, Python/code) training corpus (`vocab_size = 2,048` / `4,096` for local prototype, scalable to `151,936` or `200,064` for target `RYUJIN-Core-1.6B`).
- **Reserved Special Tokens:** `<|pad|>`, `<|bos|>`, `<|eos|>`, `<|im_start|>`, `<|im_end|>`, `<|think|>`, `<|/think|>`, `<|tool_call|>`, `<|tool_result|>`, `<|mem_query|>`, `<|mem_ctx|>`.
- **Reversible Byte-Fallback:** `ByteLevel(add_prefix_space=False)` ensures zero `<unk>` drops on arbitrary Unicode, Devanagari, Hinglish, and source code.

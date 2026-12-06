# Stage 03 — Reasoning and Intelligence Evaluation

**Evaluation Status:** **STATIC ANALYSIS ONLY / LIVE EVALUATION NOT PERFORMED** (No GGUF inference runtime installed on host; installing runtimes requires separate user approval).

1. **Models Scoped for General & Reasoning Evaluation:** `Qwen3-0.6B`, `Qwen3-1.7B` (`Q3_K_M`, `Q4_K_M`), `Qwen3-4B` (`Q4_K_S`, `Q4_K_M`), `qwen2.5-1.5b-instruct`, `Phi-4-mini-instruct`, `SmolLM2-1.7B-Instruct`.
2. **Static Chat-Template Findings:**
   - All 8 models embed `tokenizer.chat_template`; none of the GGUF chat templates hardcode `<think>` tags (`chat_template_has_think: False` in extracted strings, though Qwen3 supports `/think` / `/no_think` soft-switches at prompt level).
3. **Planned Evaluation Dimensions (Pending Authorized Runtime):** Instruction following, factual accuracy, summarization, multi-step planning, uncertainty/abstention, and Hindi/English/Hinglish handling.
4. **Hardware Caution:** `Qwen3-4B` and `Phi-4-mini` (`~2.2–2.3 GiB` weights) are expected to have slow CPU-only token generation on 2C/4T `i3-6100T` and must be tested sequentially with `ctx <= 4096`.

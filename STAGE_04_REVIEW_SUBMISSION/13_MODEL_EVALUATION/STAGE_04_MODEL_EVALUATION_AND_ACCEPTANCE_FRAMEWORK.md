# STAGE 04 — Model Evaluation and Acceptance Framework

Designed to eliminate all Stage 3 heuristic weaknesses (`AUD-S3-018`, `AUD-S3-021`, `AUD-S3-022`, `AUD-S3-023`):
1. **No Combined Single Misleading Score:** Report each capability domain separately (General Language, Reasoning, Math, Coding, Tool Use, Multilingual Hindi/Hinglish, Personality, Vision, ASR, Retrieval, Performance, RAM Stability).
2. **Code Execution Policy:** Never label ordinary local subprocess execution as "sandboxed". Future Stage 05+ code evaluation must use an actual OS-isolated container/VM or static verification.
3. **Exact Token & Thinking Separation:** Always record `n_gen` token counts, separate `<think>` reasoning from final answers, and classify unclosed thinking as `UNCLOSED_THINKING_TRUNCATION`.
4. **Domain-Specific Oracles:** SymPy/exact equivalence for Math; real isolated test suites for Coding; strict JSON Schema + live mock tool-runner for Tool Use; human native-speaker evaluation for Hindi/Hinglish & RYUJIN personality; real speech corpus WER for ASR.

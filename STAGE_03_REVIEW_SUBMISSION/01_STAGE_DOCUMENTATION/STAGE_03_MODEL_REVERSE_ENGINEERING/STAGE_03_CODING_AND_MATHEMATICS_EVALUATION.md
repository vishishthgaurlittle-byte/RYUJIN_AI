# Stage 03 — Coding and Mathematics Evaluation

**Evaluation Status:** **STATIC ANALYSIS ONLY / LIVE EVALUATION NOT PERFORMED** (No GGUF inference runtime installed on host).

1. **Coding Specialists:**
   - `Qwen2.5-Coder-1.5B-Instruct-Q3_K_M.gguf` (`arch=qwen2`, `28` layers, `2` KV heads, `32K` max ctx, `Q3_K_M`). *Static Risk:* `Q3_K_M` 3-bit quantization can increase syntax/punctuation errors in code generation compared to `Q4_K_M`.
   - `qwen2.5-coder-3b-instruct-q4_k_m (1).gguf` (`arch=qwen2`, `36` layers, `2` KV heads, `32K` max ctx, `Q4_K_M`, `AWQ`-named base). Compact `144 MiB` FP16 KV cache at 4K context.
2. **Mathematics Specialist:**
   - `Qwen2.5-Math-1.5B-Instruct-Q4_K_M.gguf` (`arch=qwen2`, `28` layers, `2` KV heads, **`4,096` max ctx**, `rope=10,000`). Strictly bounded to 4K context; suited for short arithmetic/algebra/probability chains.
3. **Planned Test Suite (Pending Runtime):** Python function generation, bug-fix debugging, JSON schema adherence, arithmetic, multi-step algebra, and probability problems.

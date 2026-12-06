# Stage 03 — Multimodal Architecture Research

**Evaluation Status:** **STATIC ARCHITECTURE RESEARCH ONLY** (No live multimodal inference executed).

1. **Vision (`Qwen2.5-VL-3B-Instruct-Q4_K_M.gguf` + `mmproj-Qwen2.5-VL-3B-Instruct-Q8_0.gguf`):**
   - `qwen2vl` decoder (`36` layers, `2` KV heads, `128K` max ctx) + `clip` vision projector (`519` tensors, `669M`, `Q8_0`/`F32`/`F16`).
   - Dynamic resolution patching converts images into variable-length visual token sequences; high-resolution screenshots can consume hundreds–thousands of context tokens, requiring strict resolution/context caps on 16 GB RAM.
2. **Speech Recognition (`Qwen3-ASR-0.6B-Q8_0.gguf` + `mmproj-Qwen3-ASR-0.6B-Q8_0.gguf`):**
   - `qwen3vl` decoder (`28` layers, `8` KV heads, `65K` max ctx, `Q8_0`) + `clip` audio projector (`302` tensors, `188M`, `Q8_0`). Combined disk size `<1 GiB`, making it a strong candidate for sequential local ASR once runtime (`llama-mtmd-cli` / compatible `llama.cpp`) is verified.
3. **Embeddings (`qwen3-embedding-0.6b-q8_0.gguf`):**
   - `qwen3` (`28` layers, `1024` hidden dim, `151,669` vocab, `Q8_0`). Produces `1024`-dim embeddings for cosine-similarity semantic retrieval without KV-cache persistence across turns.
4. **Image Generation (`flux-2-klein-4b-q4_0.gguf` & `Q8_0`):**
   - `149`-tensor Rectified Flow Transformer (`DiT`) weights only; **missing paired VAE and text encoder**. Requires ~13 GB VRAM class GPU for interactive generation (`NOT TESTABLE ON CURRENT HARDWARE`).

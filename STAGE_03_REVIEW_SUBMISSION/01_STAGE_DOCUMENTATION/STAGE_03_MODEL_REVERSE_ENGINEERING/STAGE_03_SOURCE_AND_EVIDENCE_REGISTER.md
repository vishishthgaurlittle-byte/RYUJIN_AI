# Stage 03 — Source and Evidence Register

**Retrieval Date:** 2026-12-06

1. **Direct Local GGUF & Tensor Evidence:**
   - `02_RESEARCH_AND_REFERENCES\STAGE_02_REFERENCES\gguf_forensic_metadata.json` (Stage 2 provenance)
   - `02_RESEARCH_AND_REFERENCES\STAGE_02_REFERENCES\model_sha256_hashes.json` (Stage 2 provenance)
   - `02_RESEARCH_AND_REFERENCES\STAGE_03_REFERENCES\stage3_tensor_flags.json` (Stage 3 full tensor-name scan via `inspect_gguf_safe.py`)
   - `02_RESEARCH_AND_REFERENCES\STAGE_03_REFERENCES\stage3_arch_kv_analysis.json` (Stage 3 derived KV math & flags via `extract_stage3_gguf_details.py`)
2. **Official Runtime & Format Sources:**
   - `ggml-org/llama.cpp` Releases (`b13024` rolling pre-release, `2026-12-06`): https://github.com/ggml-org/llama.cpp/releases
   - `llama-bench` Official Documentation (`b13024` `tools/llama-bench/README.md`): https://raw.githubusercontent.com/ggml-org/llama.cpp/b13024/tools/llama-bench/README.md
   - GGUF Format Specification (`ggml-org/ggml`): https://github.com/ggml-org/ggml/blob/master/docs/gguf.md
3. **Official Model Family Sources:**
   - Qwen3 / Qwen2.5 / Qwen3-ASR / Qwen3-Embedding: https://huggingface.co/Qwen
   - Qwen2.5-VL-3B-Instruct (Qwen Research License): https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct
   - Phi-4-mini-instruct (MIT): https://huggingface.co/microsoft/Phi-4-mini-instruct
   - SmolLM2-1.7B-Instruct (Apache-2.0): https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B-Instruct
   - FLUX.2-klein-4B (Apache-2.0): https://huggingface.co/black-forest-labs/FLUX.2-klein-4B

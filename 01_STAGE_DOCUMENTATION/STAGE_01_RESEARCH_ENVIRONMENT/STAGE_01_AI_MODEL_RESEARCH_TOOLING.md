# Stage 01 — AI Model & GGUF Research Tooling

**Project:** RYUJIN  
**Stage:** Stage 1  
**Date:** 2026-12-06  
**Scope Boundary:** Defines tooling and procedures for Stage 2–3. **Does not** execute Stage 2's model inventory or Stage 3's benchmarks.

---

## 1. GGUF Format Specification & Why It Fits Our Hardware

**GGUF** (GGML Universal File) is a self-describing binary container (`Magic: "GGUF"` / `0x46554747`, typically Version 3) where **all metadata precedes tensor weight payloads**:
1. **Header:** Magic, version (`uint32`), `tensor_count` (`uint64`), `metadata_kv_count` (`uint64`).
2. **Metadata Key-Value Pairs:** Architecture (`general.architecture`), context length (`*.context_length`), layer count (`*.block_count`), embedding dim (`*.embedding_length`), FFN dim (`*.feed_forward_length`), attention & KV heads (`*.attention.head_count`, `*.attention.head_count_kv`), RoPE (`*.rope.freq_base`, `*.rope.dimension_count`), quantization version, and tokenizer (`tokenizer.ggml.model`, tokens, merges, `tokenizer.chat_template`).
3. **Tensor Info Table:** Tensor names, shapes, data types (`Q4_K_M`, `Q5_K_S`, `Q3_K_M`, `Q8_0`, `F16`, `F32`, etc.), and byte offsets.
4. **Alignment Padding & Tensor Data:** Raw weight blocks.

Because metadata and tensor tables sit at the front of the file, **zero-load `mmap` inspection reads full model architecture, KV-cache dimensions, and tokenizer specs in milliseconds using `<100 MB` RAM**—even for models too large to run comfortably on a 16 GB CPU-only host.

---

## 2. Five-Level Inspection vs. Execution Taxonomy

| Level | Activity | RAM Impact on 16 GB Host | Recommended Tooling | Stage |
|---|---|---|---|---|
| **1. Metadata Inspection** | Read GGUF KV pairs, architecture, RoPE, attention/KV heads, `config.json` | `<100 MB` (`mmap`) | `gguf` (`GGUFReader`), REA `inspect_artifact`, `safetensors` | Stage 2 |
| **2. Tensor Inspection** | Inspect tensor names, layer counts, shapes, quantization types, projectors (`mmproj`) | `<100 MB` (`mmap`) | `gguf` (`reader.tensors`), `safetensors` | Stage 2 |
| **3. Tokenizer Inspection** | Inspect vocab size, special tokens, BPE/Unigram merges, chat templates | `<150 MB` | `gguf`, Hugging Face `tokenizers` / `transformers` (`AutoTokenizer`, no weights) | Stages 2, 5 |
| **4. Actual Inference** | Load quantized weights + KV cache into RAM and generate tokens | `1–8+ GB` (model-dependent) | `llama.cpp` (`llama-cli` / `llama-server`) sequentially | Stages 3, 6 |
| **5. Benchmarking & Runtime RE** | Measure cold load, peak RSS, prompt/eval tok/s, and inspect runtime memory/KV behavior | `1–8+ GB` (sequential) | `llama-bench`, PowerShell/ETW/PerfMon telemetry | Stage 3 |

---

## 3. Multimodal & Safetensors Considerations

- **Multimodal Projectors (e.g., `Qwen2.5-VL projector`, `Qwen3-ASR projector`):** Typically stored as separate GGUF (`mmproj`) or safetensors artifacts mapping vision/audio encoder outputs into the LLM embedding space; inspectable via `GGUFReader` without loading weights.
- **Safetensors (`huggingface/safetensors`):** JSON header at byte offset 8+ declares tensor names, dtypes, and offsets, preventing `pickle` arbitrary code execution.
- **Security Rule:** Never use `torch.load(..., weights_only=False)` or `transformers(..., trust_remote_code=True)` on unverified files.

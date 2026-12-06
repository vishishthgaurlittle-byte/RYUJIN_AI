# Stage 03 — Inference Runtime Comparison

**Host Check Result:** Neither `llama-cli`, `llama-bench`, `llama-server`, `ollama`, `lms`, nor Python `llama_cpp` is currently installed on the host.

| Runtime | GGUF Support | CPU-Only (`i3-6100T` AVX2) | Memory Mapping (`mmap`) | Multimodal (`mmproj`) | Embedding Endpoint | Background Service Overhead | Stage 3 Recommendation |
|---|---|---|---|---|---|---|---|
| **`llama.cpp` (Portable Win x64 CLI/Server)** | Native reference | High (exact `-t` thread control) | Yes | Yes (`llama-mtmd-cli`) | Yes (`llama-embedding` / `--embedding`) | Zero when idle | **RECOMMENDED** (Proposed for authorized benchmark pass) |
| **`llama-cpp-python`** | Wraps `llama.cpp` | High | Yes | Partial (version-lagging) | Yes | Zero when idle | **ALTERNATIVE** (In-process `.venv` scripting) |
| **`Ollama`** | GGUF (via Modelfile) | High | Yes | Yes | Yes | Always-on daemon (`~200+ MB` idle) | **ALTERNATIVE** (Higher overhead) |
| **Hugging Face `transformers`** | Not primary GGUF target | Poor without PyTorch/quant | Safetensors only | Yes | Yes | Heavy Python + PyTorch (`>1 GB`) | **NOT RECOMMENDED** for local GGUF inference |

# STAGE 04 — Model Inventory Reconciliation

**Directly Observed Source:** `stage4_tensor_forensics.json` (all 19 `.gguf` files in `A:\MASTER AI\Models\`).  
**Key Principle:** **19 `.gguf` files ≠ 19 independent neural architectures.** They collapse into **13 distinct underlying checkpoints/models** across **6 architectural families**:

| # | Underlying Model / Checkpoint | Local GGUF File(s) | Role / Variant Relationship |
|---:|---|---|---|
| 1 | `Qwen/Qwen3-4B` | `Qwen3-4B-Q4_K_M.gguf`, `Qwen3-4B-Q4_K_S.gguf` | 2 quantizations of the **same** 4B checkpoint (not 2 independent teachers) |
| 2 | `Qwen/Qwen3-1.7B` | `Qwen3-1.7B-Q4_K_M.gguf`, `Qwen3-1.7B-Q3_K_M.gguf` | 2 quantizations of the **same** 1.7B checkpoint |
| 3 | `Qwen/Qwen3-0.6B` | `qwen3-0.6b-q4_k_m.gguf` | Base Qwen3 0.6B causal LM |
| 4 | `Qwen3-0.6B-tools` *(UNVERIFIED)* | `Qwen3-0.6B-tools-Q4_K_M.gguf` | Derivative fine-tune on Qwen3-0.6B backbone; provenance `UNVERIFIED` |
| 5 | `Qwen/Qwen2.5-1.5B-Instruct` | `qwen2.5-1.5b-instruct-q4_k_m.gguf` | General Qwen2.5 1.5B |
| 6 | `Qwen/Qwen2.5-Coder-1.5B-Instruct` | `Qwen2.5-Coder-1.5B-Instruct-Q3_K_M.gguf` | Coding specialist on Qwen2.5-1.5B base |
| 7 | `Qwen/Qwen2.5-Math-1.5B-Instruct` | `Qwen2.5-Math-1.5B-Instruct-Q4_K_M.gguf` | Math specialist on Qwen2.5-1.5B base |
| 8 | `Qwen/Qwen2.5-Coder-3B-Instruct` | `qwen2.5-coder-3b-instruct-q4_k_m (1).gguf` | Coding specialist on Qwen2.5-3B base |
| 9 | `microsoft/Phi-4-mini-instruct` | `phi-4-mini-instruct-q4_k_m.gguf` | Phi-3/Phi-4-mini (`phi3` GGUF arch, fused QKV, 200K vocab) |
| 10 | `HuggingFaceTB/SmolLM2-1.7B-Instruct` | `SmolLM2-1.7B-Instruct-Q4_K_M.gguf` | Llama-style MHA (`llama` GGUF arch, 49K vocab) |
| 11 | `Qwen/Qwen2.5-VL-3B-Instruct` | `Qwen2.5-VL-3B-Instruct-Q4_K_M.gguf` + `mmproj-Qwen2.5-VL-3B-Instruct-Q8_0.gguf` | Vision-language decoder + ViT/projector (`mmproj` is NOT a standalone LLM) |
| 12 | `Qwen/Qwen3-ASR-0.6B` | `Qwen3-ASR-0.6B-Q8_0.gguf` + `mmproj-Qwen3-ASR-0.6B-Q8_0.gguf` | Audio-conditioned ASR thinker + audio encoder/projector |
| 13 | `Qwen/Qwen3-Embedding-0.6B` | `qwen3-embedding-0.6b-q8_0.gguf` | Contrastive embedding encoder (151,669 vocab, non-generative) |
| 14 | `black-forest-labs/FLUX.2-klein-4B` | `flux-2-klein-4b-q4_0.gguf`, `flux-2-klein-4b-Q8_0.gguf` | 2 quantizations of DiT image diffusion transformer (missing VAE & text encoder) |

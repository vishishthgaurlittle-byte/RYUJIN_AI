# Stage 03 — Source and Evidence Register

**Retrieval Date:** `2026-12-06` (`AUD-S3-013` traceability upgrade)

## 1. Local Forensic & Derived Evidence

| Claim / Topic | Exact Local Path | Source Type | Epistemic Status |
|---|---|---|---|
| GGUF v3 headers, metadata, chat templates | `02_RESEARCH_AND_REFERENCES\STAGE_02_REFERENCES\gguf_forensic_metadata.json` | Local GGUF header extract | Directly Observed |
| Model file SHA-256 digests | `02_RESEARCH_AND_REFERENCES\STAGE_02_REFERENCES\model_sha256_hashes.json` | Local SHA-256 hash extract | Directly Observed |
| `output.weight`, `token_embd.weight`, `attn_q_norm`, `attn_k_norm` presence | `02_RESEARCH_AND_REFERENCES\STAGE_03_REFERENCES\stage3_tensor_flags.json` | Full GGUF tensor-name scan (`inspect_gguf_safe.py`) | Directly Observed |
| FP16 / Q8_0 (`34/32`) KV-cache math, tied status, tool-template flags | `02_RESEARCH_AND_REFERENCES\STAGE_03_REFERENCES\stage3_arch_kv_analysis.json` | Computed JSON (`extract_stage3_gguf_details.py`) | Calculated / Combined |
| Archive CRLF vs. Git LF byte/hash reconciliation | `02_RESEARCH_AND_REFERENCES\STAGE_03_REFERENCES\ARCHIVE_VERIFICATION_REPORT.md` | Git blob & byte verification | Directly Observed |

## 2. Official Runtime & Format Specifications

| Claim / Topic | Exact Source URL | Source Type | Revision / Date | Retrieval Date | Epistemic Status |
|---|---|---|---|---|---|
| `llama.cpp` `b13024` rolling pre-release & Win64 CPU zip | https://github.com/ggml-org/llama.cpp/releases/tag/b13024 | Official GitHub Release | `b13024` (`2026-12-06T03:52:57Z`) | `2026-12-06` | Officially Documented |
| `llama-bench` `-d` (prompt depth) vs `-p`/`-n`/`-t`/`-ngl` flags | https://raw.githubusercontent.com/ggml-org/llama.cpp/b13024/tools/llama-bench/README.md | Official Markdown Spec | `b13024` | `2026-12-06` | Officially Documented |
| GGUF v3 binary layout & `Q8_0` (`34` bytes / `32` weights) | https://github.com/ggml-org/ggml/blob/master/docs/gguf.md | Official GGML Spec | `master` | `2026-12-06` | Officially Documented |

## 3. Official Model Cards & Pinned `config.json` Revisions

*Note: Official model cards and `config.json` files are cited strictly for the properties they actually document (architecture, `tie_word_embeddings`, license, and declared capabilities). They are **not** used as proof of unmeasured local GGUF quantization quality or live CPU tok/s.*

| Model Family | Exact Model Card & Pinned `config.json` URL | Revision SHA (`main`) | Last Modified | `tie_word_embeddings` | License | Epistemic Status |
|---|---|---|---|---|---|---|
| `Qwen/Qwen3-0.6B` | [Model Card](https://huggingface.co/Qwen/Qwen3-0.6B) · [`config.json`](https://huggingface.co/Qwen/Qwen3-0.6B/raw/c1899de289a04d12100db370d81485cdf75e47ca/config.json) | `c1899de289a04d12100db370d81485cdf75e47ca` | `2025-07-26` | `true` | Apache-2.0 | Officially Documented |
| `Qwen/Qwen3-1.7B` | [Model Card](https://huggingface.co/Qwen/Qwen3-1.7B) · [`config.json`](https://huggingface.co/Qwen/Qwen3-1.7B/raw/70d244cc86ccca08cf5af4e1e306ecf908b1ad5e/config.json) | `70d244cc86ccca08cf5af4e1e306ecf908b1ad5e` | `2025-07-26` | `true` | Apache-2.0 | Officially Documented |
| `Qwen/Qwen3-4B` | [Model Card](https://huggingface.co/Qwen/Qwen3-4B) · [`config.json`](https://huggingface.co/Qwen/Qwen3-4B/raw/1cfa9a7208912126459214e8b04321603b3df60c/config.json) | `1cfa9a7208912126459214e8b04321603b3df60c` | `2025-07-26` | `true` | Apache-2.0 | Officially Documented |
| `Qwen/Qwen3-ASR-0.6B` | [Model Card](https://huggingface.co/Qwen/Qwen3-ASR-0.6B) · [`config.json`](https://huggingface.co/Qwen/Qwen3-ASR-0.6B/raw/5eb144179a02acc5e5ba31e748d22b0cf3e303b0/config.json) | `5eb144179a02acc5e5ba31e748d22b0cf3e303b0` | `2026-01-30` | Absent at top-level | Apache-2.0 | Officially Documented |
| `Qwen/Qwen3-Embedding-0.6B` | [Model Card](https://huggingface.co/Qwen/Qwen3-Embedding-0.6B) · [`config.json`](https://huggingface.co/Qwen/Qwen3-Embedding-0.6B/raw/97b0c614be4d77ee51c0cef4e5f07c00f9eb65b3/config.json) | `97b0c614be4d77ee51c0cef4e5f07c00f9eb65b3` | `2026-04-20` | `true` | Apache-2.0 | Officially Documented |
| `Qwen/Qwen2.5-1.5B-Instruct` | [Model Card](https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct) · [`config.json`](https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct/raw/989aa7980e4cf806f80c7fef2b1adb7bc71aa306/config.json) | `989aa7980e4cf806f80c7fef2b1adb7bc71aa306` | `2024-09-25` | `true` | Apache-2.0 | Officially Documented |
| `Qwen/Qwen2.5-Coder-1.5B-Instruct` | [Model Card](https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct) · [`config.json`](https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct/raw/2e1fd397ee46e1388853d2af2c993145b0f1098a/config.json) | `2e1fd397ee46e1388853d2af2c993145b0f1098a` | `2025-01-12` | `true` | Apache-2.0 | Officially Documented |
| `Qwen/Qwen2.5-Math-1.5B-Instruct` | [Model Card](https://huggingface.co/Qwen/Qwen2.5-Math-1.5B-Instruct) · [`config.json`](https://huggingface.co/Qwen/Qwen2.5-Math-1.5B-Instruct/raw/aafeb0fc6f22cbf0eaeed126eff8be45b0360a35/config.json) | `aafeb0fc6f22cbf0eaeed126eff8be45b0360a35` | `2024-09-23` | `true` | Apache-2.0 | Officially Documented |
| `Qwen/Qwen2.5-Coder-3B-Instruct` | [Model Card](https://huggingface.co/Qwen/Qwen2.5-Coder-3B-Instruct) · [`config.json`](https://huggingface.co/Qwen/Qwen2.5-Coder-3B-Instruct/raw/488639f1ff808d1d3d0ba301aef8c11461451ec5/config.json) | `488639f1ff808d1d3d0ba301aef8c11461451ec5` | `2025-01-12` | `true` | Apache-2.0 | Officially Documented |
| `Qwen/Qwen2.5-VL-3B-Instruct` | [Model Card](https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct) · [`config.json`](https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct/raw/66285546d2b821cf421d4f5eb2576359d3770cd3/config.json) | `66285546d2b821cf421d4f5eb2576359d3770cd3` | `2025-04-06` | `true` | Qwen Research | Officially Documented |
| `microsoft/Phi-4-mini-instruct` | [Model Card](https://huggingface.co/microsoft/Phi-4-mini-instruct) · [`config.json`](https://huggingface.co/microsoft/Phi-4-mini-instruct/raw/cfbefacb99257ffa30c83adab238a50856ac3083/config.json) | `cfbefacb99257ffa30c83adab238a50856ac3083` | `2025-12-10` | `true` | MIT | Officially Documented |
| `HuggingFaceTB/SmolLM2-1.7B-Instruct` | [Model Card](https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B-Instruct) · [`config.json`](https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B-Instruct/raw/31b70e2e869a7173562077fd711b654946d38674/config.json) | `31b70e2e869a7173562077fd711b654946d38674` | `2025-04-21` | `true` | Apache-2.0 | Officially Documented |
| `black-forest-labs/FLUX.2-klein-4B` | [Model Card](https://huggingface.co/black-forest-labs/FLUX.2-klein-4B) | `e7b7dc27f91deacad38e78976d1f2b499d76a294` | `2026-02-24` | N/A (DiT) | Apache-2.0 | Officially Documented |
| `Qwen3-0.6B-tools-Q4_K_M.gguf` | None verified (local fine-tuned/community GGUF) | `UNVERIFIED` | `UNVERIFIED` | Unknown | `UNVERIFIED` | Hypothesis / Unverified |

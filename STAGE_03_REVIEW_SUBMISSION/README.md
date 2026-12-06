# RYUJIN — Stage 03 Review Submission (`stage-03/review-submission`)

**Status:** Stage 3 is **NOT ACCEPTED** — independent ChatGPT audit corrections (`AUD-S3-001` through `AUD-S3-008`) have been applied; live inference benchmarking remains pending separate runtime approval.

## Package Contents
- `STAGE_03_CHATGPT_REVIEW_PACKAGE.zip` — Complete review archive (`30` entries / `29` files + manifest, `48,034` bytes, SHA-256 `0F55D102F60E1CCF214E12D9D500E9164ABB3FA66AC10F3099B6D2BC6ECA11C1`)
- `STAGE_03_REVIEW_PACKAGE_MANIFEST.md` — File-by-file manifest with exact CRLF sizes & SHA-256 hashes (`29` included files, `0` missing)
- `01_STAGE_DOCUMENTATION/STAGE_03_MODEL_REVERSE_ENGINEERING/` — All 20 Stage 3 Markdown deliverables
- `02_RESEARCH_AND_REFERENCES/STAGE_03_REFERENCES/` — `stage3_arch_kv_analysis.json`, `stage3_tensor_flags.json`, `STAGE_03_PORTABLE_BENCHMARK_PLAN.md`, `ARCHIVE_VERIFICATION_REPORT.md` (CRLF vs. Git LF reconciliation), and pure-Python stdlib GGUF scripts (`scripts/inspect_gguf_safe.py`, `scripts/extract_stage3_gguf_details.py`, plus historical `scripts/inspect_gguf.py` preserved unexecuted)
- `02_RESEARCH_AND_REFERENCES/STAGE_02_REFERENCES/` — Stage 2 provenance raw evidence (`gguf_forensic_metadata.json`, `model_sha256_hashes.json`) included solely so reviewers can independently verify Stage 3 calculations

## Audit Corrections Applied (`AUD-S3-001` – `AUD-S3-008`)
- Corrected `Q8_0` KV-cache math to `34/32` bytes/element (`59.5`, `76.5`, `238.0`, `272.0`, `306.0`, `408.0` MiB at `4K` context) with embedding/ASR/VL caveats.
- Added explicit RAM admission thresholds (`0.6B >= 3.5 GiB`, `1.5–1.7B >= 4.5 GiB`, `3B >= 5.8 GiB`, `4B >= 6.5 GiB` + `>= 2,000 MB` floor).
- Excluded `qwen3-embedding-0.6b-q8_0.gguf` from generative tool-calling capability.
- Distinguished `llama-bench -d` (prompt-processing depth) from `llama-cli -c` (context size) and disclosed `b13024` as a rolling nightly pre-release.
- Reconciled capability evaluation categories to `NOT TESTED` across all 7 categories.
- Substantiated tied embeddings (`output.weight` absent) and `attn_q_norm`/`attn_k_norm` via `inspect_gguf_safe.py` -> `stage3_tensor_flags.json`.
- Documented Git `CRLF`→`LF` normalization in `ARCHIVE_VERIFICATION_REPORT.md`.

## Outstanding Work
- Live `llama-bench` / `llama-cli` execution across the prioritized models (`qwen3-0.6b-q4_k_m`, `Qwen3-1.7B-Q4_K_M`, `qwen2.5-1.5b-instruct-q4_k_m`, and `Qwen3-4B-Q4_K_M` if `>= 6.5 GiB` free RAM) awaits user approval to download and run `llama-b13024-bin-win-cpu-x64.zip`.

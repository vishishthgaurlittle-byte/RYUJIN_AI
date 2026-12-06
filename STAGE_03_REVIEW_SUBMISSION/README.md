# RYUJIN — Stage 03 Review Submission (`stage-03/review-submission`)

**Status:** Stage 3 is **NOT ACCEPTED** — first and second independent ChatGPT audit corrections (`AUD-S3-001` through `AUD-S3-013`) have been applied; live inference benchmarking remains pending separate runtime approval.

## Package Contents
- `STAGE_03_CHATGPT_REVIEW_PACKAGE.zip` — Complete review archive (`30` entries / `29` files + manifest, `54,681` bytes, SHA-256 `2078B31A142207F6E2021AAB0BD2AEBD66003B5D84F882C80E4AED4367D2C04F`)
- `STAGE_03_REVIEW_PACKAGE_MANIFEST.md` — File-by-file manifest with exact CRLF sizes & SHA-256 hashes (`29` included files, `0` missing)
- `01_STAGE_DOCUMENTATION/STAGE_03_MODEL_REVERSE_ENGINEERING/` — All 20 Stage 3 Markdown deliverables
- `02_RESEARCH_AND_REFERENCES/STAGE_03_REFERENCES/` — `stage3_arch_kv_analysis.json`, `stage3_tensor_flags.json`, `STAGE_03_PORTABLE_BENCHMARK_PLAN.md`, `ARCHIVE_VERIFICATION_REPORT.md`, and pure-Python stdlib GGUF scripts (`scripts/inspect_gguf_safe.py`, `scripts/extract_stage3_gguf_details.py`, plus historical `scripts/inspect_gguf.py` preserved unexecuted)
- `02_RESEARCH_AND_REFERENCES/STAGE_02_REFERENCES/` — Stage 2 provenance raw evidence (`gguf_forensic_metadata.json`, `model_sha256_hashes.json`) included solely so reviewers can independently verify Stage 3 calculations

## Audit Corrections Applied (`AUD-S3-001` – `AUD-S3-013`)
- **First Audit (`AUD-S3-001` – `AUD-S3-008`):** Corrected `Q8_0` KV-cache math (`34/32` B/elem), added explicit RAM admission thresholds (`>= 6.5 GiB` for Qwen3-4B), excluded `qwen3-embedding-0.6b` from generative tool-calling, distinguished `llama-bench -d` from `llama-cli -c`, disclosed `b13024` as a rolling pre-release, reconciled capability evaluation categories to `NOT TESTED`, and added `inspect_gguf_safe.py` + `stage3_tensor_flags.json`.
- **Second Audit (`AUD-S3-009` – `AUD-S3-013`):**
  - `AUD-S3-009`: Fixed `model_sha256_hashes.json` LF arithmetic (`3,654 - 97 = 3,557` bytes, preserving 3-byte UTF-8 BOM `EF BB BF`, Git blob SHA-256 `209407DBA0F7E56DADA259606686EB43E8778E6B70DB1AAA7BDB8E571493C242`).
  - `AUD-S3-010`: Separated tool-template count into **11 generative tool-template candidates** + **1 embedding model** (`qwen3-embedding-0.6b`); tool-calling remains `NOT TESTED`.
  - `AUD-S3-011`: Replaced `Absent (Tied)` certainty with 4 explicit tied-embedding evidence statuses backed by pinned official Hugging Face `config.json` (`tie_word_embeddings`) revisions.
  - `AUD-S3-012`: Qualified multilingual claims (GGUF-observed vs. official docs vs. hypotheses), marked measured tokenizer fertility `NOT TESTED`, and added a 4-probe reproducible tokenizer test specification.
  - `AUD-S3-013`: Replaced org-level links in `STAGE_03_SOURCE_AND_EVIDENCE_REGISTER.md` with pinned model cards, `config.json` revision SHAs, dates, retrieval dates, and claim epistemic statuses.

## Outstanding Work
- Live `llama-bench` / `llama-cli` execution across the prioritized models (`qwen3-0.6b-q4_k_m`, `Qwen3-1.7B-Q4_K_M`, `qwen2.5-1.5b-instruct-q4_k_m`, and `Qwen3-4B-Q4_K_M` if `>= 6.5 GiB` free RAM) awaits user approval to download and run `llama-b13024-bin-win-cpu-x64.zip`.

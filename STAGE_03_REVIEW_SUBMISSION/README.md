# RYUJIN — Stage 03 Review Submission (`stage-03/review-submission`)

**Status:** Stage 3 is **NOT ACCEPTED** — all 16 independent ChatGPT audit corrections (`AUD-S3-001` through `AUD-S3-016`) have been applied; live inference benchmarking remains pending separate runtime approval.

## Package Contents
- `STAGE_03_CHATGPT_REVIEW_PACKAGE.zip` — Binary ZIP container (`32` entries / `31` files + manifest, `59,491` bytes, SHA-256 `F5F1E136035ED694A017C3524B0DE936DD4F8862F16818A9030795F3F31ACE08`; no Git CRLF/LF normalization applies to `.zip` itself)
- `STAGE_03_REVIEW_PACKAGE_MANIFEST.md` — Separate text manifest recording exact `CRLF` byte sizes & SHA-256 digests (`31` included files, `0` missing)
- `01_STAGE_DOCUMENTATION/STAGE_03_MODEL_REVERSE_ENGINEERING/` — All 20 Stage 3 Markdown deliverables
- `02_RESEARCH_AND_REFERENCES/STAGE_03_REFERENCES/` — `stage3_arch_kv_analysis.json`, `stage3_tensor_flags.json`, `STAGE_03_PORTABLE_BENCHMARK_PLAN.md`, `ARCHIVE_VERIFICATION_REPORT.md`, `STAGE_03_FINAL_DOCUMENTATION_CORRECTION_REPORT.md`, `STAGE_03_FINAL_VALIDATION_REPORT.md`, `STAGE_03_FINAL_PUBLICATION_REPORT.md`, and pure-Python stdlib GGUF scripts (`scripts/inspect_gguf_safe.py`, `scripts/extract_stage3_gguf_details.py`, plus historical `scripts/inspect_gguf.py` preserved unexecuted)
- `02_RESEARCH_AND_REFERENCES/STAGE_02_REFERENCES/` — Stage 2 provenance raw evidence (`gguf_forensic_metadata.json`, `model_sha256_hashes.json`) included solely so reviewers can independently verify Stage 3 calculations

## Audit Corrections Applied (`AUD-S3-001` – `AUD-S3-016`)
- **First & Second Audits (`AUD-S3-001` – `AUD-S3-013`):** `Q8_0` (`34/32`) KV math, explicit RAM admission thresholds (`>= 6.5 GiB` for Qwen3-4B), `11` generative + `1` embedding tool-template split, 4-status tied-embedding classification with pinned HF `config.json` revisions, qualified multilingual claims + 4-probe tokenizer test spec, and `ARCHIVE_VERIFICATION_REPORT.md` BOM/LF fix (`3,654 - 97 = 3,557`).
- **Final Documentation Corrections (`AUD-S3-014` – `AUD-S3-016`):**
  - `AUD-S3-014`: Aligned `AUD-S3-009` severity to `Medium` per original independent audit classification.
  - `AUD-S3-015`: Updated `AUD-S3-008` and `ARCHIVE_VERIFICATION_REPORT.md` to explicitly reconcile all **4** JSON evidence files (`stage3_arch_kv_analysis.json`, `stage3_tensor_flags.json`, `gguf_forensic_metadata.json`, `model_sha256_hashes.json`).
  - `AUD-S3-016`: Clearly separated `CRLF` text files, Git `LF` text blobs, the binary `.zip` container, and the manifest.

## Outstanding Work
- Live `llama-bench` / `llama-cli` execution across the prioritized models (`qwen3-0.6b-q4_k_m`, `Qwen3-1.7B-Q4_K_M`, `qwen2.5-1.5b-instruct-q4_k_m`, and `Qwen3-4B-Q4_K_M` if `>= 6.5 GiB` free RAM) awaits user approval to download and run `llama-b13024-bin-win-cpu-x64.zip`.

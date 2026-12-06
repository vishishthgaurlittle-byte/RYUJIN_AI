# RYUJIN — Stage 03 Review Submission (`stage-03/review-submission`)

**Status:** Stage 3 is **NOT ACCEPTED** — static reverse engineering, KV-cache math, and portable benchmark planning are complete; live inference benchmarking remains pending separate runtime approval.

## Package Contents
- `STAGE_03_CHATGPT_REVIEW_PACKAGE.zip` — Complete review archive (`27` entries, SHA-256 `D45BD7A1137215CD597220A33841F4B01A0CC61F1932DAC6563CA87489235D91`)
- `STAGE_03_REVIEW_PACKAGE_MANIFEST.md` — File-by-file manifest with sizes & SHA-256 hashes
- `01_STAGE_DOCUMENTATION/STAGE_03_MODEL_REVERSE_ENGINEERING/` — All 20 Stage 3 Markdown deliverables
- `02_RESEARCH_AND_REFERENCES/STAGE_03_REFERENCES/` — `stage3_arch_kv_analysis.json`, `STAGE_03_PORTABLE_BENCHMARK_PLAN.md` (`llama.cpp` `b13024` Win64 CPU plan), and pure-Python stdlib GGUF analysis scripts (`scripts/`)
- `02_RESEARCH_AND_REFERENCES/STAGE_02_REFERENCES/` — Stage 2 provenance raw evidence (`gguf_forensic_metadata.json`, `model_sha256_hashes.json`) included solely so reviewers can independently verify Stage 3 calculations

## Outstanding Work
- Live `llama-bench` / `llama-cli` execution across the 4 prioritized models (`qwen3-0.6b-q4_k_m`, `Qwen3-1.7B-Q4_K_M`, `qwen2.5-1.5b-instruct-q4_k_m`, and `Qwen3-4B-Q4_K_M` if safe) awaits user approval to download and run `llama-b13024-bin-win-cpu-x64.zip`.

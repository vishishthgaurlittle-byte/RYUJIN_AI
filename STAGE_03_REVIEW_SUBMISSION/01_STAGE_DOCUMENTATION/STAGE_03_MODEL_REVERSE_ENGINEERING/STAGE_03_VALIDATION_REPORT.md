# Stage 03 — Validation Report

**Stage:** Stage 3 — Model Reverse Engineering & Benchmarking | **Date:** 2026-12-06  
**Overall Validation Result:** `PASS WITH MINOR FINDINGS` *(Static/audit corrections verified; live benchmarks pending runtime approval)*

| Check # | Criterion | Observed Result | Status |
|---|---|---|---|
| 1 | All 20 Stage 3 documents exist & are non-empty | Verified `20 / 20` files (`0` empty) | **PASS** |
| 2 | `Q8_0` KV-cache math uses `34/32` bytes/element | Verified programmatically (`59.5`, `76.5`, `238`, `272`, `306`, `408` MiB @ 4K) | **PASS** |
| 3 | Tied embeddings verified from full tensor scan | `stage3_tensor_flags.json` (`inspect_gguf_safe.py`) verified `output.weight` across all 19 files | **PASS** |
| 4 | `Qwen3-4B` RAM admission & `llama-bench -d` corrected | Admission raised to `>= 6.5 GiB`; `-d` vs `llama-cli -c` separated | **PASS** |
| 5 | `qwen3-embedding` excluded from generative tool-calling | `is_generative_tool_capable_candidate: false` | **PASS** |
| 6 | `b13024` pre-release & JSON `CRLF`→`LF` differences documented | Disclosed in benchmark plan, findings, & archive verification report | **PASS** |
| 7 | Archive BOM/LF arithmetic (`AUD-S3-009`) & Git blob hashes | `model_sha256_hashes.json` (`3,654 - 97 = 3,557` bytes, BOM `EF BB BF`) verified against `git cat-file blob` | **PASS** |
| 8 | Tool-template count (`AUD-S3-010`) & multilingual qualification (`AUD-S3-012`) | `11` generative + `1` embedding distinguished; tokenizer fertility marked `NOT TESTED` with 4-probe spec | **PASS** |
| 9 | Tied-embedding 4-status classification (`AUD-S3-011`) & pinned sources (`AUD-S3-013`) | Pinned HF `config.json` SHAs & `tie_word_embeddings` verified; org-level links replaced | **PASS** |
| 10 | Severity alignment (`AUD-S3-014`), 4-JSON count (`AUD-S3-015`), binary/text terminology (`AUD-S3-016`) | `AUD-S3-009` aligned to Medium; `AUD-S3-008` updated to 4 JSONs; ZIP binary separated from text `LF` blobs | **PASS** |
| 11 | Stages 0–2 & `A:\MASTER AI\Models\` preserved; `main` untouched | Verified untouched; zero installs; zero live runs | **PASS** |

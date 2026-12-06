# RYUJIN — Stage 03 Final Findings and Limitations

## 1. Findings Register (All Audit & Empirical Findings)

| ID | Severity | Finding | Status | Evidence |
|---|---|---|---|---|
| `AUD-REPO-001` | Medium | Root `README.md` (both repo root & GitHub staging root) showed outdated Stage 0–2 statuses | **RESOLVED** | Updated both `README.md` files (Stage 0–2 `ACCEPTED`, Stage 3 `IN PROGRESS / NOT ACCEPTED`, Stage 4 `NOT AUTHORIZED`) |
| `AUD-S3-001` | High | `Q8_0` KV cache used `1` B/elem instead of `34/32` B/elem | **RESOLVED** | `extract_stage3_gguf_details.py` & `stage3_arch_kv_analysis.json` |
| `AUD-S3-002` | High | `Qwen3-4B` admission threshold (`5.5 GiB`) risked breaching `2,000 MB` floor | **RESOLVED** | Raised to `>= 6.5 GiB`; verified live (`min_free = 2,704.66 MB`) |
| `AUD-S3-003` | Medium | `llama-bench -d` vs `llama-cli -c` flag confusion | **RESOLVED** | Verified `b13024` `tools/llama-bench/README.md` |
| `AUD-S3-004` | Medium | Capability coverage vs. 4-model subset unclear | **RESOLVED** | Reconciled in quality evaluation (`10` models evaluated) |
| `AUD-S3-005` | Medium | Original `inspect_gguf.py` hardcoded Stage 2 path | **RESOLVED** | Preserved unexecuted; added `inspect_gguf_safe.py` |
| `AUD-S3-006` | Medium | Tied embeddings inferred; `qwen3-embedding` in tool count | **RESOLVED** | `stage3_tensor_flags.json` + excluded `qwen3-embedding` |
| `AUD-S3-007` | Low | `llama.cpp b13024` pre-release status not disclosed | **RESOLVED** | Explicitly documented as rolling pre-release `1.1.1-dev` |
| `AUD-S3-008` | Low | 4 JSONs differed between local `CRLF` & Git `LF` blobs | **RESOLVED** | `ARCHIVE_VERIFICATION_REPORT.md` |
| `AUD-S3-009` | Medium | `ARCHIVE_VERIFICATION_REPORT.md` BOM arithmetic (`3,554` vs `3,557`) | **RESOLVED** | Corrected (`3,654 - 97 = 3,557`, BOM `EF BB BF`) |
| `AUD-S3-010` | Medium | Tokenizer doc counted `12` tool-template models | **RESOLVED** | `11` generative + `1` embedding |
| `AUD-S3-011` | Medium | Absent `output.weight` treated as proof of tied embeddings | **RESOLVED** | 4-status classification + pinned HF `config.json` |
| `AUD-S3-012` | Medium | Multilingual efficiency stated without live tokenizer runs | **RESOLVED** | Measured via `llama-tokenize` (`stage3_tokenizer_fertility_results.json`) |
| `AUD-S3-013` | Medium | Broad org links in evidence register | **RESOLVED** | Pinned HF model cards & `config.json` SHAs |
| `AUD-S3-014` | Low | `AUD-S3-009` severity recorded as High instead of Medium | **RESOLVED** | Aligned to `Medium` |
| `AUD-S3-015` | Low | `AUD-S3-008` said 3 JSONs while report had 4 | **RESOLVED** | Reconciled all 4 JSONs |
| `AUD-S3-016` | Low | Archive wording risked implying CRLF/LF on `.zip` binary | **RESOLVED** | Separated text blobs vs `.zip` binary container |
| `FIND-S3-001` | Medium | Initial missing runtime (resolved by Stage 3 portable `b13024`) | **RESOLVED** | `03_TOOLS/STAGE_03_LLAMA_CPP_PORTABLE/` |
| `FIND-S3-002` | High | `Qwen2.5` (`2` KV heads) vs `Qwen3` (`8`) vs `SmolLM2` (`32`) KV divergence | **RESOLVED** | Confirmed live (`Qwen2.5-1.5B` `2.18 t/s` @ `d=4096`) |
| `FIND-S3-004` | Medium | `Qwen3-0.6B-tools` provenance `UNVERIFIED`; `flux-2-klein-4b` missing VAE/TE | **OPEN (ACCEPTED RISK)** | Inherited from Stage 2; `flux-2` `NOT TESTABLE` |
| `FIND-S3-005` | Medium | DDR4-2133 bandwidth saturation: `-t 2` beats `-t 4` on `tg32` for 7/9 models | **RESOLVED** | `stage3_live_benchmark_results.json` |
| `FIND-S3-006` | Low | Qwen3 `<think>` blocks exhausted `160`-token cap on multi-step math/code | **OPEN** | `stage3_quality_evaluation_results.json` |

## 2. Explicit Remaining Limitations
- **Real Speech Transcription Accuracy (WER):** `Qwen3-ASR-0.6B` passed `llama-mtmd-cli --audio` compatibility on a synthetic silent WAV (`505 ms` encode), but real speech WER remains **`NOT TESTED`**.
- **Actual Tool Execution Loop:** Structured JSON tool-call generation was tested (`Q-TOL-01`), whereas end-to-end tool execution with a live tool runner remains **`NOT TESTED`** (Stage 4+ scope).
- **Image Generation:** `flux-2-klein-4b-q4_0` & `Q8_0` remain **`NOT TESTABLE`** (missing VAE/TE, no dedicated GPU/VRAM).
- **Long-Context (`>= 8K`) & Extended Stress Tests:** Intentionally **`NOT TESTED`** per hardware safety gates.

# RYUJIN — Stage 03 Final Findings and Limitations

## 1. Findings Register (All Audit & Empirical Findings)

| ID | Severity | Finding | Status | Evidence |
|---|---|---|---|---|
| `AUD-REPO-001` | Medium | Root `README.md` (local & GitHub staging) showed outdated Stage 0–2 statuses | **RESOLVED** | Both `README.md` files updated |
| `AUD-S3-001` | High | `Q8_0` KV cache used `1` B/elem instead of `34/32` B/elem | **RESOLVED** | `extract_stage3_gguf_details.py` & `stage3_arch_kv_analysis.json` |
| `AUD-S3-002` | High | `Qwen3-4B` admission threshold (`5.5 GiB`) risked breaching `2,000 MB` floor | **RESOLVED** | Raised to `>= 6.5 GiB`; verified live (`min_free = 2,704.66 MB`) |
| `AUD-S3-003` | Medium | `llama-bench -d` vs `llama-cli -c` flag confusion | **RESOLVED** | Verified `b13024` `tools/llama-bench/README.md` |
| `AUD-S3-004` | Medium | Capability coverage vs. 4-model subset unclear | **RESOLVED** | Reconciled across `10` evaluated models |
| `AUD-S3-005` | Medium | Original `inspect_gguf.py` hardcoded Stage 2 path | **RESOLVED** | Preserved unexecuted; added `inspect_gguf_safe.py` |
| `AUD-S3-006` | Medium | Tied embeddings inferred; `qwen3-embedding` in tool count | **RESOLVED** | `stage3_tensor_flags.json` + excluded `qwen3-embedding` |
| `AUD-S3-007` | Low | `llama.cpp b13024` pre-release status not disclosed | **RESOLVED** | Disclosed as rolling pre-release `1.1.1-dev` |
| `AUD-S3-008` | Low | 4 JSONs differed between local `CRLF` & Git `LF` blobs | **RESOLVED** | `ARCHIVE_VERIFICATION_REPORT.md` |
| `AUD-S3-009` | Medium | `ARCHIVE_VERIFICATION_REPORT.md` BOM arithmetic (`3,554` vs `3,557`) | **RESOLVED** | Corrected (`3,654 - 97 = 3,557`, BOM `EF BB BF`) |
| `AUD-S3-010` | Medium | Tokenizer doc counted `12` tool-template models | **RESOLVED** | `11` generative + `1` embedding |
| `AUD-S3-011` | Medium | Absent `output.weight` treated as proof of tied embeddings | **RESOLVED** | 4-status classification + pinned HF `config.json` |
| `AUD-S3-012` | Medium | Multilingual efficiency stated without live tokenizer runs | **RESOLVED** | Measured via `llama-tokenize` (`stage3_tokenizer_fertility_results.json`) |
| `AUD-S3-013` | Medium | Broad org links in evidence register | **RESOLVED** | Pinned HF model cards & `config.json` SHAs |
| `AUD-S3-014` | Low | `AUD-S3-009` severity recorded as High instead of Medium | **RESOLVED** | Aligned to `Medium` |
| `AUD-S3-015` | Low | `AUD-S3-008` said 3 JSONs while report had 4 | **RESOLVED** | Reconciled all 4 JSONs |
| `AUD-S3-016` | Low | Archive wording risked implying CRLF/LF on `.zip` binary | **RESOLVED** | Separated text blobs vs `.zip` binary container |
| `AUD-S3-017` | Medium | `STAGE_03_FINAL_TOKENIZER_FERTILITY_REPORT.md` had wrong probe char/word counts (`HI_DEV` `91/18=5.06` vs actual `91/20=4.55`) | **RESOLVED** | Corrected probe counts (`90/15`, `107/20`, `108/19`, `99/16`), regenerated all 15 GGUF rows, and noted whitespace-separated `word_count` |
| `AUD-S3-018` | High | Original quality eval (`stage3_quality_evaluation_results.json`) used heuristic substrings, rewarded `<think>` prompt echo & fenced JSON, and conflated `160`-token truncation with failure | **RESOLVED (HISTORICAL PRESERVED + V2 RE-EVAL)** | Original labeled `HEURISTIC_SCREENING — NOT A VALIDATED QUALITY RANKING`; added `re_evaluate_stage3_quality.py` -> `stage3_quality_reevaluation_v2.json` (`LENGTH_CENSORED`, sandboxed `Q-COD-01`, strict raw JSON `Q-TOL-01`) |
| `AUD-S3-019` | Medium | Benchmark report omitted median/range variability and stated DDR4-2133 bandwidth saturation as causal fact without hardware counters | **RESOLVED** | Added exact median & `[min, max]` ranges from raw JSON; reclassified DDR4-2133 saturation as a likely explanation / hypothesis |
| `AUD-S3-020` | Medium | Specialist report lacked transparency on `silence_1s.wav` (`8,000` samples @ 16 kHz = `0.5s` silence), lack of continuous `2,000 MB` RAM polling in `run_stage3_specialists.py`, and smoke-test scope | **RESOLVED** | Documented `0.5s` synthetic silence mismatch, pre-run-only RAM gating in specialists, and strict smoke-test / compatibility-only classifications |
| `AUD-S3-021` | High | `eval_code_in_sandbox()` in `re_evaluate_stage3_quality.py` executed model-generated Python in a normal local Windows subprocess without OS/filesystem/network/privilege isolation | **RESOLVED (RECLASSIFIED — NOT RE-EXECUTED)** | Reclassified both `Q-COD-01` passes (`SmolLM2-1.7B`, `qwen2.5-coder-3b`) in `stage3_quality_reevaluation_v3.json` as `LOCAL_SUBPROCESS_TEST_PASS — NOT SANDBOX-VERIFIED`; historical v2 JSON preserved |
| `AUD-S3-022` | Medium | Residual v2 quality-evaluator weaknesses (`Q-RSN-01` substring `"carol"`, `Q-MTH-01` literal `36` regex, `Q-GEN-01` keyword screen, `Q-LNG-01` script-only, `Q-TOL-01` vs live execution) | **RESOLVED (RECLASSIFIED)** | Reclassified v2/v3 dataset as `LIMITED POST-LOG STRUCTURAL AND RULE-BASED EVALUATION — NOT A VALIDATED QUALITY BENCHMARK`; added per-dimension classifications in `stage3_quality_reevaluation_v3.json`; no overall ranking computed |
| `AUD-S3-023` | Medium | `parse_log()` regex failed to extract `gen_tokens` (`null` in v2) because `llama-cli b13024` logs omit token counts (`[ Prompt: X t/s | Generation: Y t/s ]`) | **RESOLVED** | Recorded `gen_tokens: "TOKEN_COUNT_UNAVAILABLE"` in `stage3_quality_reevaluation_v3.json`; retained directly verifiable `UNCLOSED_THINKING_TRUNCATION` evidence without inventing token counts |
| `FIND-S3-001` | Medium | Initial missing runtime (resolved by Stage 3 portable `b13024`) | **RESOLVED** | `03_TOOLS/STAGE_03_LLAMA_CPP_PORTABLE/` |
| `FIND-S3-002` | High | `Qwen2.5` (`2` KV heads) vs `Qwen3` (`8`) vs `SmolLM2` (`32`) KV divergence | **RESOLVED** | Confirmed live (`Qwen2.5-1.5B` `2.18 t/s` @ `d=4096`) |
| `FIND-S3-004` | Medium | `Qwen3-0.6B-tools` provenance `UNVERIFIED`; `flux-2-klein-4b` missing VAE/TE | **OPEN (ACCEPTED RISK)** | Inherited from Stage 2; `flux-2` `NOT TESTABLE` |
| `FIND-S3-005` | Medium | `-t 2` matched or beat `-t 4` on mean `tg32` for 7/9 models (DDR4-2133 saturation hypothesized) | **RESOLVED** | `stage3_live_benchmark_results.json` |
| `FIND-S3-006` | Low | Qwen3 `<think>` blocks exhausted `160`-token cap (`LENGTH_CENSORED`) | **OPEN** | `stage3_quality_reevaluation_v2.json` |

## 2. Explicit Remaining Limitations
- **Quality Benchmark:** Historical `stage3_quality_evaluation_results.json` is `HEURISTIC_SCREENING — NOT A VALIDATED QUALITY RANKING`; `v2.0`/`v3.0` post-log re-evaluation is `LIMITED POST-LOG STRUCTURAL AND RULE-BASED EVALUATION — NOT A VALIDATED QUALITY BENCHMARK` (Python `Q-COD-01` passes are `LOCAL_SUBPROCESS_TEST_PASS — NOT SANDBOX-VERIFIED`; `gen_tokens` is `TOKEN_COUNT_UNAVAILABLE`; `Q-LNG-01` non-repetitive outputs are `NOT_VALIDATED_SEMANTIC`; Qwen3 `UNCLOSED_THINKING_TRUNCATION` outputs are unassessed at higher token caps).
- **ASR (`Qwen3-ASR-0.6B`):** Audio-path compatibility only (`0.5s` synthetic silence `silence_1s.wav` encoded in `505 ms`); **real speech WER remains `NOT TESTED`**.
- **Vision (`Qwen2.5-VL-3B`) & Embeddings (`qwen3-embedding-0.6b`):** Minimal synthetic smoke tests only (one 64x64 PNG; one related + one unrelated pair).
- **Tool Calling:** Structured JSON generation tested (`Q-TOL-01`); live tool execution loop remains **`NOT TESTED`**.
- **Image Generation (`flux-2-klein-4b`) & Extended Context (`>=8K`) / Stress Tests:** **`NOT TESTABLE`** / **`NOT TESTED`**.

# Stage 03 — Findings and Limitations

## 1. Core Technical Findings
1. **`FIND-S3-001` (Medium — Missing Inference Runtime):** No GGUF inference runtime is installed on the host. Live benchmarks remain `NOT TESTED` pending user approval.
2. **`FIND-S3-002` (High — KV-Cache Architectural Divergence):** `Qwen2.5` (`2` KV heads: `112 MiB` FP16 / `59.5 MiB` Q8_0 @ 4K) is **4x** more KV-memory-efficient than `Qwen3` (`8` KV heads: `448 MiB` FP16 / `238 MiB` Q8_0 @ 4K) and **6.86x** more efficient than `SmolLM2-1.7B` (`32` KV heads MHA: `768 MiB` FP16 / `408 MiB` Q8_0 @ 4K).
3. **`FIND-S3-003` (Medium — Advertised vs. Usable Context):** `Phi-4-mini` (`131K`) and `Qwen2.5-VL` (`128K`) cannot allocate max contexts on `16 GB` RAM (`Phi-4-mini` 128K FP16 KV alone = `16 GiB`).
4. **`FIND-S3-004` (Inherited Stage 2 Findings):** `Qwen3-0.6B-tools` provenance remains `UNVERIFIED`; `flux-2-klein-4b` lacks VAE/TE and is `NOT TESTABLE ON CURRENT HARDWARE`.

## 2. Independent Audit Findings & Resolution Status (2026-12-06)

| Audit ID | Severity | Finding | Resolution Status |
|---|---|---|---|
| `AUD-S3-001` | High | `Q8_0` KV cache originally used `1` B/elem instead of `34/32` B/elem (`34` bytes per `32` elements) | **RESOLVED** — Recalculated in `extract_stage3_gguf_details.py` & all docs (`59.5`, `76.5`, `238`, `272`, `306`, `408` MiB @ 4K); added embedding/multimodal caveats |
| `AUD-S3-002` | High | `Qwen3-4B` admission (`5.5 GiB`) could breach `2,000 MB` free RAM floor at `3.8 GiB` peak | **RESOLVED** — Raised `Qwen3-4B` admission to **`>= 6.5 GiB`** free RAM; explicit thresholds set for all size tiers |
| `AUD-S3-003` | Medium | `llama-bench` uses `-d` for context depth, not `-c` | **RESOLVED** — Verified `b13024` `tools/llama-bench/README.md`; separated `llama-bench -d` from `llama-cli -c` |
| `AUD-S3-004` | Medium | Capability coverage vs. 4-model priority subset unclear | **RESOLVED** — Reconciled all 7 capability categories in `STAGE_03_BENCHMARK_RESULTS.md` (`NOT TESTED` clearly marked) |
| `AUD-S3-005` | Medium | Original `inspect_gguf.py` hardcoded write to Stage 2 evidence path | **RESOLVED** — Preserved original as historical evidence (not executed); added `inspect_gguf_safe.py` with explicit CLI paths & Stage 2 write-protection |
| `AUD-S3-006` | Medium | Tied embeddings inferred from tensor count; `qwen3-embedding` counted in tool templates | **RESOLVED** — Added full tensor-name scan (`stage3_tensor_flags.json`) for `output.weight` & excluded `qwen3-embedding` from generative tool-calling |
| `AUD-S3-007` | Low | `llama.cpp` `b13024` GitHub pre-release status not disclosed | **RESOLVED** — Documented `b13024` rolling pre-release vs. `v1.1.x` source-only library releases |
| `AUD-S3-008` | Low | 3 JSON file sizes differed on GitHub vs. local manifest due to `CRLF`→`LF` | **RESOLVED** — Documented `CRLF`→`LF` normalization in `ARCHIVE_VERIFICATION_REPORT.md` |
| `AUD-S3-009` | High | `ARCHIVE_VERIFICATION_REPORT.md` wrote `3,654 - 97 = 3,554` instead of `3,557` (UTF-8 BOM stripped on re-encode) | **RESOLVED** — Corrected arithmetic (`3,654 - 97 = 3,557`), explained 3-byte UTF-8 BOM (`EF BB BF`) preservation, and verified exact Git blob SHA-256 (`209407DBA0F7E56DADA259606686EB43E8778E6B70DB1AAA7BDB8E571493C242`) |
| `AUD-S3-010` | Medium | `STAGE_03_TOKENIZER_AND_CONTEXT_RESEARCH.md` still counted `12` tool-template models | **RESOLVED** — Separated into **11 generative tool-template candidates** + **1 embedding model** (`qwen3-embedding-0.6b-q8_0.gguf`, non-generative); tool-calling marked `NOT TESTED` |
| `AUD-S3-011` | Medium | Absence of `output.weight` in GGUF treated as definitive proof of tied embeddings | **RESOLVED** — Added 4 explicit statuses (`separate_output_tensor_present`, `output_tensor_absent_tied_inferred`, `tied_confirmed_by_official_config`, `unknown_or_unresolved`) backed by pinned HF `config.json` (`tie_word_embeddings`) revisions |
| `AUD-S3-012` | Medium | Multilingual Hindi/Hinglish token efficiency stated without live tokenizer measurements | **RESOLVED** — Qualified observed GGUF vocab vs. official docs vs. hypotheses, marked measured fertility `NOT TESTED`, and added a 4-sample reproducible tokenizer test spec |
| `AUD-S3-013` | Medium | Broad organization-level links in evidence register without pinned revisions or claim status | **RESOLVED** — Replaced org links with individual HF model cards, pinned `config.json` revision SHAs, dates, retrieval dates, and explicit claim epistemic statuses |

# RYUJIN — Stage 03 Final Source and Evidence Register

**Retrieval / Execution Date:** `2026-12-06`

1. **Runtime Binary:** `ggml-org/llama.cpp` `b13024` (`1.1.1-dev`, commit `2ed8d0971`, pre-release) — https://github.com/ggml-org/llama.cpp/releases/tag/b13024 (`llama-b13024-bin-win-cpu-x64.zip`, `25,631,335` bytes, SHA-256 `d081e58e8c7428774e6bb512cc0c68f35bb274c145e49186369edb1ddba7364a`). **Status:** Officially Documented + Directly Observed.
2. **Machine-Readable Stage 3 Evidence (`02_RESEARCH_AND_REFERENCES\STAGE_03_REFERENCES\`):**
   - `stage3_environment_snapshot.json` (Directly Observed)
   - `stage3_live_benchmark_results.json` & `.csv` (Directly Observed — `TESTED`)
   - `stage3_quality_evaluation_results.json` (Historical `HEURISTIC_SCREENING — NOT A VALIDATED QUALITY RANKING`)
   - `stage3_quality_reevaluation_v2.json` (Historical `v2.0` post-log re-evaluation; preserved)
   - `stage3_quality_reevaluation_v3.json` (Directly Observed — `LIMITED POST-LOG STRUCTURAL AND RULE-BASED EVALUATION — NOT A VALIDATED QUALITY BENCHMARK`, `AUD-S3-021`–`AUD-S3-023`)
   - `stage3_tokenizer_fertility_results.json` & `.csv` (Directly Observed — `TESTED` across 15 GGUFs)
   - `stage3_specialist_evaluation_results.json` (Directly Observed — minimal smoke tests / ASR audio-path compat only)
   - `stage3_benchmark_manifest.json` (Directly Observed SHA-256 manifest)
   - `stage3_arch_kv_analysis.json`, `stage3_tensor_flags.json`, `ARCHIVE_VERIFICATION_REPORT.md` (Directly Observed / Calculated)
3. **Pinned Official Hugging Face Model Cards & `config.json` Revisions:** Preserved in `01_STAGE_DOCUMENTATION\STAGE_03_MODEL_REVERSE_ENGINEERING\STAGE_03_SOURCE_AND_EVIDENCE_REGISTER.md`.

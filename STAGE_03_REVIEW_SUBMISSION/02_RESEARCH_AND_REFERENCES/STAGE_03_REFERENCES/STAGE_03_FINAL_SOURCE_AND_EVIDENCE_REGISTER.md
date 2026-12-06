# RYUJIN — Stage 03 Final Source and Evidence Register

**Retrieval / Execution Date:** `2026-12-06`

1. **Runtime Binary:** `ggml-org/llama.cpp` `b13024` (`1.1.1-dev`, commit `2ed8d0971`, pre-release) — https://github.com/ggml-org/llama.cpp/releases/tag/b13024 (`llama-b13024-bin-win-cpu-x64.zip`, `25,631,335` bytes, SHA-256 `d081e58e8c7428774e6bb512cc0c68f35bb274c145e49186369edb1ddba7364a`). **Status:** Officially Documented + Directly Observed.
2. **Machine-Readable Stage 3 Live Evidence (`02_RESEARCH_AND_REFERENCES\STAGE_03_REFERENCES\`):**
   - `stage3_environment_snapshot.json` (Directly Observed)
   - `stage3_live_benchmark_results.json` & `.csv` (Directly Observed)
   - `stage3_quality_evaluation_results.json` (Directly Observed)
   - `stage3_tokenizer_fertility_results.json` & `.csv` (Directly Observed)
   - `stage3_specialist_evaluation_results.json` (Directly Observed)
   - `stage3_benchmark_manifest.json` (`123` artifacts with SHA-256 hashes — Directly Observed)
   - `stage3_arch_kv_analysis.json`, `stage3_tensor_flags.json`, `ARCHIVE_VERIFICATION_REPORT.md` (Directly Observed / Calculated)
3. **Pinned Official Hugging Face Model Cards & `config.json` Revisions:** Inherited and preserved verbatim from `01_STAGE_DOCUMENTATION\STAGE_03_MODEL_REVERSE_ENGINEERING\STAGE_03_SOURCE_AND_EVIDENCE_REGISTER.md` (13 official repos with exact commit SHAs and `tie_word_embeddings` values).

# RYUJIN — Stage 03 Final Documentation Index

## 1. Original 20 Stage 3 Deliverables (`01_STAGE_DOCUMENTATION\STAGE_03_MODEL_REVERSE_ENGINEERING\`)
Preserved and synchronized (`STAGE_03_EXECUTION_PLAN.md` through `STAGE_03_DOCUMENTATION_INDEX.md`).

## 2. Final Stage 3 Reports (`02_RESEARCH_AND_REFERENCES\STAGE_03_REFERENCES\`)
1. `STAGE_03_FINAL_COMPLETION_REPORT.md`
2. `STAGE_03_FINAL_VALIDATION_REPORT.md`
3. `STAGE_03_FINAL_BENCHMARK_REPORT.md`
4. `STAGE_03_FINAL_MODEL_COMPARISON_MATRIX.md`
5. `STAGE_03_FINAL_RESOURCE_AND_STABILITY_REPORT.md`
6. `STAGE_03_FINAL_TOKENIZER_FERTILITY_REPORT.md`
7. `STAGE_03_FINAL_FINDINGS_AND_LIMITATIONS.md`
8. `STAGE_03_FINAL_SOURCE_AND_EVIDENCE_REGISTER.md`
9. `STAGE_03_FINAL_DOCUMENTATION_INDEX.md`
10. `STAGE_03_FINAL_PUBLICATION_REPORT.md`
11. `STAGE_03_FINAL_DOCUMENTATION_CORRECTION_REPORT.md`
12. `ARCHIVE_VERIFICATION_REPORT.md`
13. `STAGE_03_PORTABLE_BENCHMARK_PLAN.md`

## 3. Machine-Readable Evidence & Scripts (`02_RESEARCH_AND_REFERENCES\STAGE_03_REFERENCES\`)
- `stage3_environment_snapshot.json`
- `stage3_live_benchmark_results.json` & `.csv`
- `stage3_quality_evaluation_results.json` *(historical `HEURISTIC_SCREENING`)*
- `stage3_quality_reevaluation_v2.json` *(historical `v2.0` post-log re-evaluation; preserved)*
- `stage3_quality_reevaluation_v3.json` *(read-only `v3.0` post-log classification, `AUD-S3-021`–`AUD-S3-023`)*
- `stage3_tokenizer_fertility_results.json` & `.csv`
- `stage3_specialist_evaluation_results.json`
- `stage3_benchmark_manifest.json`
- `stage3_arch_kv_analysis.json`, `stage3_tensor_flags.json`
- `scripts/run_stage3_benchmarks.py`, `run_stage3_quality_eval.py`, `re_evaluate_stage3_quality.py`, `build_quality_reevaluation_v3.py`, `run_stage3_tokenizer_fertility.py`, `run_stage3_specialists.py`, `inspect_gguf_safe.py`, `extract_stage3_gguf_details.py`, `inspect_gguf.py` *(historical — preserved unexecuted)*
- `logs/` (raw `llama-bench`, `llama-cli`, `llama-completion`, `llama-server`, and `llama-mtmd-cli` logs)

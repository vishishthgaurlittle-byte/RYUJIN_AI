# STAGE 04 — Independent Audit Report (Second-Pass Technical Audit)

**Final Audit Verdict:** **`PASS WITH MINOR FINDINGS`**

| Audit ID | Severity | Description | Evidence / Impact | Correction / Status |
|---|---|---|---|---|
| `AUD-S4-001` | Medium | `Qwen2.5-1.5B` (`TIES`) init vs. `RYUJIN-Core-1.6B` (`QK-Norm` + `200K` vocab) cannot both be used simultaneously without re-initializing attention norms & embeddings | Clarified in `STAGE_04_FINAL_MODEL_CREATION_BLUEPRINT.md` (Path 1 `TIES` Qwen2.5-1.5B init vs. Path 2 fresh/continued-pretrain `QK-Norm` + `200K` vocab) | **RESOLVED** |
| `AUD-S4-002` | High | `Qwen2.5-VL-3B-Instruct` carries **Qwen Research License** (non-commercial) & `Qwen3-0.6B-tools` is `UNVERIFIED` | Excluded `Qwen3-0.6B-tools` from all transfer/distillation; isolated `Qwen2.5-VL-3B` as optional research-only local specialist | **RESOLVED (ACCEPTED RISK)** |
| `AUD-S4-003` | Medium | `stage4_tensor_forensics.json` confirms local GGUFs are quantized (`Q4_K`/`Q3_K`/`Q8_0`) and lack BF16 Safetensors | Explicitly documented that upstream BF16 Safetensors must be fetched under future Stage 5+ authorization before any `TIES` merge | **RESOLVED** |
| `AUD-S4-004` | Low | `Qwen3-ASR-0.6B` real speech WER remains `NOT TESTED` from Stage 3 | Preserved transparently in specialist integration & evaluation framework | **OPEN (ACCEPTED LIMITATION)** |

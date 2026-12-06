# STAGE 04 — Execution Plan & Governance Matrix

## 1. Prerequisite Verification
- **Stage 0:** `ACCEPTED`
- **Stage 1:** `ACCEPTED`
- **Stage 2:** `ACCEPTED`
- **Stage 3:** `ACCEPTED (WITH DOCUMENTED LIMITATIONS)` — Review commit `d63700e4d168a78bf3cd0ccc4b026e6632c563c5` on `stage-03/review-submission`.
- **Stage 4:** `AUTHORIZED (RESEARCH, FORENSICS & BLUEPRINT ONLY)`

## 2. Workstream Execution Order (Phases A–E)
- **Phase A (Model Understanding):** Inventory reconciliation (`19` GGUFs → `13` underlying model checkpoints/architectures), deep neural forensics, neural map reconstruction, tensor analysis, provenance.
- **Phase B (Reengineering & Transfer):** Architecture reproduction/modification, tensor compatibility matrix, weight transfer & merging research, multi-teacher knowledge distillation, specialist integration.
- **Phase C (Original RYUJIN Design):** Architecture candidates, unified vs. hybrid comparison, original RYUJIN neural architecture specification, original personality & identity engineering, tokenizer & data engineering.
- **Phase D (Training & Deployment):** Training pipeline, compute feasibility (local vs. external GPU), local CPU deployment budgets, evaluation framework, licensing/provenance/security registers.
- **Phase E (Final Blueprint & Audit):** Final model creation blueprint, validation report, independent second-pass audit, completion report, GitHub publication to `stage-04/review-submission`.

## 3. Authorization Matrix
| Activity | Permitted in Stage 04? |
|---|---|
| Read-only GGUF/tensor/config inspection & calculations | **YES** |
| Architecture, personality, dataset, training & eval blueprint design | **YES** |
| Modifying GGUFs, merging checkpoints, training/LoRA, downloading models/datasets, installing packages, executing model-generated code, Stage 05 | **NO (SEPARATE AUTHORIZATION REQUIRED)** |

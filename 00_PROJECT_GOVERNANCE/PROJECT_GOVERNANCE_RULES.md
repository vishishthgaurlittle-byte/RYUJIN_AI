# RYUJIN — Project Governance Rules

**Project:** RYUJIN  
**Document Version:** 1.0.0 (Stage 0)  
**Date:** 2026-12-06  
**Authority:** User (Project Owner)

---

## 1. Purpose

This document establishes mandatory governance, authorization, verification, and documentation rules for all 18 stages of RYUJIN.

## 2. Stage-Gating & Authorization Rules

1. **Single-Stage Authorization:** Work only within the currently authorized stage. Present authorization is strictly **Stage 0**.
2. **No Automatic Advancement:** Completing Stage $N$ does **not** authorize starting Stage $N+1$.
3. **Recommendations Are Not Approvals:** Proposing next steps or technical options does not grant permission to execute them.
4. **No Implied Consent:** Never assume approval from user silence.
5. **Build Signal Rule:** The exact phrase `building start` authorizes starting the build process for the explicitly named scope/stage only; it does not grant blanket authorization for all subsequent stages.
6. **Destructive / External Actions:** Always obtain explicit user approval before deleting/overwriting user data, modifying system/global environment settings, installing system-wide software, or publishing to external services.

## 3. Epistemic & Verification Discipline

1. **State Separation:** Every requirement, decision, and deliverable must explicitly use one of: `PROPOSED`, `RESEARCHED`, `APPROVED`, `IMPLEMENTED`, `TESTED`, `VERIFIED`, or `UNRESOLVED`.
2. **No False Claims:** Never claim a component is implemented when it is only documented, and never report a check as `PASS` unless executed and observed.
3. **No Fabricated Evidence:** Never invent benchmark numbers, file hashes, or inventory counts. User-reported inventories (such as `A:\MASTER AI\Models\`) must be marked *user-reported* until independently audited in Stage 2.
4. **Unresolved Questions:** Mark unresolved architectural or product questions explicitly in `ASSUMPTIONS_AND_OPEN_QUESTIONS.md` and `DECISION_REGISTER.md`.

## 4. Data Preservation & Security Rules

1. **Preserve Existing Data:** Never delete, overwrite, rename, or move existing user files or model weights (`A:\MASTER AI\Models\`) without explicit authorization.
2. **Credential Hygiene:** Never commit passwords, API keys, tokens, `.env` secrets, or personal data to version control or external repositories.
3. **Safe Execution Boundaries:** Never execute untrusted binaries, unknown scripts, or installers during research/audit stages unless explicitly authorized in an isolated environment.
4. **Security Visibility:** Every stage must carry forward security, privacy, and licensing constraints.

## 5. Documentation & Traceability Rules

1. **Cross-Reference Consistency:** All registers (`MASTER_REQUIREMENTS_SPECIFICATION.md`, `MASTER_ROADMAP.md`, `DECISION_REGISTER.md`, `RISK_REGISTER.md`) must stay synchronized.
2. **No Silent Requirement Edits:** Approved requirements may only be modified through `CHANGE_CONTROL_POLICY.md`.
3. **Stage Artifacts:** Every stage must produce an execution plan, completion report, validation report, and documentation index under `01_STAGE_DOCUMENTATION\`.

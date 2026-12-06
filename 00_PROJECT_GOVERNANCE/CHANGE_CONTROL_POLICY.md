# RYUJIN — Change Control Policy

**Project:** RYUJIN  
**Document Version:** 1.0.0 (Stage 0)  
**Date:** 2026-12-06

---

## 1. Purpose

To prevent scope creep, silent requirement drift, and unauthorized architectural pivots by requiring formal change requests (CRs) for any modification to approved RYUJIN baselines.

## 2. Controlled Baselines

The following artifacts are subject to change control once approved by the User:
- `MASTER_PROJECT_CHARTER.md` (vision, identity, scope, non-goals)
- `MASTER_REQUIREMENTS_SPECIFICATION.md` (all `RYJ-*` requirements)
- `MASTER_ARCHITECTURE_VISION.md` (subsystem boundaries and data/control flows)
- `MASTER_ROADMAP.md` (18-stage sequence, gates, and acceptance criteria)
- `DECISION_REGISTER.md` (any `APPROVED` decision)

## 3. Change Request Workflow

1. **Identify & Document:** Record the proposed change, affected document IDs/requirement IDs, rationale, hardware/schedule/security impact, and alternatives.
2. **Impact Analysis:** Check cross-references across Requirements, Architecture, Roadmap, and Risk Register.
3. **User Review:** Present the Change Request clearly to the User with status `PROPOSED`.
4. **Explicit Approval Gate:** The User must explicitly approve, reject, or defer the Change Request. Silence equals non-approval.
5. **Baseline Update:** Upon approval, update the affected documents, increment document version numbers, and log the change in `DECISION_REGISTER.md`.

## 4. Emergency / Blocking Changes

If a technical or hardware constraint discovered during an authorized stage makes an approved requirement infeasible, work on the affected requirement must pause and a Change Request must be raised immediately rather than silently altering the requirement.

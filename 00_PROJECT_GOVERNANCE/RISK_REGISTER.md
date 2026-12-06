# RYUJIN — Risk Register

**Project:** RYUJIN  
**Document Version:** 1.0.0 (Stage 0)  
**Date:** 2026-12-06

| Risk ID | Category | Risk Description | Likelihood | Impact | Mitigation Strategy | Owner | Status |
|---|---|---|---|---|---|---|---|
| `RSK-001` | Hardware | **16 GB RAM / CPU-Only Bottleneck:** i3-6100T (2C/4T, 0 GB VRAM) causes OOM, swap thrashing, or unusable latency on 4B+ or multimodal models. | High | High | Sequential specialist model loading/unloading; prefer Q3/Q4 quantized small models; benchmark empirically in Stage 3. | Principal Architect | `OPEN` |
| `RSK-002` | Model | **Unverified Model Inventory:** User-reported 19 models in `A:\MASTER AI\Models\` may be incomplete, corrupt, or incompatible. | Medium | Medium | Perform read-only Stage 2 hash & GGUF header audit before Stage 3 benchmarking. | AI Research Director | `OPEN` |
| `RSK-003` | Technical | **Premature Architecture Lock-In:** Committing to a framework or custom model architecture before Stage 3 data. | Medium | High | Keep technology choices `UNRESOLVED` in `DECISION_REGISTER.md` until Stage 4/6/16 gates. | Principal Architect | `OPEN` |
| `RSK-004` | Data / Training | **Local Pretraining Infeasibility:** Attempting from-scratch training locally stalls project or damages host stability. | High | High | Separate local inference from optional remote GPU training (`RYJ-HW-003`). | AI Research Director | `OPEN` |
| `RSK-005` | Licensing | **Copyleft / Commercial License Contamination:** Mixing AGPL-3.0 (Jan), GPL-3.0 (ComfyUI), Modified Apache-2.0 (Dify), or Dual Commercial (Flowise) code into RYUJIN. | Medium | High | Enforce clean-room UI/architecture research (`RESEARCH_POLICY.md`) and Stage 16/17 provenance audits. | Governance Auditor | `OPEN` |
| `RSK-006` | Security | **Runaway Computer Control:** Autonomous mouse/keyboard/terminal actions cause unintended file deletion or system changes. | Medium | Critical | Mandatory Policy & Approval Gateway (`RYJ-SEC-002`), UIA-first selectors, dry-run modes, and hardware kill-switch. | Security Lead | `OPEN` |
| `RSK-007` | Privacy | **Unencrypted Memory / Secret Exposure:** Persistent memory or OAuth tokens stored in plaintext or leaked to Git. | Medium | Critical | Encrypt memory & secrets at rest (`RYJ-SEC-001`); run secret scans before every commit (`RYJ-SEC-005`). | Security Lead | `OPEN` |
| `RSK-008` | Platform Policy | **Social API Restrictions & Account Bans:** Unofficial scraping or unapproved automated posting triggers platform bans. | High | High | Use official APIs only (`RYJ-SEC-004`), enforce human approval for outbound posts, and audit ToS per platform in Stage 13. | Integration Lead | `OPEN` |
| `RSK-009` | Integration | **Third-Party Plugin Instability:** Faulty MCP/native plugins crash RYUJIN or exfiltrate data. | Medium | High | Least-privilege permission manifests and process/sandbox isolation (`RYJ-SEC-003`). | Plugin Architect | `OPEN` |
| `RSK-010` | Maintenance | **Scope Creep Across 18 Stages:** Attempting to build too many P2 features before P0 core intelligence works. | High | Medium | Enforce strict stage gates (`RYJ-GOV-001`) and P0 -> P1 -> P2 prioritization. | Program Manager | `OPEN` |
| `RSK-011` | Project | **Single-Operator Bandwidth:** 18-stage ecosystem requires sustained disciplined execution over many sessions. | Medium | Medium | Atomic stage deliverables, clear validation reports, and clean handoff documentation at every gate. | User / Program Manager | `OPEN` |

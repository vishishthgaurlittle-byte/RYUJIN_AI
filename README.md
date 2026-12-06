# RYUJIN — Personal AI Ecosystem

**RYUJIN** is a long-term, independent, local-first personal AI ecosystem engineered for Windows across **6 phases and 18 gated stages**.

> [!IMPORTANT]
> **Governance & Stage Status (`AUD-REPO-001`):**
> - **Stage 0 (Requirements & Governance):** **ACCEPTED**
> - **Stage 1 (Research Environment & Reverse-Engineering Headquarters):** **ACCEPTED**
> - **Stage 2 (Existing Model & Resource Inventory Audit):** **ACCEPTED**
> - **Stage 3 (Model Reverse Engineering & Benchmarking):** **IN PROGRESS / NOT ACCEPTED** (Review package under `STAGE_03_REVIEW_SUBMISSION/`)
> - **Stage 4 (AI Architecture & Brain Design):** **NOT AUTHORIZED**
> - All requirements (`RYJ-*`), tool recommendations (`PROP-S1-*`), and architectural options (`DEC-002`–`DEC-008`) marked `PROPOSED` or `UNRESOLVED` remain unapproved until explicit stage authorization. Only `DEC-001` (project root) is approved.

---

## 1. Vision & Objectives

RYUJIN is designed to evolve into an independently engineered personal AI companion with its own AI brain strategy, persistent encrypted memory engine, autonomous agent orchestration, authorized Windows computer control, universal plugin/MCP ecosystem, visual workflow automation, official social/communication integrations, multimodal capabilities, and a clean-room desktop Command Center.

### Hardware-Aware, Local-First Philosophy
All architecture and research baselines are grounded in the target development workstation:
- **OS:** Windows 10 Home 64-bit (Build 19045)
- **CPU:** Intel Core i3-6100T (2 cores / 4 threads @ 3.20 GHz)
- **GPU:** Intel HD Graphics 530 (0 GB dedicated VRAM)
- **RAM:** 16 GB DDR4-2133 (~8.47 GiB free at idle observation)

Because of these constraints, RYUJIN prioritizes quantized local models, sequential specialist loading/unloading, zero-load `mmap` metadata inspection, and optional remote compute for heavy training.

---

## 2. Six-Phase, Eighteen-Stage Roadmap

| Phase | Stages | Focus |
|---|---|---|
| **Phase 1 — Research & Reverse Engineering** | Stages 0–3 | Governance, Research HQ, Model Inventory Audit, Benchmarking |
| **Phase 2 — Original AI Brain** | Stages 4–7 | AI Architecture, Datasets/Tokenizers, Inference Runtime, Core Persona |
| **Phase 3 — Memory & Agent Intelligence** | Stages 8–9 | Independent Encrypted Memory Engine, Personal AI Agent |
| **Phase 4 — Computer Intelligence, Plugins & Automation** | Stages 10–13 | Windows Control, Universal Plugins/MCP, Automation Studio, Social APIs |
| **Phase 5 — Multimodal & Learning** | Stages 14–15 | Vision/OCR/ASR/TTS/Voice, Evaluation Lab & Remote Training |
| **Phase 6 — Desktop Command Center & Release** | Stages 16–17 | Clean-Room Desktop UI, Security Hardening & Release |

See [MASTER_ROADMAP.md](00_PROJECT_GOVERNANCE/MASTER_ROADMAP.md) for all 18 stages, acceptance criteria, and approval gates.

---

## 3. Documentation Navigation

### Stage 0 — Governance & Baseline (`00_PROJECT_GOVERNANCE/`)
- [Master Project Charter](00_PROJECT_GOVERNANCE/MASTER_PROJECT_CHARTER.md)
- [Master Requirements Specification](00_PROJECT_GOVERNANCE/MASTER_REQUIREMENTS_SPECIFICATION.md)
- [Master Architecture Vision](00_PROJECT_GOVERNANCE/MASTER_ARCHITECTURE_VISION.md)
- [Master Roadmap (18 Stages)](00_PROJECT_GOVERNANCE/MASTER_ROADMAP.md)
- [Project Governance Rules](00_PROJECT_GOVERNANCE/PROJECT_GOVERNANCE_RULES.md)
- [Decision Register](00_PROJECT_GOVERNANCE/DECISION_REGISTER.md)
- [Risk Register](00_PROJECT_GOVERNANCE/RISK_REGISTER.md)
- [Assumptions & Open Questions](00_PROJECT_GOVERNANCE/ASSUMPTIONS_AND_OPEN_QUESTIONS.md)
- [Change Control Policy](00_PROJECT_GOVERNANCE/CHANGE_CONTROL_POLICY.md)
- [Stage 00 Documentation Index](01_STAGE_DOCUMENTATION/STAGE_00_REQUIREMENTS_AND_GOVERNANCE/STAGE_00_DOCUMENTATION_INDEX.md)

### Stage 1 — Research Environment & RE HQ (`01_STAGE_DOCUMENTATION/STAGE_01_RESEARCH_ENVIRONMENT/`)
- [Stage 01 Execution Plan](01_STAGE_DOCUMENTATION/STAGE_01_RESEARCH_ENVIRONMENT/STAGE_01_EXECUTION_PLAN.md)
- [Research Environment Architecture](01_STAGE_DOCUMENTATION/STAGE_01_RESEARCH_ENVIRONMENT/STAGE_01_RESEARCH_ENVIRONMENT_ARCHITECTURE.md)
- [Toolchain Catalogue (18-Column Matrix)](01_STAGE_DOCUMENTATION/STAGE_01_RESEARCH_ENVIRONMENT/STAGE_01_TOOLCHAIN_CATALOGUE.md)
- [Reverse-Engineering Tool Audit](01_STAGE_DOCUMENTATION/STAGE_01_RESEARCH_ENVIRONMENT/STAGE_01_REVERSE_ENGINEERING_TOOL_AUDIT.md)
- [AI Model & GGUF Research Tooling](01_STAGE_DOCUMENTATION/STAGE_01_RESEARCH_ENVIRONMENT/STAGE_01_AI_MODEL_RESEARCH_TOOLING.md)
- [Binary Analysis Research](01_STAGE_DOCUMENTATION/STAGE_01_RESEARCH_ENVIRONMENT/STAGE_01_BINARY_ANALYSIS_RESEARCH.md)
- [Antigravity Skills & MCP Audit](01_STAGE_DOCUMENTATION/STAGE_01_RESEARCH_ENVIRONMENT/STAGE_01_ANTIGRAVITY_SKILLS_AND_MCP_AUDIT.md)
- [Security & Isolation Policy](01_STAGE_DOCUMENTATION/STAGE_01_RESEARCH_ENVIRONMENT/STAGE_01_SECURITY_AND_ISOLATION_POLICY.md)
- [Hardware Resource Budget](01_STAGE_DOCUMENTATION/STAGE_01_RESEARCH_ENVIRONMENT/STAGE_01_RESOURCE_BUDGET.md)
- [Research Workflow](01_STAGE_DOCUMENTATION/STAGE_01_RESEARCH_ENVIRONMENT/STAGE_01_RESEARCH_WORKFLOW.md)
- [Source & Evidence Register](01_STAGE_DOCUMENTATION/STAGE_01_RESEARCH_ENVIRONMENT/STAGE_01_SOURCE_AND_EVIDENCE_REGISTER.md)
- [Stage 01 Decision Proposals](01_STAGE_DOCUMENTATION/STAGE_01_RESEARCH_ENVIRONMENT/STAGE_01_DECISION_PROPOSALS.md)
- [Stage 01 Completion Report](01_STAGE_DOCUMENTATION/STAGE_01_RESEARCH_ENVIRONMENT/STAGE_01_COMPLETION_REPORT.md)
- [Stage 01 Validation Report](01_STAGE_DOCUMENTATION/STAGE_01_RESEARCH_ENVIRONMENT/STAGE_01_VALIDATION_REPORT.md)
- [Stage 01 Documentation Index](01_STAGE_DOCUMENTATION/STAGE_01_RESEARCH_ENVIRONMENT/STAGE_01_DOCUMENTATION_INDEX.md)

### Research Policy & Publication Audit (`02_RESEARCH_AND_REFERENCES/`)
- [Research Policy](02_RESEARCH_AND_REFERENCES/RESEARCH_POLICY.md)
- [Stage 01 GitHub Publication Manifest](02_RESEARCH_AND_REFERENCES/STAGE_01_REFERENCES/STAGE_01_GITHUB_PUBLICATION_MANIFEST.md)
- [Pre-Publication Security Audit](02_RESEARCH_AND_REFERENCES/STAGE_01_REFERENCES/PRE_PUBLICATION_SECURITY_AUDIT.md)

---

## 4. Research & Security Principles

1. **Strict Stage Gating:** Completion of Stage $N$ never authorizes Stage $N+1$.
2. **Static-First & VM Isolation:** Never execute unknown binaries on the host; dynamic analysis requires an isolated VM with clean snapshots.
3. **Clean-Room IP Hygiene:** Study patterns and workflows without copying proprietary code, assets, or branding.
4. **Evidence-Based Claims:** All hardware specs, tool versions, and validation results are empirically observed; estimates are explicitly labeled.

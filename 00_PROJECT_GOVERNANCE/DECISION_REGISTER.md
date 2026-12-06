# RYUJIN — Decision Register

**Project:** RYUJIN  
**Document Version:** 1.0.0 (Stage 0)  
**Date:** 2026-12-06  
**Rule:** Do not fabricate approved decisions. Only decisions explicitly authorized by the User may be marked `APPROVED`.

| Decision ID | Topic | Options Considered | Current Status | Evidence | Rationale | Approval Authority | Date |
|---|---|---|---|---|---|---|---|
| `DEC-001` | Project Root Directory | `A:\MASTER AI\RYUJIN_AI\` | `APPROVED` (Mandated in Stage 0 Prompt) | Stage 0 Master Execution Prompt | Isolated project root preserving existing models and research tools | User | 2026-12-06 |
| `DEC-002` | Stage-Gated 18-Stage Governance Model | Continuous build vs. 18 gated stages | `PROPOSED` (Stage 0 Baseline) | `MASTER_ROADMAP.md`, `PROJECT_GOVERNANCE_RULES.md` | Prevents scope drift and premature implementation on constrained hardware | User | 2026-12-06 |
| `DEC-003` | Core AI Architecture & Training Strategy | LoRA/QLoRA, distillation, continued pretraining, custom architecture, from-scratch, or hybrid | `UNRESOLVED` (Deferred to Stage 4) | `MASTER_ARCHITECTURE_VISION.md` | Must be informed by Stage 2–3 empirical benchmarks on target hardware | User | 2026-12-06 |
| `DEC-004` | Local Inference Engine & Model Format | llama.cpp, ONNX Runtime, custom C++/Rust runtime, etc. | `UNRESOLVED` (Deferred to Stages 3 & 6) | Hardware constraints (i3-6100T, 16 GB RAM, 0 GB VRAM) | Requires empirical CPU/iGPU benchmarking first | User | 2026-12-06 |
| `DEC-005` | Memory Storage & Vector/FTS Backend | SQLite+FTS5/vec, embedded graph+vector store, etc. | `UNRESOLVED` (Deferred to Stage 8) | `RYJ-FR-003`, `RYJ-SEC-001` | Must support encryption at rest and low RAM overhead | User | 2026-12-06 |
| `DEC-006` | Automation Engine Architecture | Custom DAG, LangGraph, n8n/Node-RED/Activepieces-inspired | `UNRESOLVED` (Deferred to Stage 12) | `RYJ-FR-007` | Requires Stage 12 comparative evaluation & license review | User | 2026-12-06 |
| `DEC-007` | Desktop Command Center UI Framework | Tauri, Electron, native WinUI 3, web-backed desktop shell | `UNRESOLVED` (Deferred to Stage 16) | `RYJ-FR-010`, `RYJ-HW-001` | Must balance rich UI with low idle RAM on 16 GB Windows 10 host | User | 2026-12-06 |
| `DEC-008` | Remote Compute Provider for Heavy Training | Local-only vs. cloud GPU / rental compute | `UNRESOLVED` (Deferred to Stages 4 & 15) | `RYJ-HW-003` | Local i3-6100T cannot perform large-scale pretraining | User | 2026-12-06 |

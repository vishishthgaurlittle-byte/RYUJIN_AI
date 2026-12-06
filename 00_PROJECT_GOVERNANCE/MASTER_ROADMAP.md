# RYUJIN — Master Roadmap (18 Stages / 6 Phases)

**Project:** RYUJIN  
**Document Version:** 1.0.0 (Stage 0)  
**Date:** 2026-12-06  
**Governing Rule:** Completion of Stage $N$ never automatically authorizes Stage $N+1$. Each stage requires an explicit User approval gate.

---

## Phase 1 — Research and Reverse Engineering (Stages 0–3)

### Stage 0: Requirements and Governance *(Currently Authorized)*
1. **Objective:** Establish RYUJIN's project charter, requirements baseline, architecture vision, 18-stage roadmap, governance rules, and risk/decision registers.
2. **Scope:** Documentation-only governance foundation under `A:\MASTER AI\RYUJIN_AI\`.
3. **Detailed Workstreams:** Root initialization; Charter & Governance authoring; Requirements & Architecture definition; 18-stage Roadmap; Decision/Risk/Open Questions registers; Stage 0 validation.
4. **Technical Research Requirements:** Capture baseline hardware constraints (i3-6100T, 16 GB RAM, 0 GB VRAM) and user-reported model inventory without unverified claims.
5. **Dependencies:** None (root stage).
6. **Inputs:** Stage 0 Master Execution Prompt; target hardware specs; user-reported model list.
7. **Expected Deliverables:** All `00_PROJECT_GOVERNANCE\*`, `01_STAGE_DOCUMENTATION\STAGE_00_*\`, `02_RESEARCH_AND_REFERENCES\RESEARCH_POLICY.md`, `README.md`.
8. **Risks:** Premature tech lock-in; unverified assumptions treated as facts.
9. **Acceptance Criteria:** All 18 stages, 6 phases, unique requirement IDs, and validation checks pass internal consistency audit.
10. **Required Approval Gate:** Explicit User sign-off on Stage 0 deliverables and authorization for Stage 1.
11. **Explicit Out-of-Scope:** Stage 1 research, software downloads, installations, model audits, code implementation, or GitHub publication.

### Stage 1: Research Environment and Reverse-Engineering Headquarters
1. **Objective:** Verify and prepare isolated reverse-engineering and UI research tooling in `RE_Engineering_HQ` and `INTERFACE_RESEARCH_TOOLS`.
2. **Scope:** Tooling readiness, sandbox/VM isolation planning, and research workspace verification.
3. **Detailed Workstreams:** Verify REA/skills integration; audit research tool readiness; define isolated VM/sandbox procedures; establish research logging templates.
4. **Technical Research Requirements:** Validate Windows 10 Build 19045 compatibility and non-destructive inspection workflows.
5. **Dependencies:** Stage 0 approval.
6. **Inputs:** Stage 0 Governance & Research Policy; `RE_Engineering_HQ` & `INTERFACE_RESEARCH_TOOLS` audit baselines.
7. **Expected Deliverables:** Verified Research HQ readiness report, sandbox/isolation protocol, Stage 1 completion & validation reports.
8. **Risks:** Host contamination from executing untrusted artifacts; missing analysis engines (Ghidra/x64dbg).
9. **Acceptance Criteria:** All research tooling verified ready in isolation without host modification.
10. **Required Approval Gate:** Explicit User authorization to proceed to Stage 2.
11. **Explicit Out-of-Scope:** Model inference, application coding, or executing untrusted binaries on host.

### Stage 2: Existing Model and Resource Inventory Audit
1. **Objective:** Independently verify every file in `A:\MASTER AI\Models\` (19 user-reported items) read-only.
2. **Scope:** Read-only file existence, byte sizes, SHA-256 hashes, GGUF/quantization header inspection, and compatibility mapping.
3. **Detailed Workstreams:** Recursive inventory of `A:\MASTER AI\Models\`; GGUF metadata parsing (via REA/static tools); RAM footprint estimation; gap analysis.
4. **Technical Research Requirements:** Static header parsing only (no unpickling/arbitrary code execution); map each of the 19 models to candidate research roles (chat, coding, math, vision, ASR, embedding, image gen).
5. **Dependencies:** Stage 1 approval.
6. **Inputs:** `A:\MASTER AI\Models\`; Stage 0 user-reported inventory list.
7. **Expected Deliverables:** Verified Model Inventory Ledger, RAM/CPU feasibility matrix, Stage 2 reports.
8. **Risks:** Corrupt/incomplete model files; models exceeding 16 GB RAM ceiling (e.g., FLUX.2 Klein 4B Q8_0 + OS overhead).
9. **Acceptance Criteria:** 100% of `A:\MASTER AI\Models\` files hashed, header-inspected, and reconciled against the 19 reported items.
10. **Required Approval Gate:** Explicit User authorization to proceed to Stage 3.
11. **Explicit Out-of-Scope:** Modifying/moving/deleting model files, downloading new weights, or building runtime software.

### Stage 3: Model Reverse Engineering, Architecture Research, and Benchmarking
1. **Objective:** Benchmark and analyze existing local models on the target i3-6100T / 16 GB RAM host to establish empirical baselines.
2. **Scope:** Controlled CPU/iGPU inference benchmarks, prompt/tool-calling behavior, and architecture study of Qwen3, Qwen2.5, Phi-4-mini, SmolLM2, VL/ASR/Embedding, and FLUX.2 Klein.
3. **Detailed Workstreams:** Design reproducible benchmark harness; measure load time, peak RSS, tokens/sec, and quality; study transformer/GQA/MoE/tokenizer differences.
4. **Technical Research Requirements:** Empirical measurements only on actual target hardware; evaluate sequential load/unload latencies.
5. **Dependencies:** Stage 2 approval.
6. **Inputs:** Verified Stage 2 model inventory; hardware constraints.
7. **Expected Deliverables:** Empirical Benchmark Report, Architecture Comparative Study, Stage 3 reports.
8. **Risks:** Thermal throttling or OOM swap thrashing on 16 GB RAM; slow CPU-only throughput on 4B+ models.
9. **Acceptance Criteria:** Verified, reproducible benchmark metrics recorded for each feasible local model without OOM crashes.
10. **Required Approval Gate:** Explicit User authorization to enter Phase 2 (Stage 4).
11. **Explicit Out-of-Scope:** Training/fine-tuning models or building production RYUJIN subsystems.

---

## Phase 2 — Original AI Brain (Stages 4–7)

### Stage 4: Original RYUJIN AI Architecture Research and Design
1. **Objective:** Design RYUJIN's original AI brain architecture and long-term model development strategy.
2. **Scope:** Evaluate transformer vs. hybrid/SSM/MoE architectures, specialist routing, and training strategy (LoRA/QLoRA, distillation, continued pretraining, from-scratch, or hybrid).
3. **Detailed Workstreams:** Architecture trade-off study; specialist-vs-monolith routing design; remote vs. local compute split; formal architecture specification.
4. **Technical Research Requirements:** Must remain viable on 16 GB CPU host for inference while supporting optional remote GPU training.
5. **Dependencies:** Stage 3 approval.
6. **Inputs:** Stage 3 benchmark & architecture findings.
7. **Expected Deliverables:** RYUJIN AI Brain Architecture Specification, Model Strategy Decision Record, Stage 4 reports.
8. **Risks:** Over-ambitious architecture unrunnable on local hardware; premature commitment to unverified tech.
9. **Acceptance Criteria:** Architecture formally reviewed, hardware-validated on paper, and approved in `DECISION_REGISTER.md`.
10. **Required Approval Gate:** Explicit User approval of selected AI architecture & training strategy before Stage 5.
11. **Explicit Out-of-Scope:** Dataset collection, tokenizer training, or writing inference runtime code.

### Stage 5: Dataset Engineering and Tokenizer Research
1. **Objective:** Design RYUJIN's training/evaluation datasets, curation pipeline, and tokenizer strategy.
2. **Scope:** Synthetic/curated persona, reasoning, tool-calling, and memory-grounded datasets; tokenizer efficiency analysis.
3. **Detailed Workstreams:** Data schema & provenance rules; PII/license filtering; persona/reasoning dataset design; tokenizer vocabulary & compression benchmarking.
4. **Technical Research Requirements:** Strict license & copyright hygiene for all training corpora; reproducible data versioning.
5. **Dependencies:** Stage 4 approval.
6. **Inputs:** Approved Stage 4 AI Brain spec; `RESEARCH_POLICY.md`.
7. **Expected Deliverables:** Dataset Engineering Spec, Tokenizer Research Report, Data Governance Checklist, Stage 5 reports.
8. **Risks:** License contamination; low-quality synthetic data causing persona drift.
9. **Acceptance Criteria:** Dataset & tokenizer specifications validated against quality, privacy, and licensing criteria.
10. **Required Approval Gate:** Explicit User authorization to proceed to Stage 6.
11. **Explicit Out-of-Scope:** Large-scale model pretraining or runtime implementation.

### Stage 6: AI Inference Runtime and Resource Management
1. **Objective:** Engineer RYUJIN's local-first inference runtime with strict RAM budgeting and sequential specialist model loading/unloading.
2. **Scope:** Inference engine abstraction, model lifecycle manager, CPU thread/memory scheduler, and health telemetry.
3. **Detailed Workstreams:** Runtime core implementation; model load/evict scheduler; structured tool-call & streaming interfaces; OOM guardrails.
4. **Technical Research Requirements:** Must run reliably within 16 GB RAM on Windows 10 i3-6100T without swap thrashing.
5. **Dependencies:** Stage 4 & Stage 5 approvals (`building start` required for build).
6. **Inputs:** Approved AI Brain spec; Stage 3 benchmark baselines.
7. **Expected Deliverables:** Inference Runtime & Model Lifecycle Manager, memory-pressure test results, Stage 6 reports.
8. **Risks:** Memory leaks during repeated model swaps; slow cold-load latency from disk.
9. **Acceptance Criteria:** Sequential specialist model swapping passes stress tests within RAM ceiling.
10. **Required Approval Gate:** Explicit User authorization to proceed to Stage 7.
11. **Explicit Out-of-Scope:** Persistent memory engine, desktop automation, or GUI Command Center.

### Stage 7: Core Intelligence, Reasoning, and Personality
1. **Objective:** Implement RYUJIN's core reasoning loop, instruction following, tool-calling protocol, and consistent male "bro" companion persona.
2. **Scope:** Persona conditioning, reasoning/planning prompts or adapters, epistemic honesty & respectful disagreement behaviors.
3. **Detailed Workstreams:** Persona & style specification; reasoning/tool-call orchestration; evaluation suite for honesty, tone, and technical rigor.
4. **Technical Research Requirements:** Verify persona consistency across casual chat and deep technical problem-solving.
5. **Dependencies:** Stage 6 approval.
6. **Inputs:** Stage 6 inference runtime; Stage 0 identity spec; Stage 5 persona/eval datasets.
7. **Expected Deliverables:** Core Intelligence & Persona Engine, Persona Evaluation Report, Stage 7 reports.
8. **Risks:** Sycophancy; persona breaking under complex technical/tool-calling prompts.
9. **Acceptance Criteria:** Persona & reasoning evaluation suite passes all accuracy, tone, and honesty thresholds.
10. **Required Approval Gate:** Explicit User authorization to enter Phase 3 (Stage 8).
11. **Explicit Out-of-Scope:** Long-term memory persistence, OS control, or social integrations.

---

## Phase 3 — Memory and Agent Intelligence (Stages 8–9)

### Stage 8: Independent Memory Engine
1. **Objective:** Design and build RYUJIN's persistent, encrypted memory engine decoupled from model weights.
2. **Scope:** Short-term, long-term, episodic, semantic, procedural, project, and user-preference memory; retrieval, consolidation, correction, expiration, backup/recovery.
3. **Detailed Workstreams:** Memory schema & taxonomy; hybrid indexing/retrieval; consolidation & conflict resolution; encryption-at-rest & backup/restore.
4. **Technical Research Requirements:** Evaluate lightweight local storage/vector/FTS engines compatible with 16 GB RAM.
5. **Dependencies:** Stage 7 approval.
6. **Inputs:** Stage 7 Core Intelligence; `RYJ-FR-003`, `RYJ-SEC-001`.
7. **Expected Deliverables:** Independent Memory Engine, Encryption & Backup Audit, Retrieval Accuracy Report, Stage 8 reports.
8. **Risks:** Stale/contradictory memories; retrieval latency; unencrypted sensitive data.
9. **Acceptance Criteria:** Memory CRUD, consolidation, expiration, encryption, and backup/restore tests pass.
10. **Required Approval Gate:** Explicit User authorization to proceed to Stage 9.
11. **Explicit Out-of-Scope:** Modifying model weights per memory or desktop UI control.

### Stage 9: Personal AI Agent and Orchestration Engine
1. **Objective:** Build RYUJIN's goal-oriented agent capable of task decomposition, tool selection, state persistence, verification, and failure recovery.
2. **Scope:** Planner, task state machine, tool router, clarification prompts, approval gates, and transparent execution history.
3. **Detailed Workstreams:** Agent loop & state machine; policy/approval gateway integration; error recovery; execution trace logging.
4. **Technical Research Requirements:** Ensure bounded retries and zero silent destructive actions.
5. **Dependencies:** Stage 8 approval.
6. **Inputs:** Stage 7 Core Intelligence; Stage 8 Memory Engine; `RYJ-FR-004`, `RYJ-SEC-002`.
7. **Expected Deliverables:** Personal Agent Orchestrator, Approval Gateway, Execution Trace Schema, Stage 9 reports.
8. **Risks:** Infinite planning loops; unintended tool invocations without confirmation.
9. **Acceptance Criteria:** Multi-step planning, failure recovery, and approval-gate negative tests pass.
10. **Required Approval Gate:** Explicit User authorization to enter Phase 4 (Stage 10).
11. **Explicit Out-of-Scope:** Direct mouse/keyboard/Windows UI control, visual workflow studio, or social APIs.

---

## Phase 4 — Computer Intelligence, Plugins, and Automation (Stages 10–13)

### Stage 10: Windows Computer Intelligence and Control
1. **Objective:** Implement safe, authorized Windows 10/11 desktop, browser, file, terminal, and accessibility-tree interaction.
2. **Scope:** Screen observation, UI Automation (UIA), window/app detection, mouse/keyboard/clipboard/file/terminal/browser control with strict safeguards.
3. **Detailed Workstreams:** UIA & Accessibility Insights/WinApp CLI integration; Playwright browser bridge; permission & confirmation tiers; audit logging & kill-switch.
4. **Technical Research Requirements:** Prefer UIA/accessibility selectors over brittle coordinate clicking; validate on Windows 10 Build 19045.
5. **Dependencies:** Stage 9 approval.
6. **Inputs:** Stage 9 Agent & Approval Gateway; `INTERFACE_RESEARCH_TOOLS\01_`–`03_`, `06_`.
7. **Expected Deliverables:** Windows Computer Intelligence Module, Permission & Kill-Switch Audit, Stage 10 reports.
8. **Risks:** Runaway input loops; privilege escalation; fragile UI automation.
9. **Acceptance Criteria:** Isolated desktop/browser automation tests pass with 100% action logging and working kill-switch.
10. **Required Approval Gate:** Explicit User authorization to proceed to Stage 11.
11. **Explicit Out-of-Scope:** Bypassing OS security/UAC or unauthorized remote control.

### Stage 11: Universal Plugin and Integration Ecosystem
1. **Objective:** Build RYUJIN's modular plugin architecture supporting MCP, REST/GraphQL APIs, and native extensions.
2. **Scope:** Plugin manifest, discovery, install/uninstall, auth/secret vault, permission sandboxing, versioning, updates, and monitoring.
3. **Detailed Workstreams:** Plugin SDK & manifest spec; MCP host/client adapter; sandbox & permission enforcer; lifecycle manager.
4. **Technical Research Requirements:** Enforce least-privilege permissions and dependency isolation.
5. **Dependencies:** Stage 9 approval (and Stage 10 for UI-capable plugins).
6. **Inputs:** Stage 9 Agent & Approval Gateway; `RYJ-FR-006`, `RYJ-SEC-003`.
7. **Expected Deliverables:** Plugin Runtime & MCP Host, Sandbox Security Audit, Stage 11 reports.
8. **Risks:** Malicious/buggy third-party plugins leaking credentials or crashing host.
9. **Acceptance Criteria:** Plugin install/remove, MCP conformance, and sandbox isolation tests pass.
10. **Required Approval Gate:** Explicit User authorization to proceed to Stage 12.
11. **Explicit Out-of-Scope:** Specific social platform integrations (Stage 13) or full visual workflow studio UI (Stages 12/16).

### Stage 12: Automation Engine and Visual Workflow Studio
1. **Objective:** Research and build RYUJIN's workflow automation engine supporting triggers, conditions, loops, delays, schedules, webhooks, AI nodes, and human-approval nodes.
2. **Scope:** Execution engine + visual workflow graph model; evaluation of n8n, Node-RED, Activepieces, LangGraph, Dify, and Flowise patterns.
3. **Detailed Workstreams:** Engine comparative research; DAG/stateful workflow runtime; human-in-the-loop pause/resume; retry & execution history store.
4. **Technical Research Requirements:** Clean-room design informed by `10_ADDITIONAL_RESEARCH_TOOLS\02_DIFY`, `03_FLOWISE`, and `n8n` patterns.
5. **Dependencies:** Stage 11 approval.
6. **Inputs:** Stage 11 Plugin Ecosystem; `RYJ-FR-007`.
7. **Expected Deliverables:** Automation Engine, Workflow Architecture Decision Record, Stage 12 reports.
8. **Risks:** Unbounded loops exhausting CPU/RAM; missed webhook/schedule state on restart.
9. **Acceptance Criteria:** Deterministic workflow execution, pause-for-approval, retry, and history tests pass.
10. **Required Approval Gate:** Explicit User authorization to proceed to Stage 13.
11. **Explicit Out-of-Scope:** Full desktop Command Center UI styling (Stage 16).

### Stage 13: Social and Communication Intelligence
1. **Objective:** Integrate official APIs for WhatsApp, Instagram, Facebook, Messenger, Telegram, Discord, Gmail, LinkedIn, YouTube, X, and Reddit under strict approval controls.
2. **Scope:** Unified inbox aggregation, summarization, drafting, human-approved replies/publishing, scheduling, and analytics.
3. **Detailed Workstreams:** Per-platform official API & ToS feasibility audit; OAuth/credential vault integration; draft-and-approve pipeline; rate-limit handling.
4. **Technical Research Requirements:** Zero ToS/API bypasses; identify platforms requiring business verification or paid API tiers.
5. **Dependencies:** Stage 11 & Stage 12 approvals.
6. **Inputs:** Stage 11 Plugin Ecosystem; Stage 12 Automation Engine; `RYJ-FR-008`, `RYJ-SEC-004`.
7. **Expected Deliverables:** Platform Feasibility Matrix, Official Integration Adapters, Approval-Gate Audit, Stage 13 reports.
8. **Risks:** Platform API deprecations, restrictive review gates, or accidental unapproved posting.
9. **Acceptance Criteria:** Every enabled platform uses official APIs with mandatory outbound approval gates verified.
10. **Required Approval Gate:** Explicit User authorization to enter Phase 5 (Stage 14).
11. **Explicit Out-of-Scope:** Unofficial scraping, self-bots, or account automation violating platform policies.

---

## Phase 5 — Multimodal Intelligence and Learning (Stages 14–15)

### Stage 14: Multimodal Intelligence Engines
1. **Objective:** Integrate vision, screenshot understanding, OCR, ASR, TTS, natural voice interaction, and image/audio/video processing.
2. **Scope:** Multimodal pipelines tuned for sequential CPU/iGPU execution on 16 GB RAM (e.g., Qwen2.5-VL, Qwen3-ASR, lightweight TTS/OCR).
3. **Detailed Workstreams:** Vision/OCR pipeline; ASR + TTS voice loop; image generation feasibility on 16 GB host (e.g., FLUX.2 Klein limits); multimodal context fusion.
4. **Technical Research Requirements:** Measure exact RAM/latency for each multimodal specialist under sequential loading.
5. **Dependencies:** Stage 6 & Stage 10 approvals.
6. **Inputs:** Stage 6 Runtime; Stage 2/3 verified multimodal models; `RYJ-FR-009`.
7. **Expected Deliverables:** Multimodal Pipeline Engines, Voice Latency & RAM Report, Stage 14 reports.
8. **Risks:** High latency on CPU-only voice/image generation; RAM contention with LLM runtime.
9. **Acceptance Criteria:** Vision, OCR, ASR, and TTS pipelines pass accuracy and memory-ceiling tests.
10. **Required Approval Gate:** Explicit User authorization to proceed to Stage 15.
11. **Explicit Out-of-Scope:** Training large diffusion/multimodal models locally.

### Stage 15: Training, Learning, Evaluation, and Self-Improvement
1. **Objective:** Build RYUJIN's evaluation laboratory, feedback/correction loops, and optional remote compute training/fine-tuning orchestration.
2. **Scope:** Automated eval harnesses, regression benchmarks, safe learning from user corrections (via memory first, optional LoRA/QLoRA/distillation on remote compute).
3. **Detailed Workstreams:** Evaluation lab harness; dataset export from approved interactions; remote GPU job orchestration; model promotion gates.
4. **Technical Research Requirements:** Never auto-deploy untested weights; keep memory decoupled from weights.
5. **Dependencies:** Stage 5, Stage 7, Stage 8, Stage 14 approvals.
6. **Inputs:** Stage 5 Dataset Spec; Stage 7 Eval Suite; Stage 8 Memory Engine.
7. **Expected Deliverables:** Training & Evaluation Lab, Model Promotion Policy, Stage 15 reports.
8. **Risks:** Catastrophic forgetting; persona degradation; unexpected remote compute costs.
9. **Acceptance Criteria:** Reproducible eval pipeline and gated model-promotion workflow pass verification.
10. **Required Approval Gate:** Explicit User authorization to enter Phase 6 (Stage 16).
11. **Explicit Out-of-Scope:** Unsupervised autonomous self-modification of production weights.

---

## Phase 6 — Desktop Command Center and Release (Stages 16–17)

### Stage 16: RYUJIN Command Center and Interface Intelligence
1. **Objective:** Conduct clean-room UI/UX research across the 18 reference applications and design/build the original RYUJIN desktop Command Center.
2. **Scope:** Interface research, extraction, comparison, design system/tokens, and desktop UI covering all 13 Command Center views (Assistant, Conversations, Memory, Agent, Computer Control, Automation Studio, Plugins, Models, Training Lab, Social Hub, Telemetry, Security, Logs).
3. **Detailed Workstreams:** Clean-room UI research using `INTERFACE_RESEARCH_TOOLS`; RYUJIN design system & wireframes; desktop shell & view implementation; accessibility & Playwright/UIA testing.
4. **Technical Research Requirements:** Original code, assets, and branding only (`RYJ-NFR-004`); verify Accessibility Insights compliance.
5. **Dependencies:** Stages 7–15 approvals (or authorized UI research sub-stage).
6. **Inputs:** `INTERFACE_RESEARCH_TOOLS\` audit baseline; all backend subsystem APIs.
7. **Expected Deliverables:** UI Research Comparative Report, RYUJIN Design System, Command Center Desktop App, Accessibility & E2E Test Reports, Stage 16 reports.
8. **Risks:** License contamination from reference repos; UI sluggishness on Intel HD 530 / 16 GB RAM.
9. **Acceptance Criteria:** All 13 Command Center views functional, accessible, original, and integrated with backend subsystems.
10. **Required Approval Gate:** Explicit User authorization to proceed to Stage 17.
11. **Explicit Out-of-Scope:** Copying proprietary UI code/assets or bypassing third-party paywalls.

### Stage 17: Security, System Integration, Validation, and Release
1. **Objective:** Perform end-to-end system integration, security hardening, penetration/boundary testing, documentation finalization, and v1.0 release readiness.
2. **Scope:** Full-system verification across all `RYJ-*` requirements on the target Windows 10 host.
3. **Detailed Workstreams:** End-to-end integration tests; security & secret-handling audit; offline/OOM resilience testing; backup/recovery drill; release packaging & operator manual.
4. **Technical Research Requirements:** Verify every `RYJ-FR`, `RYJ-NFR`, `RYJ-SEC`, `RYJ-HW`, and `RYJ-GOV` requirement with empirical evidence.
5. **Dependencies:** All Stages 0–16 approved and complete.
6. **Inputs:** Integrated RYUJIN system; `MASTER_REQUIREMENTS_SPECIFICATION.md`.
7. **Expected Deliverables:** System Integration & Security Audit Report, Operator Manual, Release Package, Stage 17 Completion & Validation Reports.
8. **Risks:** Undetected cross-subsystem race conditions or memory exhaustion under full load.
9. **Acceptance Criteria:** 100% of P0 requirements verified `PASS`, zero critical security findings, clean offline & recovery drills.
10. **Required Approval Gate:** Final User Release Sign-Off.
11. **Explicit Out-of-Scope:** Post-release feature expansion without new Change Control / roadmap cycle.

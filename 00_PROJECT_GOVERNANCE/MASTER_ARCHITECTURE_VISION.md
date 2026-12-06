# RYUJIN — Master Architecture Vision

**Project:** RYUJIN  
**Document Version:** 1.0.0 (Stage 0)  
**Date:** 2026-12-06  
**Status:** `PROPOSED` (Conceptual subsystem architecture; no implementation technologies prematurely locked)

---

## 1. Architectural Philosophy

RYUJIN is designed as a **modular, local-first, event- and policy-governed personal AI ecosystem**. Because the target development machine has **2 cores / 4 threads, 16 GB DDR4 RAM, and no dedicated GPU VRAM**, the architecture enforces:
- **Decoupled subsystems** communicating over well-defined internal contracts.
- **Sequential, memory-budgeted model execution** (load specialist model -> execute -> unload/evict).
- **Strict separation** between model weights (inference/reasoning) and persistent memory (user facts/history).
- **Mandatory policy & approval mediation** before any external side effect or desktop control action.

---

## 2. High-Level Subsystem Map

```text
+-------------------------------------------------------------------------+
|                        RYUJIN COMMAND CENTER (UI)                       |
|  Assistant | Memory | Agent | Control | Automation | Models | Social    |
+------------------------------------+------------------------------------+
                                     |
                                     v
+-------------------------------------------------------------------------+
|                    POLICY, SECURITY & APPROVAL GATEWAY                  |
|      Permissions | Confirmation Prompts | Secret Vault | Audit Log      |
+------+---------------+---------------+---------------+------------------+
       |               |               |               |
       v               v               v               v
+-------------+ +-------------+ +-------------+ +-------------------------+
| PERSONAL AI | | INDEPENDENT | | AUTOMATION  | | UNIVERSAL PLUGIN        |
| AGENT       | | MEMORY      | | ENGINE      | | ECOSYSTEM               |
| (Planner,   | | ENGINE      | | (Workflows, | | (MCP, APIs, Native,     |
|  State,     | | (Episodic,  | |  Triggers,  | |  Sandboxed Extensions)  |
|  Recovery)  | |  Semantic,  | |  Approvals) | +-----------+-------------+
+------+------+ |  Encrypted) | +------+------+             |
       |        +------+------+        |                    |
       +---------------+---------------+--------------------+
                       |
                       v
+-------------------------------------------------------------------------+
|                     INDEPENDENT AI BRAIN & RUNTIME                      |
|   Model Router | Quantized Inference | Persona Layer | Training Lab     |
+------+-------------------------------+----------------------------------+
       |                               |
       v                               v
+-----------------------------+ +-----------------------------------------+
| MULTIMODAL INTELLIGENCE     | | COMPUTER & SOCIAL INTELLIGENCE          |
| Vision, OCR, ASR, TTS, Gen  | | Windows UIA/Input | Official Social APIs|
+-----------------------------+ +-----------------------------------------+
```

---

## 3. Subsystem Boundaries

1. **Independent AI Brain & Runtime (`Stages 4, 6, 7, 15`):**
   - Owns model routing, prompt/persona conditioning, quantized local inference, memory-budgeted model lifecycle, and future custom architecture/training pipelines.
   - Does **not** own long-term user state or direct OS/network side effects.
2. **Independent Memory Engine (`Stage 8`):**
   - Owns short-term, long-term, episodic, semantic, procedural, project, and preference stores, indexing, consolidation, expiration, encryption, and backup.
   - Completely decoupled from model weights so models can be swapped or upgraded without losing memory.
3. **Personal AI Agent (`Stage 9`):**
   - Owns goal decomposition, multi-step planning, tool selection, execution state, verification, and failure recovery.
   - Routes all sensitive actions through the Policy & Approval Gateway.
4. **Windows Computer Intelligence (`Stage 10`):**
   - Owns screen observation, UI Automation / accessibility-tree inspection, window management, browser/terminal/file/clipboard actions.
   - Strictly gated by per-capability permissions, dry-run/confirmation modes, and full action logging.
5. **Universal Plugin Ecosystem (`Stage 11`):**
   - Owns plugin discovery, manifest validation, MCP/API/native adapters, sandboxing, credential injection, and lifecycle management.
6. **Automation Engine (`Stage 12`):**
   - Owns triggers, schedules, webhooks, conditional/looping DAGs, AI nodes, human-approval nodes, retries, and run histories.
7. **Social & Communication Intelligence (`Stage 13`):**
   - Owns official API adapters for messaging/social platforms, unified inbox indexing, draft generation, and human-approved publishing/replies.
8. **Multimodal Intelligence (`Stage 14`):**
   - Owns vision/screenshot analysis, OCR, ASR, TTS, voice interaction, and image/audio/video pipelines under sequential RAM budgets.
9. **RYUJIN Command Center (`Stage 16`):**
   - Owns the desktop operator interface, telemetry dashboards, memory/model/automation studios, and security/log viewers.

---

## 4. Technology Selection Policy

No programming language, UI framework, vector database, or inference engine is prematurely locked in Stage 0. Concrete technology choices will be researched in Stages 1–6 and Stage 16, recorded in `DECISION_REGISTER.md`, and submitted for explicit User approval.

# STAGE 04 — Requirements Specification & Governance Matrix

**Derived From:** `MASTER_REQUIREMENTS_SPECIFICATION.md` (`RYJ-*`), `DECISION_REGISTER.md` (`DEC-003`, `DEC-008`), Stage 3 Empirical Baselines.

| Req ID | Requirement | Target / Constraint | Verification in Stage 04 |
|---|---|---|---|
| `S4-REQ-01` | Originality over renaming | Distinct RYUJIN architecture, parameter initialization/training plan, and learned personality | `STAGE_04_ORIGINAL_RYUJIN_ARCHITECTURE_SPECIFICATION.md` |
| `S4-REQ-02` | Evidence-backed tensor transfer | Classify all candidate pairs using the 9 feasibility categories; no unverified compatibility claims | `STAGE_04_TENSOR_COMPATIBILITY_MATRIX.csv` |
| `S4-REQ-03` | Multi-teacher capability transfer | Combine strengths of Qwen2.5, Qwen3, Phi-4-mini, SmolLM2, Coder, Math, VL, ASR, Embedding | `STAGE_04_MULTI_MODEL_KNOWLEDGE_TRANSFER.md` |
| `S4-REQ-04` | Original RYUJIN personality | Friendly, intelligent, honest, humorous male companion; learned via data/SFT/DPO, not prompt-only | `STAGE_04_PERSONALITY_AND_IDENTITY_MASTER_SPECIFICATION.md` |
| `S4-REQ-05` | Local hardware operability | Run within 16 GB RAM (`>= 2,000 MB` free floor), i3-6100T 2C/4T CPU-only (`-ngl 0`) | `STAGE_04_LOCAL_INFERENCE_AND_HARDWARE_FEASIBILITY.md` |
| `S4-REQ-06` | Legal & provenance hygiene | Trace every weight/dataset/distillation source; flag `Qwen3-0.6B-tools` & `Qwen2.5-VL` constraints | `STAGE_04_MODEL_LICENSING_AND_PROVENANCE_REGISTER.md` |

*All architectural recommendations (`DEC-003`, `DEC-008`) remain `PROPOSED` until explicit user approval.*

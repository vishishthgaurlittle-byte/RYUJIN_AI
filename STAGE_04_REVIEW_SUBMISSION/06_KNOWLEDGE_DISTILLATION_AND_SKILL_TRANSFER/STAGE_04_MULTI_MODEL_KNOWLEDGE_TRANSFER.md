# STAGE 04 — Multi-Model Knowledge and Skill Acquisition

**Primary Reference:** Knowledge Distillation & Dataset Distillation Survey (`arXiv:2504.14772`).

## 1. Capability-Based Teacher Framework (No Permanent Teacher Locked)
| Capability Domain | Candidate Teacher Families (Evidence-Based) | Distillation Method | Validation / Filtering |
|---|---|---|---|
| **General Language & Reasoning** | `Qwen3-4B` (thinking mode), `Phi-4-mini-instruct` | Sequence-level + rationale-supervised distillation | Independent consistency & anti-hallucination verification |
| **Coding & Debugging** | `Qwen2.5-Coder-3B-Instruct`, `Qwen2.5-Coder-1.5B-Instruct` | Sequence-level + unit-test-verified code generation | **Automated AST + isolated test execution** (only passing solutions kept) |
| **Mathematics** | `Qwen2.5-Math-1.5B-Instruct`, `Qwen3-4B` | Step-by-step rationale + outcome verification | SymPy / exact symbolic & numeric verification |
| **Hindi / Hinglish / Multilingual** | `Phi-4-mini-instruct` (`45` Devanagari tok), `Qwen2.5-1.5B` / `Qwen3-4B` | Sequence-level + curated bilingual dialogue | Native/human linguistic review + repetition/script filters |
| **Structured Tool Use** | `Qwen2.5-1.5B-Instruct`, `Phi-4-mini-instruct`, `SmolLM2-1.7B` | Schema-validated JSON + refusal trajectories | Strict JSON Schema & no-hallucinated-tool-output validator |
| **Personality & Identity** | **Original RYUJIN Corpus** (NOT copied from teachers!) | Original SFT + DPO preference pairs | **Strip teacher refusals/boilerplate** to prevent teacher personality contamination |

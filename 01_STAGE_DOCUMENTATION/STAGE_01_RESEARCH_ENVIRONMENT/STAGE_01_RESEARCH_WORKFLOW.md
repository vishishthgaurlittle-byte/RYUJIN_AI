# Stage 01 — Research Workflow

**Project:** RYUJIN  
**Stage:** Stage 1  
**Date:** 2026-12-06

---

## 1. Standard Research Execution Loop

1. **Scope Check:** Confirm the target task belongs to the currently authorized stage (`PROJECT_GOVERNANCE_RULES.md`).
2. **Safety & License Gate:** Verify official source, SHA-256/signature (for downloads), and license compatibility (`RESEARCH_POLICY.md`).
3. **Static-First Inspection:** Collect metadata, headers, hashes, or source structure without executing untrusted binaries or loading full weights.
4. **Controlled Execution (Only When Authorized):** Run isolated benchmarks or VM-contained dynamic checks with resource monitoring.
5. **Evidence Capture:** Record exact tool name, version, command/procedure, raw output, and limitations in the stage's Evidence Register.
6. **State Tagging:** Classify every finding as `OBSERVED`, `ESTIMATED`, `PROPOSED`, or `UNRESOLVED`.
7. **Stage Gate Review:** Summarize deliverables, run validation checks, and stop for explicit User approval before advancing.

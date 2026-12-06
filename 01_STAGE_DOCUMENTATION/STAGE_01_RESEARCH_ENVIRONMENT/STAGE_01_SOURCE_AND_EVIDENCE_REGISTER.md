# Stage 01 — Source and Evidence Register

**Project:** RYUJIN  
**Stage:** Stage 1  
**Access Date:** 2026-12-06

---

## 1. External Official Sources Consulted

| ID | Source Title | Exact URL | Version / Ref | Key Technical Claim | Confidence |
|---|---|---|---|---|---|
| `SRC-001` | REA: Reverse Engineer Anything | https://github.com/morluto/rea | `37da005e` (`7.0.0` main / `6.7.0` npm) | Supports Windows x64, Antigravity MCP, static PE/JS/.NET/GGUF inspection; `7.0.0` needs Node `>=26.12.1` | High (Observed local clone) |
| `SRC-002` | Reverse Engineering Skill | https://github.com/juank115/reverse-engineerskill | `v1.2.2` (`b5223e43`) | MIT-licensed `SKILL.md` + read-only `triage.py` + 6-item VM execution gate | High (Observed local clone) |
| `SRC-003` | NSA Ghidra | https://github.com/NationalSecurityAgency/ghidra | `12.x` | Apache-2.0; requires 64-bit JDK (21/25 for 12.x) and 4 GB+ RAM | High (Official repo/docs) |
| `SRC-004` | Hex-Rays IDA Free | https://hex-rays.com/ida-free | Current Free | x86/x64 disassembler + 2 cloud decompilers; strictly non-commercial EULA | High (Official vendor docs) |
| `SRC-005` | llama.cpp & GGUF Spec | https://github.com/ggml-org/llama.cpp | GGUF v3 / `gguf` PyPI | Metadata & tensor table precede weights; `GGUFReader` (`mmap`) inspects without loading weights | High (Official spec/docs) |
| `SRC-006` | Antigravity Docs (Agents & MCP) | https://antigravity.google/docs/learn/how-agents-work & https://antigravity.google/docs/mcp | Current | `.agents/skills/` progressive disclosure; `mcp_config.json` stdio/HTTP schema | High (Official Google docs) |

---

## 2. Host & Local Workspace Evidence Observed

- **`task-466` (Host Telemetry):** Windows 10 Home Build 19045, Intel Core i3-6100T (2C/4T), `16,260 MB` total RAM, `8,674 MB` free RAM, `Python 3.14.7`, `Node v26.7.0`, `Git 2.53.0.windows.4`, `rustc 1.100.0`, `java: NOT_FOUND`, zero global `gguf`/`safetensors`/`torch`/`pefile` packages.
- **Existing Workspaces Verified Present:** `A:\MASTER AI\RE_Engineering_HQ\audit_reports\PHASE_1_INSTALLATION_REPORT.md` (`True`), `A:\MASTER AI\INTERFACE_RESEARCH_TOOLS\11_MASTER_AUDIT_AND_GITHUB_PUBLICATION\MASTER_AUDIT_SUMMARY.md` (`True`).
- **RYUJIN Git Status:** `A:\MASTER AI\RYUJIN_AI\` had `RYUJIN_AI_HAS_GIT: False` at Stage 1 start.

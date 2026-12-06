# Stage 01 — Reverse-Engineering Tool Audit

**Project:** RYUJIN  
**Stage:** Stage 1  
**Date:** 2026-12-06

---

## 1. REA — Reverse Engineering Agent (`morluto/rea` / `rea-agents`)

- **Official Repository:** `https://github.com/morluto/rea` (MIT License, active)
- **Relationship to `rea-agents`:** `rea-agents` is the official npm package published from `morluto/rea`.
- **Architecture & Capabilities:** Node.js CLI & MCP server providing static inspection for PE headers/imports/certificates, ELF, .NET assemblies, JavaScript/Electron ASARs, GGUF/safetensors/PyTorch headers (explicitly *never* unpickling), and optional bridges to Ghidra/Hopper/IDA/JADX/Kuna.
- **Windows Compatibility & Version Finding (Observed in `RE_Engineering_HQ`):**
  - Published `rea-agents@6.7.0` runs cleanly on host `Node v26.7.0` and is registered in `%USERPROFILE%\.gemini\config\mcp_config.json`.
  - Repository `main` (`7.0.0`) enforces `"engines": { "node": "^22.23.4 || ^24.22.1 || >=26.12.1" }`, which would reject `v26.7.0` if upgraded without updating Node.js.
- **Security & Suitability:** High value for RYUJIN Stages 2 and 16 (especially read-only GGUF/model header inspection and Electron UI inspection). Treat any runtime/Frida/browser probes as gated actions requiring explicit approval.

---

## 2. Reverse Engineering Skill (`juank115/reverse-engineerskill`)

- **Official Repository:** `https://github.com/juank115/reverse-engineerskill` (MIT License, v1.2.2)
- **Structure:** `SKILL.md`, `references/` (`windows-pe.md`, `linux-elf.md`, `malware-analysis.md`, `firmware-iot.md`, `cheatsheet.md`, examples), `scripts/triage.py` (pure Python stdlib, read-only), `assets/report-template.md`.
- **Security & Antigravity Compatibility:** Installed in `RE_Engineering_HQ\.agents\skills\reverse-engineering\`. Enforces a mandatory 6-item VM/snapshot/network-isolation execution gate before dynamic analysis. Safe to adopt as a structured triage methodology for RYUJIN's RE HQ (treating third-party markdown as reference instructions, not privileged code).

---

## 3. Ghidra (`NationalSecurityAgency/ghidra`)

- **License & Compatibility:** Apache-2.0; Windows 10 x64 supported.
- **Requirements:** Requires **64-bit JDK 21/25** (`java` is currently **NOT_FOUND** on host) and **4 GB+ RAM minimum** for the JVM + analysis database.
- **Hardware Suitability on i3-6100T (16 GB RAM, 8.47 GiB free):** Usable **on-demand only** for targeted native binary decompilation (e.g., if Stage 3/6 inspects a native runtime DLL), not as an always-open workspace. Do not install JDK/Ghidra until a specific Stage requires native decompilation.

---

## 4. IDA Free (Hex-Rays)

- **Capabilities:** x86/x64 disassembler + 2 cloud-based decompilers (requires Hex-Rays account + internet).
- **License & Privacy Assessment:** Strictly **non-commercial** EULA; cloud decompiler sends binary/function data to Hex-Rays servers.
- **Verdict:** **NOT RECOMMENDED** for RYUJIN due to cloud decompilation privacy exposure, commercial-use ambiguity, and availability of local Apache-2.0 Ghidra + lightweight open-source tools.

---

## 5. Minimal Practical Windows Toolkit Recommendation

Rather than installing dozens of overlapping tools, RYUJIN's Stage 1 baseline recommends:
1. **REA (`rea-agents@6.7.0`) + `reverse-engineering` skill (`triage.py`)** — already staged in `RE_Engineering_HQ`.
2. **Python `.venv` static libraries** (`pefile`, `pyelftools`, `capstone`) — scriptable, `<100 MB` RAM.
3. **Portable GUI triage (on-demand):** `Detect It Easy (DIE)` + `PE-bear`.
4. **Deferred / VM-only:** `Ghidra` (only when native decompilation is needed + JDK installed) and `x64dbg` (inside isolated VM only).

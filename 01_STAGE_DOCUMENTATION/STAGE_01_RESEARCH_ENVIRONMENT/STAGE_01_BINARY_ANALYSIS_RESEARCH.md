# Stage 01 — Binary Analysis Research Plan

**Project:** RYUJIN  
**Stage:** Stage 1  
**Date:** 2026-12-06

---

## 1. Target Formats & Technical Scope

RYUJIN's Reverse-Engineering Workbench must support structured analysis across:
- **Container Formats:** Windows PE (`.exe`, `.dll`, `.sys`), Linux ELF (executables, `.so`), macOS Mach-O (universal/thin).
- **Linking & Dependencies:** Static vs. dynamic linking, Import Address Table (IAT) / Export Address Table (EAT), delay-load DLLs, ELF `DT_NEEDED`/`GOT`/`PLT`, Mach-O `LC_LOAD_DYLIB`.
- **Internal Structure:** Sections vs. segments, entropy anomalies (packing/obfuscation), symbols (`.pdb`, DWARF, stripped binaries), relocations, authenticode/code signatures, and resources.
- **Low-Level Execution Semantics:** Calling conventions (x64 Microsoft `__fastcall`, System V AMD64, ARM64), ABI boundaries, and C++/Rust/Go/Electron/managed (.NET) runtime boundaries.

---

## 2. Static Inspection vs. Dynamic Analysis Boundary

| Mode | Allowed on Host? | Primary Tools | Safety Rule |
|---|---|---|---|
| **Static Inspection** | **Yes** (read-only bytes) | `triage.py`, REA (`rea-agents`), `pefile`, `pyelftools`, `capstone`, `DIE`, `PE-bear`, `Ghidra` | Never import, load (`LoadLibrary`), or execute the target binary. |
| **Dynamic Analysis** | **No** (for unknown binaries) | `x64dbg`, `WinDbg`, `Procmon`, `Wireshark` | Mandatory 6-point VM/snapshot/isolated-network gate (`triage.py` / `SKILL.md` rule) before any execution. |

---

## 3. Standard 6-Phase Binary Investigation Workflow

1. **Triage:** SHA-256 hash, file type, architecture, entropy, packer hints (`triage.py`).
2. **Static Header & Dependency Analysis:** PE/ELF headers, IAT/EAT, strings, signatures, resources (`pefile`, `PE-bear`, REA).
3. **Disassembly & Decompilation:** Control flow, entry points, API cross-references (`capstone`, `Ghidra` on-demand).
4. **Controlled Dynamic Analysis (VM-Only):** Breakpoints, API/syscall tracing, memory dumps.
5. **Behavioral Analysis:** Filesystem, registry, process, and network observations.
6. **Evidence-Backed Reporting:** Structured findings with addresses, hashes, and limitations.

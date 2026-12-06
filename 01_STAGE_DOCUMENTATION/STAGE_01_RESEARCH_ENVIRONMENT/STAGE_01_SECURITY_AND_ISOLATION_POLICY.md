# Stage 01 — Security and Isolation Policy

**Project:** RYUJIN  
**Stage:** Stage 1  
**Date:** 2026-12-06

---

## 1. Mandatory Security Controls

1. **Untrusted Executable & Malware-Risk Handling:** Treat all third-party binaries, installers, and downloaded repository scripts as untrusted data. Never execute unknown binaries on the host.
2. **Static-First Mandate:** Always run read-only static inspection (`triage.py`, REA, `pefile`, `DIE`, `PE-bear`) before any dynamic analysis.
3. **VM & Network Isolation for Dynamic Analysis:** Dynamic debugging (`x64dbg`, `WinDbg`, installer/app runtime UI capture) requires a dedicated disposable VM with a clean snapshot, disabled shared folders/clipboard, and disabled or fake-net networking.
4. **Windows Security Integrity:** **Never** disable Windows Defender, SmartScreen, UAC, or firewall controls.
5. **Least Privilege & Environment Isolation:** Install future Python research libraries only in a local `.venv`—never globally. Never modify system `PATH` or global npm/Python environments without explicit approval.
6. **Provenance, Checksums & Signatures:** Verify official vendor/GitHub URLs, compute SHA-256 hashes, check Authenticode signatures (`Get-AuthenticodeSignature`), and audit licenses before using any tool.
7. **Credential Protection & Secret Scanning:** Never commit `.env` files, API keys, tokens, or personal host paths/credentials to Git. Run secret scans prior to every commit (`RYJ-SEC-005`).
8. **Evidence Preservation:** Preserve raw command outputs, hashes, and logs in stage documentation without editing or fabricating results.

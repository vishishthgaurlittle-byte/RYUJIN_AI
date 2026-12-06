# STAGE 04 — Security and Risk Register

| Risk ID | Severity | Description | Mitigation |
|---|---|---|---|
| `RSK-S4-01` | High | `Qwen3-0.6B-tools-Q4_K_M.gguf` has `UNVERIFIED` provenance (supply-chain & license risk) | Exclude from weight transfer, merging, and teacher distillation |
| `RSK-S4-02` | High | `Qwen2.5-VL-3B-Instruct` uses **Qwen Research License** (non-commercial) | Keep strictly as an optional research/local specialist; do not bundle into Apache/MIT core weights |
| `RSK-S4-03` | Medium | Teacher personality/refusal leakage into RYUJIN (`"I am Qwen..."`) | Automated teacher-boilerplate & identity scrubbing before SFT/DPO |
| `RSK-S4-04` | Medium | Quantized GGUF merging noise | Require official BF16 Safetensors for any future weight merging |
| `RSK-S4-05` | High | Executing untrusted model-generated code without OS sandbox | Mandatory OS-level container/VM isolation in Stage 05+ evaluation |

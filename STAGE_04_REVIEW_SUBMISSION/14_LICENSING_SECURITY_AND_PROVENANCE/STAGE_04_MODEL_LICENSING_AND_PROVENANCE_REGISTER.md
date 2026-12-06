# STAGE 04 — Model Licensing and Provenance Register

*Distinguishes architecture ideas (not copyrightable as mathematical formulas), code, weights, datasets, and third-party GGUF conversions.*

| Model / Asset | Official Source & Revision | License | Commercial / Derivative / Distillation | Unresolved Legal / Provenance Notes |
|---|---|---|---|---|
| `Qwen3-0.6B`, `1.7B`, `4B`, `ASR-0.6B`, `Embedding-0.6B` | `Qwen/*` (pinned in Stage 3 register) | **Apache-2.0** | Permitted (must retain `NOTICE`/attribution) | Clean for distillation & derivative weights |
| `Qwen2.5-1.5B-Instruct`, `Coder-1.5B/3B`, `Math-1.5B` | `Qwen/*` (pinned in Stage 3 register) | **Apache-2.0** | Permitted (with attribution) | Clean for `TIES` BF16 init & distillation |
| `Qwen2.5-VL-3B-Instruct` | `Qwen/Qwen2.5-VL-3B-Instruct` (`66285546...`) | **Qwen Research License** | **Non-commercial / Research-restricted** | **RESTRICTION:** Cannot be redistributed in a commercial RYUJIN release without separate license |
| `Phi-4-mini-instruct` | `microsoft/Phi-4-mini-instruct` (`cfbefacb...`) | **MIT** | Permitted (retain MIT notice) | Clean for distillation |
| `SmolLM2-1.7B-Instruct` | `HuggingFaceTB/SmolLM2-1.7B-Instruct` (`31b70e2e...`) | **Apache-2.0** | Permitted | Clean for distillation |
| `FLUX.2-klein-4B` | `black-forest-labs/FLUX.2-klein-4B` (`e7b7dc27...`) | **Apache-2.0** | Permitted | Missing VAE/TE locally; hardware incompatible |
| `Qwen3-0.6B-tools-Q4_K_M.gguf` | **None verified** | **`UNVERIFIED`** | **BLOCKED for production/transfer** | Excluded from weight transfer & distillation until provenance verified |

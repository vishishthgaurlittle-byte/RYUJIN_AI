# RYUJIN — Research Reconciliation & Architecture Comparison

**Reconciled From:** Stage 2 (`gguf_forensic_metadata.json`), Stage 3 (`stage3_live_benchmark_results.json`, `stage3_tokenizer_fertility_results.json`), Stage 4 (`stage4_tensor_forensics.json`, `STAGE_04_ORIGINAL_RYUJIN_ARCHITECTURE_SPECIFICATION.md`).

## 1. Key Reconciliations Before Coding
1. **Stage 4 `RYUJIN-Core-1.6B-v1` Re-Evaluation:** Stage 4 proposed `28L / 1536H / 12Q / 2KV / QK-Norm / 151K–200K vocab`. While optimal for target deployment (`~1.05 GiB` `Q4_K_M`, `59.5 MiB` `Q8_0` KV @ 4K), full pretraining requires external GPU compute (~`28–35 GB` BF16 VRAM), which is **not** available on the local i3-6100T / 0-VRAM host.
2. **Prototype-First Strategy:** For local Milestone 1–3 validation on PyTorch `2.14.0+cpu`, we implement the **exact same `RYUJINTransformer` architecture** parameterized via `RyujinConfig` so it scales seamlessly from **`RYUJIN-Proto-12M`** (local CPU trainable in seconds for M1 verification) up to **`RYUJIN-Core-1.6B`** (target production config).

## 2. Three Distinct Candidate Architectures (Verified via Script)
| Candidate | Config (`L / H / I / Q / KV / V`) | Attention & Norm | Total Params (Tied) | `Q4_K_M` Est. (GiB) | `Q8_0` KV @ 4K | Target Role |
|---|---|---|---:|---:|---:|---|
| **A. `RYUJIN-Proto-12M`** | `6 / 256 / 704 / 8 / 2 / 4096` | GQA-2KV + QK-Norm + RoPE + SwiGLU + RMSNorm | ~8.0M–12M | ~0.01 | 2.66 MiB | **Local CPU Prototype (M1–M3)** |
| **B. `RYUJIN-Core-1.6B` (Primary Target)** | `28 / 1536 / 8960 / 12 / 2 / 151936` | GQA-2KV + QK-Norm + RoPE + SwiGLU + RMSNorm | ~1.54B | ~1.04 | 59.50 MiB | **Target Production Core** |
| **C. `RYUJIN-Core-1.6B-HI` (Multilingual Variant)** | `28 / 1536 / 8960 / 12 / 2 / 200064` | GQA-2KV + QK-Norm + RoPE + SwiGLU + RMSNorm | ~1.62B | ~1.10 | 59.50 MiB | **Hindi-Compact Variant (`2.25` tok/word)** |
| **D. `RYUJIN-Hybrid-2.4B` (Rejected for CPU)** | `32 / 2048 / 11008 / 16 / 4 / 151936` | GQA-4KV + QK-Norm | ~2.7B | ~1.8 | 136.00 MiB | Too slow (`~1.8–2.5 t/s`) on i3-6100T |

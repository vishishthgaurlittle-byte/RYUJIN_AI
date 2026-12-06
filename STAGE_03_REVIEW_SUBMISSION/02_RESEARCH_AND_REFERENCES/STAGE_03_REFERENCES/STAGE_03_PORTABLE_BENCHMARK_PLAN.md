# Stage 03 — Portable Live Benchmark Plan (Pre-Approval)

**Project:** RYUJIN | **Stage:** 3 | **Date:** 2026-12-06  
**Authorization Status:** **PROPOSED — AWAITING USER APPROVAL** (Nothing downloaded, extracted, or executed yet).

---

## 1. Proposed Portable Runtime & Release Status (`llama.cpp`)

- **Official Repository:** `https://github.com/ggml-org/llama.cpp` (MIT License)
- **Selected Release Tag:** `b13024` (`2026-12-06T03:52:57Z`) — **GitHub Pre-Release (Rolling Nightly Build)**
- **Release-Status Disclosure:** `ggml-org/llama.cpp` publishes prebuilt Windows binary `.zip` packages under its rolling `bXXXX` builds (marked as GitHub pre-releases), whereas non-prerelease tags (e.g., `v1.1.0` / `v1.1.1`) are source-only library releases containing **no** Windows x64 CPU binary `.zip`. Therefore, `b13024` is the appropriate official portable Windows CPU binary candidate, with the caveat that it is a rolling pre-release build.
- **Archive Filename:** `llama-b13024-bin-win-cpu-x64.zip`
- **Official Download URL:** `https://github.com/ggml-org/llama.cpp/releases/download/b13024/llama-b13024-bin-win-cpu-x64.zip`
- **Published SHA-256 Digest:** `d081e58e8c7428774e6bb512cc0c68f35bb274c145e49186369edb1ddba7364a`
- **Archive Size / Disk Space:** `25,631,335` bytes (`24.44 MiB`) compressed; `~80–120 MiB` *(est.)* extracted into an isolated folder (`A:\MASTER AI\RYUJIN_AI\03_RUNTIME_SANDBOX\llama-cpp-b13024\`, no global `PATH` edits).
- **Host Compatibility:** Windows 10 Build 19045 x64; Intel Core i3-6100T (Skylake 2C/4T, `AVX2`, `FMA`, `F16C`, no `AVX-512`). Zero GPU/CUDA/driver dependencies.

---

## 2. Prioritized Sequential Subset & RAM Admission Policy

**Mandatory Free-RAM Safety Floor:** **`>= 2,000 MB` (`~1.95 GiB`)** free RAM at all times. Abort immediately if approached.

| Order | Model File | Weights (GiB) | Est. Peak RAM (`c=2048`) | Min Free RAM Before Launch | Risk |
|---:|---|---:|---|---|---|
| 1 | `qwen3-0.6b-q4_k_m.gguf` | 0.45 | `~0.8–1.1 GiB` *(est.)* | **`>= 3.5 GiB`** | Low |
| 2 | `Qwen3-1.7B-Q4_K_M.gguf` | 1.19 | `~1.6–2.2 GiB` *(est.)* | **`>= 4.5 GiB`** | Low |
| 3 | `qwen2.5-1.5b-instruct-q4_k_m.gguf` | 1.04 | `~1.3–1.8 GiB` *(est.)* | **`>= 4.5 GiB`** | Low |
| 4 | `Qwen3-4B-Q4_K_M.gguf` *(only if safe)* | 2.33 | `~3.2–4.4 GiB` *(est.)* | **`>= 6.5 GiB`** | Moderate |

*Note: Specialist models (`Coder`, `Math`, `0.6B-tools`, `Embedding`, `ASR`, `VL`) are scoped for Phase B follow-up after Phase A validates baseline CPU throughput.*

---

## 3. Exact Benchmark & Quality Commands

1. **Throughput (`llama-bench` `-d 0` baseline; effective context: `512` pp / `128` tg):**
   ```powershell
   .\llama-bench.exe -m "<MODEL_PATH>" -p 512 -n 128 -d 0 -t 2,4 -ngl 0 -r 3 -o json
   ```
2. **Context-Depth (`llama-bench` `-d 2048`; effective context: `2,560` pp / `2,176` tg):**
   ```powershell
   .\llama-bench.exe -m "<MODEL_PATH>" -p 512 -n 128 -d 2048 -t 2 -ngl 0 -r 3 -o json
   ```
3. **Quality / Instruction (`llama-cli -c 2048`, greedy `--temp 0`):**
   ```powershell
   .\llama-cli.exe -m "<MODEL_PATH>" -c 2048 -t 2 -ngl 0 --temp 0 -n 256 --no-display-prompt -f "<PROMPT_FILE>"
   ```
   *(And `-c 4096` for Models 1–3 where pre-run RAM permits.)*

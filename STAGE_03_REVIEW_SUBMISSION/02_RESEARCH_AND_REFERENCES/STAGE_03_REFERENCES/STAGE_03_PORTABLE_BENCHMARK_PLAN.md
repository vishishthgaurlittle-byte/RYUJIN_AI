# Stage 03 — Portable Live Benchmark Plan (Pre-Approval)

**Project:** RYUJIN | **Stage:** 3 | **Date:** 2026-12-06  
**Authorization Status:** **PROPOSED — AWAITING USER APPROVAL** (Nothing downloaded, extracted, or executed yet).

---

## 1. Proposed Portable Runtime (`llama.cpp`)

- **Official Repository:** `https://github.com/ggml-org/llama.cpp` (MIT License)
- **Verified Release Tag:** `b13024` (`2026-12-06T03:52:57Z`)
- **Archive Filename:** `llama-b13024-bin-win-cpu-x64.zip`
- **Official Download URL:** `https://github.com/ggml-org/llama.cpp/releases/download/b13024/llama-b13024-bin-win-cpu-x64.zip`
- **Published SHA-256 Digest:** `d081e58e8c7428774e6bb512cc0c68f35bb274c145e49186369edb1ddba7364a`
- **Archive Size / Disk Space:** `25,631,335` bytes (`24.44 MiB`) compressed; `~80–120 MiB` *(est.)* extracted into an isolated folder (e.g., `A:\MASTER AI\RYUJIN_AI\03_RUNTIME_SANDBOX\llama-cpp-b13024\`, no global `PATH` edits).
- **Host Compatibility:** Windows 10 Build 19045 x64; Intel Core i3-6100T (Skylake 2C/4T, supports `AVX2`, `FMA`, `F16C`, no `AVX-512`). Zero GPU/CUDA/driver dependencies (Intel HD 530 has 0 GB dedicated VRAM).
- **Dependencies:** Standard Windows 10 x64 UCRT + VC++ 2015–2022 Redistributable (verify DLLs on extract).
- **Expected Runtime Overhead:** `~30–100 MiB` *(est.)* process overhead beyond `mmap`-mapped model weights and KV cache.
- **Hash Verification Method (Before Extraction):**
  ```powershell
  (Get-FileHash "llama-b13024-bin-win-cpu-x64.zip" -Algorithm SHA256).Hash -eq "D081E58E8C7428774E6BB512CC0C68F35BB274C145E49186369EDB1DDA7364A"
  ```

---

## 2. Prioritized Sequential Benchmark Subset (4 Models)

| Order | Model File | Weights (GiB) | Est. Peak RAM (`c=2048`) | Risk Classification |
|---:|---|---:|---|---|
| 1 | `qwen3-0.6b-q4_k_m.gguf` | 0.45 | `~0.8–1.1 GiB` *(est.)* | Low |
| 2 | `Qwen3-1.7B-Q4_K_M.gguf` | 1.19 | `~1.6–2.2 GiB` *(est.)* | Low |
| 3 | `qwen2.5-1.5b-instruct-q4_k_m.gguf` | 1.04 | `~1.3–1.8 GiB` *(est.)* | Low |
| 4 | `Qwen3-4B-Q4_K_M.gguf` *(only if safe)* | 2.33 | `~2.9–3.8 GiB` *(est.)* | Moderate (run **only** if pre-run free RAM `>= 5.5 GiB`) |

---

## 3. Measurement Protocol & Safety Guardrails

- **Safety Floor:** Record `FreePhysicalMemory` before and after every run. **Abort immediately if free RAM drops below `2,000 MB` (`~1.95 GiB`).**
- **Sequential Single-Model Rule:** Run one model at a time; wait for process exit and verify RAM recovery before the next model.
- **Thread & Context Settings:** Test `-t 2` (physical cores) and `-t 4` (SMT); `-c 2048` baseline (`-c 4096` only for Models 1–3 if RAM permits); `-ngl 0` (CPU-only).
- **Repeated-Run Methodology:** `3` repetitions per `llama-bench` configuration (`-r 3`) to record mean & stddev for `pp512` (prompt processing tok/s) and `tg128` (generation tok/s), plus `1` cold-start `llama-cli` timing per model.
- **Metrics Recorded:** Cold-start load time (ms), peak process working set / private bytes (MiB), `pp512` tok/s, `tg128` tok/s, CPU %, and clean exit status.

### Exact Proposed Commands (Per Model `<MODEL_PATH>`)

1. **Throughput & Latency (`llama-bench`):**
   ```powershell
   .\llama-bench.exe -m "<MODEL_PATH>" -p 512 -n 128 -t 2,4 -ngl 0 -r 3 -o json
   ```
2. **Quality & Instruction Evaluation (`llama-cli`, greedy `--temp 0`):**
   ```powershell
   .\llama-cli.exe -m "<MODEL_PATH>" -c 2048 -t 2 -ngl 0 --temp 0 -n 256 --no-display-prompt -f "<PROMPT_FILE>"
   ```

### Standardized Quality Evaluation Prompts
1. **Instruction & Summarization:** Summarize a 120-word technical paragraph into 3 bullet points under 15 words each.
2. **Reasoning & Planning:** 3-step dependency ordering puzzle with a constraint check and explicit uncertainty statement if under-specified.
3. **Coding:** Write a pure-Python function `parse_kv_pairs(text: str) -> dict[str, str]` handling whitespace and quoted values, plus 1 edge-case test.
4. **Mathematics:** Multi-step percentage + ratio word problem requiring exact final numeric answer.
5. **Tool-Call JSON:** Given 2 tool schemas (`read_file`, `search_text`), output valid JSON only for the matching tool and arguments.

---

## 4. Exact Approval Required Before Execution

To run live benchmarks, explicit user approval is required to:
1. Download `llama-b13024-bin-win-cpu-x64.zip` (`24.44 MiB`) from `ggml-org/llama.cpp` and verify its SHA-256 hash.
2. Extract it into an isolated local folder (without modifying global `PATH` or installing system-wide software).
3. Execute `llama-bench.exe` and `llama-cli.exe` sequentially on the 4 prioritized models under the `>= 2,000 MB` free RAM guardrail.

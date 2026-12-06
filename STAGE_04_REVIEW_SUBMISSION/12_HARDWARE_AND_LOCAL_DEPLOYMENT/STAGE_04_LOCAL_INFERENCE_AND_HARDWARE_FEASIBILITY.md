# STAGE 04 — Local Inference and Hardware Feasibility

**Host:** Windows 10 64-bit, i3-6100T (2C/4T), 16 GB DDR4-2133, 0 GB VRAM (`>= 2,000 MB` free RAM safety floor).

## 1. Numerical Deployment Budget for `RYUJIN-Core-1.6B-v1` (`Q4_K_M`, `2` KV Heads)
*Measured baselines from `Qwen2.5-1.5B-Instruct-Q4_K_M` (`1.04 GiB`, `2` KV heads):*
- **Model Weights (`Q4_K_M`):** `~1.05 GiB`
- **KV Cache (`Q8_0`, `34/32` B/elem):** `59.5 MiB` @ `4,096` ctx (`29.75 MiB` @ `2,048` ctx)
- **Runtime + Compute Scratchpad (Measured Peak WS):** `~1.93 GB` total process working set (leaves `>= 4.4 GB` free RAM on a `6.5 GiB` idle host — well above the `2,000 MB` floor).
- **Thread & Context Policy:** `-ngl 0`, `-t 2` for token generation (`DDR4-2133` bandwidth hypothesis), `-c 2048` default / `-c 4096` safe, **sequential** specialist loading only (`Qwen2.5-VL-3B`, `Qwen3-ASR-0.6B`, `Qwen3-Embedding-0.6B` never loaded concurrently with `RYUJIN-Core`).

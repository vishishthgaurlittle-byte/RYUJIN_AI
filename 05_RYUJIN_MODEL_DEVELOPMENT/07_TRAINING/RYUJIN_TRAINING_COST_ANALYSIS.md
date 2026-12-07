# RYUJIN — Training Cost & External Compute Analysis

**Rule:** No paid GPU compute or subscriptions are started without explicit user approval.

| Option | Target Workload | Hardware Spec | Estimated Duration | Estimated Cost (USD) | Notes |
|---|---|---|---|---|---|
| **Local Host (Current)** | Prototype M1–M3 (`<10M` params) | i3-6100T, 16 GB RAM, 0 GB VRAM | Seconds–Minutes | **$0** | Cannot train `1.5B–1.6B` models |
| **Free Research Tier (Colab / Kaggle)** | Small `0.5B–1.6B` QLoRA / LoRA pilots | `1x T4 16GB` / `P100` | Session-limited (4–12h) | **$0** | Suitable for small `WT-02` / SFT pilots |
| **Pay-As-You-Go Cloud GPU (Path 1: `TIES` BF16 Init + Multi-Teacher SFT/DPO)** | `RYUJIN-Core-1.6B` BF16 training | `1x–4x A100 80GB` | ~12–48 GPU-hours | **~$25–$120** (spot) / **~$50–$200** (on-demand) | Requires user approval before spend |
| **Cloud Cluster (Path 2: Full From-Scratch Pretrain `1.6B`)** | Multi-trillion-token pretrain | `8x H100 80GB` | Weeks | **~$10,000–$40,000+** | Not recommended before validating Path 1 |

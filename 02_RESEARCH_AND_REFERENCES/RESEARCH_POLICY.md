# RYUJIN — Research Policy

**Project:** RYUJIN  
**Document Version:** 1.0.0 (Stage 0)  
**Date:** 2026-12-06

---

## 1. Purpose

Define strict technical, ethical, legal, and safety standards for all RYUJIN research stages (especially Stages 1–5 and Stage 16).

## 2. Empirical Evidence & Benchmarking Rules

1. **No Fabricated Benchmarks:** Never estimate or invent tokens/sec, latency, VRAM/RAM usage, or accuracy scores. All performance numbers must come from observed runs on documented hardware.
2. **Unverified User Inventories:** Existing model files reported under `A:\MASTER AI\Models\` (19 items listed in Stage 0) must be treated as *user-reported* until Stage 2 verifies file existence, sizes, formats, hashes, and integrity.
3. **Preserve Existing Models:** Never copy, move, rename, quantize in-place, or delete files in `A:\MASTER AI\Models\` without explicit authorization.

## 3. Reverse Engineering & UI Research Boundaries

1. **Clean-Room Principle:** When studying external applications (Alice HQ, ChatGPT, Claude, Cursor, LM Studio, Open WebUI, AnythingLLM, Raycast, Notion, Linear, n8n, Obsidian, Jan, Dify, Flowise, ComfyUI, Appsmith, Penpot) or open-source models, extract **architectural patterns, interaction workflows, and design principles** only.
2. **No IP / Branding Copying:** Never copy proprietary source code, trademarks, logos, or protected visual assets into RYUJIN.
3. **License Respect:** Track licenses of every studied repository (e.g., AGPL-3.0, GPL-3.0, MPL-2.0, Apache-2.0, MIT, Dify Modified Apache-2.0, Flowise Dual Commercial) to prevent accidental license contamination.
4. **No Auth/Paywall Bypass:** Never bypass subscriptions, paywalls, DRM, or authentication controls during research.

## 4. Hardware-Conscious Research

All local research must account for the baseline host:
- Windows 10 64-bit (Build 19045)
- Intel Core i3-6100T (2C/4T)
- Intel HD Graphics 530 (0 GB dedicated VRAM)
- 16 GB DDR4-2133

Heavy pretraining or large-model experiments must be evaluated for remote compute rather than assumed feasible locally.

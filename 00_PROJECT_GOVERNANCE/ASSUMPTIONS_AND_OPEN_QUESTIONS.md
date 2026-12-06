# RYUJIN — Assumptions and Open Questions

**Project:** RYUJIN  
**Document Version:** 1.0.0 (Stage 0)  
**Date:** 2026-12-06

---

## 1. Confirmed Facts

1. **Project Root:** `A:\MASTER AI\RYUJIN_AI\` (created clean in Stage 0; did not exist previously).
2. **Target Development Hardware:**
   - OS: Windows 10 64-bit, Build 19045
   - CPU: Intel Core i3-6100T (2 cores / 4 threads)
   - GPU: Intel HD Graphics 530 integrated GPU (0 GB dedicated VRAM)
   - RAM: 16 GB DDR4 configured at 2133 MT/s
3. **Core Identity:** Male persona; friendly, intelligent, funny, natural, confident, curious, respectful ("bro") companion; honest about uncertainty; capable of respectful disagreement and serious technical reasoning.
4. **Governance Authority:** User is final authority; `building start` is the build authorization signal; Stage 0 is the only currently authorized stage.

---

## 2. User-Reported (Unverified Until Stage 2)

The user reported 19 model/projector files under `A:\MASTER AI\Models\`:
1. Qwen3-4B Q4_K_M
2. Qwen3-4B Q5_K_S
3. Qwen3-1.7B Q3_K_M
4. Qwen3-1.7B Q4_K_M
5. Qwen3-0.6B Q4_K_M
6. Qwen3-0.6B Tools Q4_K_M
7. Qwen2.5-1.5B Instruct Q4_K_M
8. Qwen2.5-Coder-1.5B Q3_K_M
9. Qwen2.5-Coder-3B Q4_K_M
10. Qwen2.5-Math-1.5B Q4_K_M
11. Qwen2.5-VL-3B Q4_K_M
12. Phi-4-mini Q4_K_M
13. SmolLM2-1.7B Q4_K_M
14. Qwen3-ASR-0.6B Q8_0
15. Qwen3-Embedding-0.6B Q8_0
16. Qwen2.5-VL projector
17. Qwen3-ASR projector
18. FLUX.2 Klein 4B Q4_0
19. FLUX.2 Klein 4B Q8_0

**Candidate Research Roles (Non-Final):**
- General chat / reasoning / persona: Qwen3-4B, Qwen3-1.7B, Qwen2.5-1.5B, Phi-4-mini, SmolLM2-1.7B
- Fast routing / tool calling: Qwen3-0.6B, Qwen3-0.6B Tools
- Coding / Math specialists: Qwen2.5-Coder-1.5B/3B, Qwen2.5-Math-1.5B
- Vision / Multimodal: Qwen2.5-VL-3B + projector
- Speech / Embeddings: Qwen3-ASR-0.6B + projector, Qwen3-Embedding-0.6B
- Image generation feasibility: FLUX.2 Klein 4B Q4_0 / Q8_0 (expected to be severely constrained on 16 GB CPU-only host)

---

## 3. Working Assumptions

- `A-001`: Storage space on `A:\` is sufficient for research logs, memory stores, and Stage 1–17 artifacts.
- `A-002`: Existing `A:\MASTER AI\RE_Engineering_HQ\` and `A:\MASTER AI\INTERFACE_RESEARCH_TOOLS\` workspaces remain available for Stage 1 and Stage 16.
- `A-003`: Optional remote GPU compute will be used if/when fine-tuning or pretraining exceeds local hardware limits.

---

## 4. Open Questions Requiring User Input

1. **`OQ-001` (Budget / Remote Compute):** Is there any budget or preferred provider for optional remote GPU training in Stages 4/15, or should the roadmap optimize strictly for free/local/minimal-cost paths?
2. **`OQ-002` (Social Platforms Priority):** Which of the 11 social/communication platforms (WhatsApp, Instagram, Facebook, Messenger, Telegram, Discord, Gmail, LinkedIn, YouTube, X, Reddit) are highest priority for Stage 13, given that some (e.g., WhatsApp Business, X, LinkedIn) have strict API tiers or business verification?
3. **`OQ-003` (Voice & Wake Word):** Should RYUJIN support an always-listening local wake word or push-to-talk only on the 2C/4T host?
4. **`OQ-004` (Autonomy Pre-Authorization):** Which low-risk read-only computer/file actions (if any) may be pre-authorized without per-action confirmation in Stage 10?
5. **`OQ-005` (Commercial Intent):** Is RYUJIN strictly personal-use only, or is future commercial distribution planned? (Impacts Stage 12/14/16 license boundaries.)

# Stage 01 â€” Antigravity Skills and MCP Audit

**Project:** RYUJIN  
**Stage:** Stage 1  
**Date:** 2026-12-06  
**Verified Against:** `antigravity.google/docs` (How Agents Work & MCP docs) + local host config inspection.

---

## 1. Antigravity Extension Architecture (Verified)

1. **Agent Skills (Progressive Disclosure):**
   - **Locations:** Workspace-level `<project-root>\.agents\skills\<skill-name>\` and global/personal (`~/.gemini/config/skills/` or `~/.gemini/skills/`).
   - **Format:** `SKILL.md` with YAML frontmatter (`name`, `description`, etc.) + Markdown instructions, plus optional `references/`, `scripts/`, `assets/`.
   - **Loading Model:** Antigravity indexes skill metadata first and loads full instructions/references only when triggered, minimizing context overhead.
2. **MCP (Model Context Protocol):**
   - **Configuration Locations:** Global `~/.gemini/config/mcp_config.json` and workspace-level `.agents/mcp_config.json`.
   - **Schema Keys (Verified):** `mcpServers` map supporting stdio (`command`, `args`, `env`, `cwd`) and HTTP (`serverUrl`, `headers`), plus `enabledTools`, `disabledTools`, and `disabled` flags.
   - **Observed Host Global Config (`%USERPROFILE%\.gemini\config\mcp_config.json`):** Contains `stitch` (remote HTTP) and `rea` (`cmd.exe /d /c npx -y rea-agents@6.7.0 mcp`). Not modified in Stage 1.

---

## 3. Architectural Separation: Antigravity vs. RYUJIN Runtime

**Critical Governance Boundary:**
- **Antigravity** (`.agents\skills\`, `mcp_config.json`) is the **development & research harness** used to research, design, and build RYUJIN.
- **RYUJIN** (`A:\MASTER AI\RYUJIN_AI\`) will eventually have its **own independent** skill/plugin runtime (`Stage 11`).
- Future RYUJIN-specific research helper skills (e.g., for Stage 2/3 model inspection) may live under `RYUJIN_AI\.agents\skills\` for Antigravity-assisted research, while RYUJIN's production plugin/MCP host architecture remains cleanly decoupled in Stage 11.

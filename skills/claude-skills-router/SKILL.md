---
name: claude-skills-router
description: >-
  Search and load any of the 406 skills, 133 reference agents,
  and 180 reference commands from the locally installed alirezarezvani/claude-skills
  library. Use before starting non-trivial tasks across engineering, frontend, backend, debugging,
  testing, review, security, DevOps, AI/ML, product, UX/UI, marketing, SEO, CRO, finance,
  compliance, project management, research, business ops, commercial, video, HTML docs, or productivity.
---

# Claude Skills Library Router

All **406 unique skills**, **133 reference agents**, and **180 reference commands** from `alirezarezvani/claude-skills` (v2.14.20) are installed locally in `~/.gemini/config/plugins/cs-*/`.

## How to Find & Use a Skill

1. **Search by English keywords** (translate non-English requests to concise English keywords when querying):
   ```powershell
   python "$env:USERPROFILE\.gemini\config\plugins\claude-skills-router\skills\claude-skills-router\scripts\find_skill.py" "<keywords>" --top 6
   ```
   Optional flags:
   - `--domain <name>` (e.g., `engineering`, `engineering-team`, `marketing-skill`, `product-team`, `ra-qm-team`, `finance`, `c-level-advisor`)
   - `--type skill|agent|command|all`
   - `--domains` (list all 21 domains and counts)
   - `--show <exact-name>` (exact path and bundled scripts)

2. **Read the top 1–2 matching `SKILL.md` files** using `read_file` on the absolute `Path:` printed by `find_skill.py`.
3. **Apply the skill's workflow, checklists, and guardrails** to the current task. Read `references/` files or run bundled stdlib Python scripts under `scripts/` only when directly helpful.
4. **Stay lean:** Do not load unrelated skills or dump full catalogs into context.
5. **Respect precedence:** Higher-priority user instructions, workspace `AGENTS.md` / `GEMINI.md` rules, and safety boundaries always override skill guidance (for example, do not spawn subagents if a workspace forbids them, and do not mutate production without authorization).

## Full Catalog

Browse the complete catalog at:
`~/.gemini/config/plugins/claude-skills-router/catalog/CATALOG.md`

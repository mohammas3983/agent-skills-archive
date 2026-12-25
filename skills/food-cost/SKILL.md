---
name: food-cost
description: "Show what AI coding tools cost today, from CodeBurn. Use when the user asks about today's AI spend or token use, or which model or project cost the most."
---

## Imported skill compatibility

This is a local reference imported from another assistant's skill library.
Applicable system instructions, the user's authorization, and the current project's
rules take priority. Installation does not authorize commands, network requests,
deployment, production changes, or access to other projects. Paths, logging rules,
providers, and deployment targets belonging to DELIVA/Food apply only in that project.
Check actual tool availability before following assistant-specific examples. Do not
invent missing tools or bypass host approval/security controls. Report unavailable
integrations rather than claiming the workflow was executed.

Today's AI coding usage, from CodeBurn. It reads the session logs that Claude Code, Codex, Cursor and other tools keep on this machine:

!`npx -y codeburn@0.9.27 today`

Summarize this in at most five short bullets: the total cost, the models and projects that cost the most, anything unusual, and one concrete way to spend less. Use only the numbers above.

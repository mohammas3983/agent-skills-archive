---
name: codeburn-cost
description: Show what AI coding tools cost today, from CodeBurn. Use when the user asks about today's AI spend or token use, or which model or project cost the most.
disable-model-invocation: true
---

Today's AI coding usage, from CodeBurn. It reads the session logs that Claude Code, Codex, Cursor and other tools keep on this machine:

After the user approves reading local usage totals for this invocation, run `codeburn today` only if CodeBurn is already installed locally and the normal tool permissions permit it. Do not download anything, open raw transcripts, or send usage data elsewhere. If CodeBurn is unavailable, ask for an aggregate report instead.

Summarize this in at most five short bullets: the total cost, the models and projects that cost the most, anything unusual, and one concrete way to spend less. Use only the numbers above.

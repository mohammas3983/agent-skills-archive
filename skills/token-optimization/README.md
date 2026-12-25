# fbs-skill-token-optimization

A Claude Code skill that reduces token consumption and API costs by guiding efficient file reading, model selection, context management, prompt patterns, and subagent usage.

## Overview

This skill is a behavioral modifier for Claude Code sessions. When active, it changes how Claude operates — minimizing wasted tokens without sacrificing output quality. It targets the biggest cost drivers: unnecessary file reads, excessive thinking budgets, unoptimized model selection, and context bloat.

**Estimated savings:** 30-60% reduction in monthly Claude Code/API spend.

## What It Does

| Area | Behavior |
|------|----------|
| **Model Selection** | Defaults to Sonnet (5x cheaper than Opus), Haiku for subagents, Opus only for complex reasoning |
| **File Reading** | Grep-first discovery, targeted reads with offset/limit, never re-reads files already in context |
| **Context Management** | Recommends `/clear` between tasks, `/compact` when context grows, focused single-task sessions |
| **Thinking Budget** | Matches `/effort` to task complexity — low for simple edits, full for architecture/security |
| **Subagent Efficiency** | Isolates verbose operations (tests, logs), caps at 3 parallel agents, uses cheaper models |
| **Response Efficiency** | Concise output, no echoing file contents, no unsolicited suggestions |
| **CLAUDE.md Hygiene** | Keeps CLAUDE.md under 200 lines, moves specialized content to on-demand skills |
| **Caching & Batch** | Prompt caching strategies (90% savings), Batch API guidance (50% discount) |

## Prerequisites

- [Claude Code](https://claude.ai/code) (CLI, desktop app, or IDE extension)
- An Anthropic API key or Claude Pro/Max subscription

## Installation

### Option A: Global (all projects)

1. Copy the skill to your Claude skills directory:

```bash
mkdir -p ~/.claude/skills/token-optimization
cp SKILL.md ~/.claude/skills/token-optimization/SKILL.md
```

2. Add to your `~/.claude/CLAUDE.md`:

```markdown
### Token Optimization
**Location:** `~/.claude/skills/token-optimization/SKILL.md`

Reduces token consumption and API costs across all sessions:
- Model selection strategy (Sonnet default, Haiku for subagents, Opus for complex reasoning)
- File reading efficiency (targeted reads with offset/limit, Grep-first pattern)
- Context management (/clear between tasks, /compact when context grows)
- Thinking budget control (match /effort to task complexity)
- Subagent efficiency (isolate verbose work, never Opus for search tasks)
- Prompt caching and batch API strategies
```

3. Restart Claude Code.

### Option B: Project-specific (one repo)

1. Copy into your project:

```bash
mkdir -p .claude/skills/token-optimization
cp SKILL.md .claude/skills/token-optimization/SKILL.md
```

2. Add the same block to your project's `.claude/CLAUDE.md`.

## Quick Reference

### The 5-Second Decision

```
Simple task? (edit, format, read, explain)
  → /effort low + Sonnet

Standard task? (feature, bug fix, refactor)
  → Default effort + Sonnet

Complex task? (architecture, security, debugging)
  → Full effort + Opus (if Sonnet struggles)
```

### Top 5 Token-Saving Habits

1. **Read targeted lines, not whole files** — use offset/limit after Grep
2. **Clear between tasks** — `/clear` resets context cost to zero
3. **Use Sonnet by default** — 5x cheaper, handles 80%+ of work
4. **Reduce thinking on simple tasks** — `/effort low` cuts thinking tokens 75%
5. **Delegate verbose work to subagents** — isolate tests/logs from main context

## Pricing Reference (2026)

| Model | Input | Output | Cache Read (90% savings) |
|-------|-------|--------|--------------------------|
| Opus 4.6 | $15/MTok | $75/MTok | $1.50/MTok |
| Sonnet 4.6 | $3/MTok | $15/MTok | $0.30/MTok |
| Haiku 4.5 | $1/MTok | $5/MTok | $0.10/MTok |

## Skill Contents

- [`SKILL.md`](SKILL.md) — The full skill file (10 sections, ~550 lines)

## License

MIT

## Contact

FBS IT Team — Frank Batten School of Leadership and Public Policy, University of Virginia

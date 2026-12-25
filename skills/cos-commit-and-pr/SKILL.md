---
name: cos-commit-and-pr
description: "Write clear commit messages and pull request descriptions that explain what changed and why."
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

# Commit messages and PR descriptions

## Commit message

- **Subject**: imperative mood, at most about 60 characters, no trailing period. "Fix login redirect loop", not "Fixed stuff".
- **Body** (after a blank line): *why* the change was needed and what it does, in plain sentences. Mention the user-visible effect and anything a reviewer should know. Wrap at about 72 characters.
- One logical change per commit.

## Pull request description

1. **Problem**: what was wrong or missing, ideally with how to reproduce it.
2. **Change**: what this PR does, at the level of behaviour, not a file list.
3. **Verification**: which tests you ran, what you checked by hand, with results.
4. **Risks and follow-ups**: anything not covered, known limitations.

Keep it short, factual and free of filler. Link the issue it closes.

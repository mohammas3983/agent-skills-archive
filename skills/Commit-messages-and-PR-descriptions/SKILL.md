---
name: "Commit messages and PR descriptions"
description: "Write clear commit messages and pull request descriptions that explain what changed and why."
---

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

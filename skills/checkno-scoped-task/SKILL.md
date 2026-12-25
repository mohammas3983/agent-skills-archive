---
name: checkno-scoped-task
description: Use for any implementation, review, test or UX change in the Checkno project when you need to keep token usage small, scope edits narrowly, preserve legacy mobile APIs and avoid production changes.
---
# Small bounded Checkno task
1. Read root `AGENTS.md` and only the one domain document needed.
2. State a one-paragraph plan: exact feature, max 5 target files, expected tests, mock data strategy.
3. Search only necessary symbols and exact files; avoid reading entire `server.js` or dumping whole repo.
4. Implement the smallest vertical slice in a branch/worktree distinct from other agents.
5. Run only targeted tests/types/linters; full suite at milestone end.
6. If outside-scope changes or production/deployment access needed, stop and report a proposal. Never auto-approve them.
7. End with summary <=200 words and `docs/CURRENT_HANDOFF.md` details: files, tests, one remaining issue, next task.

---
name: cos-refactor-safely
description: "Improve the structure of existing code without changing what it does, in small verified steps."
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

# Refactor safely

1. **Make sure tests cover the behaviour** you are about to touch. If they don't, add characterisation tests first.
2. **One kind of change at a time**: rename, extract, move or simplify, never all at once, and never mixed with new features or bug fixes.
3. **Small steps**, running the tests after each one.
4. **Keep the public interface stable** unless changing it is the goal; update every caller if it changes.
5. Follow the surrounding code's style and patterns.
6. Summarise what moved and why, and confirm that behaviour is unchanged (tests, types, a quick manual check).

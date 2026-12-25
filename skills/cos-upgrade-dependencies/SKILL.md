---
name: cos-upgrade-dependencies
description: "Upgrade a project dependency or runtime safely: read the changelog, change one thing at a time and verify."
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

# Upgrade dependencies

1. **List what is outdated** and why each upgrade is wanted (security fix, feature, support ending).
2. **Read the changelog and migration notes** between the current and target version, especially breaking changes.
3. **Upgrade one package (or one related group) at a time.** Commit each separately.
4. **Apply the required code changes**, then run build, type checks and tests.
5. **Check the lockfile diff** for surprising transitive changes.
6. Report what changed, what needed code changes and anything left for later.

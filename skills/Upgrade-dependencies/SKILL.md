---
name: "Upgrade dependencies"
description: "Upgrade a project dependency or runtime safely: read the changelog, change one thing at a time and verify."
---

# Upgrade dependencies

1. **List what is outdated** and why each upgrade is wanted (security fix, feature, support ending).
2. **Read the changelog and migration notes** between the current and target version, especially breaking changes.
3. **Upgrade one package (or one related group) at a time.** Commit each separately.
4. **Apply the required code changes**, then run build, type checks and tests.
5. **Check the lockfile diff** for surprising transitive changes.
6. Report what changed, what needed code changes and anything left for later.

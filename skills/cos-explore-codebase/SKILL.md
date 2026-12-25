---
name: cos-explore-codebase
description: "Build a quick, accurate map of an unfamiliar project before changing it: structure, entry points, conventions and how to run it."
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

# Explore an unfamiliar codebase

Use this before making changes in a project you have not seen.

1. **Read the top-level docs**: README, CONTRIBUTING, any AGENTS.md or docs folder.
2. **Find how to build, run and test**: package manifests, Makefile, CI workflow files. Run the tests once to know the baseline.
3. **Map the structure**: list the top-level folders and say what each is for in one line.
4. **Find the entry points**: main files, routes, CLI commands, exported APIs.
5. **Follow one real flow end to end** related to the task, from input to output.
6. **Note the conventions**: naming, error handling, test style, formatting. New code should look like the surrounding code.
7. Summarise the map in under 15 lines before starting work, and say what you still don't know.

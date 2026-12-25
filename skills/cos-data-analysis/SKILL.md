---
name: cos-data-analysis
description: "Analyse a CSV, spreadsheet or dataset carefully: inspect it, clean it, answer the question and show how you got there."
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

# Data analysis

1. **Inspect before analysing**: row and column counts, column types, a few sample rows, missing values, duplicates, obvious outliers.
2. **Restate the question** in terms of the columns you will use.
3. **Clean transparently**: list every filter, fix or dropped row and why. Never silently drop data.
4. **Compute** with code (Python, SQL or spreadsheet formulas) rather than by eye, and keep the code so it can be rerun.
5. **Sanity-check results**: totals add up, percentages make sense, units are right.
6. **Present**: the answer first, then a small table or chart, then caveats (sample size, missing data, correlation vs causation).

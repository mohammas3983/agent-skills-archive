---
name: cos-performance-investigation
description: "Find out why something is slow by measuring first, fix the real bottleneck, and prove the improvement with numbers."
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

# Performance investigation

1. **Define slow**: which action, how slow now, how fast it needs to be.
2. **Measure before changing anything**: timings, a profiler, query plans, network traces. Reproduce with realistic data.
3. **Find the bottleneck** in the measurement: the part that dominates the time. Ignore everything else for now.
4. **Fix that part**, typically less work (fewer calls, queries or re-renders), caching, better algorithms or indexes, or doing it later.
5. **Measure again** under the same conditions and report before and after numbers.
6. Keep correctness: run the tests, and watch memory and error rates as well as speed.

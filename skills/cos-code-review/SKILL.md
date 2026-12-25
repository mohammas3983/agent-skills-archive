---
name: cos-code-review
description: "Review a change for correctness, safety and clarity before it is merged, and report only findings that matter."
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

# Code review

Use this when asked to review a diff, a pull request or recently changed files.

## Method

1. **Understand the intent first.** Read the description, the linked issue and the tests. Say in one sentence what the change is meant to do.
2. **Read the whole change**, not just the first file. Note every file touched and why.
3. **Check correctness against the intent.** For each changed function, ask what inputs reach it, what it returns on every path, and what happens on errors, empty values, concurrency and retries.
4. **Check safety.** User input reaching a shell, file path, SQL, HTML or URL; secrets in logs; permissions widened; data deleted or overwritten.
5. **Check the tests.** Does a test fail without the change? Are the edge cases from step 3 covered?
6. **Run what you can:** the tests, the type checker, the linter.

## Reporting

- Report **findings, not impressions.** Each finding names the file and line, the concrete failure ("with an empty list this returns undefined and the caller crashes"), and a suggested fix.
- Order by severity: bugs and security first, then missing tests, then clarity.
- Leave out style preferences the project's formatter would settle, and anything you are not confident about. Five real findings beat twenty maybes.
- If nothing is wrong, say so plainly and mention what you checked.

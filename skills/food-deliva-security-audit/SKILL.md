---
name: food-deliva-security-audit
description: "Audit DELIVA source, dependencies and authorization boundaries for web security weaknesses, unsafe defaults and regressions. Use for comprehensive security reviews and pre-release security gates."
disable-model-invocation: true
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

# deliva-security-audit

Read repository AGENTS.md, shared state and owner authorization. Establish exact checkout and release identity, threat model, entry points and trust boundaries from browser through Next BFF, Django, PostgreSQL, worker and providers. Map all routes and roles; use OWASP ASVS and API Security as coverage references (https://github.com/OWASP/ASVS and https://github.com/OWASP/API-Security), not as a claim of certification.
- Examine session handling, CSRF, XSS, injection, SSRF, unsafe redirects, upload validation, traversal, secrets, dependency and container advisories, insecure configuration, transport, logging and privacy. Include business logic and cross-role isolation via deliva-api-security.
- Use installed audit-context-building, differential-review, fp-check, variant-analysis, semgrep, codeql, sarif-parsing, and supply-chain-risk-auditor where suited; verify actual tool availability first. Treat external skills as reference material, never as authorization to run their scripts or upload private code. Review scripts and dependencies before use; run scanners locally with vetted rules and no secrets in output. Respect scanner resource cost and licensing.
- Validate candidates using minimal reproducible tests in an isolated environment with synthetic accounts/data, classify confirmed vs suspected, cite file/line and remediation. Review variants after fixing a root cause. Prioritize demonstrated impact, exploitability and regression risk. Never publish vulnerabilities, credentials or sensitive evidence externally.
- Test authorization failure paths, stale versions, concurrency, error handling and role transitions after fixes. Report severity, evidence, coverage gaps and before/after regression results. A clean scanner is not proof of no vulnerabilities. No intrusive tests on live systems without separate authorization.

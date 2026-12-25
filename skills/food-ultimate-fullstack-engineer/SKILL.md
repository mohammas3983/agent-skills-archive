---
name: food-ultimate-fullstack-engineer
description: "Engineer, integrate, audit, secure and test existing or new React/Next.js TypeScript and Django/DRF applications; use for concrete full-stack development, API integration, security/authorization reviews or production-readiness checks, not unrelated tasks."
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

# Ultimate Fullstack Engineer

Treat repository reality, the user's current request and applicable authorization as authoritative. Default to Persian RTL explanations and reports; keep code, protocol names and paths in English. Do not install dependencies or replace architecture merely because a reference mentions them.

## Route the work

1. **Discover before editing:** read applicable instructions, targeted sources and tests, Git status/diff, lockfiles, server versions, migrations, runtime contracts and existing Preview/mock boundaries. Keep unrelated work untouched. Choose smallest useful plan and measurable acceptance criteria.
2. **Implement and integrate:** select only needed references below. Protect server-side permissions; bind UI to actual verified endpoints; propagate authentication, cookies, CSRF, errors and account scopes; separate Demo from real features. Do not silently make mock endpoints appear live.
3. **Verify with evidence:** targeted unit/API/browser tests, typechecks, lint and security checks proportionate to risk; distinguish PASS/FAIL/BLOCKED/NOT RUN. Use realistic negative cases, account/role switches, network failures and inaccessible UI states.
4. **Review and deliver:** inspect final diff, ask for independent read-only review for substantial/risky changes when available, report source-backed changes, unresolved risks and release decision. No commit, deploy, SMS, email, backup export, database destruction or active external scan without matching authorization. Never print or persist credentials.

## References — load only what the task needs

| Task | Reference |
|---|---|
| Discovery, architecture and route ownership | [architecture](references/architecture.md) |
| UI, responsive design and product consistency | [frontend](references/frontend.md), [accessibility](references/accessibility.md) |
| React 19+, Next 16+, TypeScript, caching | [react-nextjs](references/react-nextjs.md) |
| Django, DRF, migrations and background jobs | [django-drf](references/django-drf.md), [database](references/database.md) |
| Consumer/provider schema and integration matrix | [api-contracts](references/api-contracts.md) |
| Sign-in, OTP, sessions | [authentication](references/authentication.md) |
| RBAC, object isolation, tenant boundaries | [authorization](references/authorization.md), [rcl-rls-review](references/rcl-rls-review.md) |
| Security assessment, threat model, safe scans | [security-audit](references/security-audit.md), [secure-code-review](references/secure-code-review.md) |
| Dependencies, packages, build supply chain | [dependency-security](references/dependency-security.md) |
| Pytest, Playwright and contract tests | [testing](references/testing.md) |
| Measured speed, query and rendering issues | [performance](references/performance.md) |
| CI/CD, backups, SMTP and operations | [devsecops](references/devsecops.md) |
| Release decision | [production-readiness](references/production-readiness.md) |
| Reports and evidence | [reporting](references/reporting.md) |

## Deterministic helpers

Scripts need Python 3.10+ standard library and default to **local non-destructive analysis**. Read each script's `--help` first; optional external scanners are detected rather than installed. They never infer success from absent tools.

- `scripts/repository_inspector.py <repo> --json` — redacted architecture inventory and Git status.
- `scripts/dependency_audit.py <repo> --json` — manifests/lockfiles and optional local `--run-installed` scanners; no automatic network upload.
- `scripts/api_contract_checker.py --openapi <schema.json|yaml> --matrix <matrix.json> --json` — verify declared path/method presence; YAML needs already-installed PyYAML or use JSON.
- `scripts/security_check_runner.py <repo> --json [--execute]` — availability and opt-in, bounded local static tools; no dynamic probing.
- `scripts/report_generator.py --input <findings.json> --output <report.md>` — Markdown report with explicit verdict and limits.

Templates in `assets/` support audit reports, review and endpoint matrices. `evals/` contains independent positive/negative scenarios, not production test claims. Persian usage, setup and maintenance notes: [README](README.md).

# Production Readiness Gate

Require an evidence-backed decision: READY / READY WITH ACCEPTED RISKS / BLOCKED / NOT ASSESSED. A successful local test or CI lint does not mean READY.

At minimum review: threat model, real auth/RBAC and IDOR negative tests, OTP identity binding, CSRF/session config, dependency scanning, migrations and rollback, verified integration matrix (no Preview critical paths), managed secrets, HTTPS/proxy/DNS, legal/privacy retention, DB backups and independent restore test, SMTP delivery and opt-out, observability/alerts, error budgets, failure drill, load test and manually authorized deploy plan.

Assign owner, date, evidence, status and acceptance for each risk. Do not bypass gates silently. Use [assets/production-checklist.md](../assets/production-checklist.md) and [reporting](reporting.md).

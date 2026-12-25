---
name: deliva-production-hardening
description: Review DELIVA deployment configuration and release readiness, including Nginx, Docker, TLS, secrets, private services, backups, observability and safe rollback. Use for production hardening and release gates.
---

# deliva-production-hardening

Read current deployment runbooks, owner permissions and active agent claims. Inspect actual configuration and image/revision identity with authorized read-only checks. Separate local prepared config, staging verification and live deployed evidence.
- Review TLS, trusted hosts/proxies, secure cookies, HSTS readiness, security headers/CSP, private network exposure, minimal ports, least privilege, container image pinning, resource limits, health checks, timeouts, log rotation, secret injection and safe redaction. Avoid fail-open defaults and validate that production cannot use synthetic adapters, test credentials or debug mode.
- Review CDN cache boundaries, origin protection and rate limits with deliva-ddos-protection; ensure media range requests and ACME renewal work and that mail/SSH/unrelated services survive. Prefer staged configs and dry-run validation; plan exact rollback, don't make broad firewall or DNS changes on assumption.
- Inspect dependency/container advisories locally with installed supply-chain-risk-auditor and available vetted tools (Trivy, Gitleaks, npm/pip audit); keep secrets out of logs, do not upload source or secrets to remote scanners. Treat findings as candidates until verified.
- Establish backup encryption, retention, independent copy and isolated restore evidence, DB migration reversibility, readiness, worker health and alerting. Avoid adding Redis, collectors, scanners or multiple replicas to a constrained host without measured capacity.
- Gate release on security, four-role browser/function regressions, capacity and recoverability. Verify exact artifact, deployment diff, smoke and rollback plan. Do not deploy, change live DNS/WAF/firewall, rotate secrets, install system services or operate providers without applicable explicit authorization. Report unverified gates and residual risks.

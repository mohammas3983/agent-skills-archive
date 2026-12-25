# Risk-Based Security Audit

Scope with an explicit target, ownership and allowed operations. Use OWASP ASVS 5, Top 10, API Top 10, WSTG/Cheat Sheets and applicable CWE. Adapt threat cases to implemented features: auth/session, BOLA/IDOR, CSRF/CORS, XSS, SSRF, SQLi, unsafe upload, webhook replay, race conditions, exposed secrets, cache leaks and misconfigured deployment.

Default to local read-only code/config/tool checks; do not run active scans against public or third-party systems without separately authorized scope. Static tools: Semgrep/Bandit; dependencies: pip-audit/npm audit/OSV; secret detection: Gitleaks; container: Trivy; SAST: CodeQL; DAST: ZAP only on explicitly approved target. Detect availability, input scope, data-upload risk and exit status. Avoid sending secrets or private source to cloud scanners.

Classify findings by evidence and confidence, give precise file/line or test, root cause, affected permissions, safe reproduction, fix and regression. Distinguish a verified exploit from plausible risk and do not equate an empty scan with security certification. Use [reporting](reporting.md) and [assets/security-report-template.md](../assets/security-report-template.md).

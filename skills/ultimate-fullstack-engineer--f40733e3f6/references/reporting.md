# Engineering and Security Reporting

Write Persian RTL-friendly Markdown with technical identifiers unchanged. Begin with scope, verified source state and overall decision. Record outcomes, endpoint/role matrix, severity-prioritized source-backed findings, evidence/test command+exit, changes and remaining risks. Use an evidence timestamp and explicit Preview/Mock vs live distinctions. Never include API tokens, cookies, code values, personal phone numbers or SMTP credentials.

For security findings include ID, severity, confidence, file:line, root cause, impact, safe reproduction, remediation, regression and test status. For deployments include an acceptance gate, owner and rollback note. Preserve failed attempts and describe corrections; do not rewrite history as all green.

Reusable formats: [security report](../assets/security-report-template.md), [code review](../assets/code-review-template.md), [API matrix](../assets/api-contract-matrix.md), [readiness](../assets/production-checklist.md). The `report_generator.py` script accepts explicit JSON data, not invented assessments.

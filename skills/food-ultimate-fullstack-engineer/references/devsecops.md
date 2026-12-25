# DevSecOps, Backup, Email and Observability

Inspect actual infrastructure: Docker/Compose, CI permissions, reverse proxy, app server, HTTPS/TLS, HSTS, CORS/CSRF, environment isolation, logging, monitoring and rollback. Avoid root containers and plaintext secrets; pin actions/images where appropriate.

For automated backup, distinguish **schedule configuration** from a functioning scheduled worker. Implement server-side scheduler only with approved deployment/worker strategy. Define full/differential backups, encryption, destination access, retention, retries, audit and restore test. Make email delivery explicit: SMTP host/port/TLS/from/recipients, secret-only password storage, server-side connection test with user approval, size limits, attachment encryption and least-privilege. Never expose SMTP password in GET responses or browser storage.

For OTP notification rules and media management, require RBAC, immutable audit/versions, change previews and safe failure states. Schedule changes and real email/SMS sending are external side effects and need authorized scope. Preparation != deployed operation.

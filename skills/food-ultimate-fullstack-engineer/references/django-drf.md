# Django / DRF Engineering

Trace URL → authentication → permission → serializer → service/view → ORM and error handler. Inspect migrations and existing models before adding fields. Enforce role and object permissions on every read and mutation, never only in React. Prefer transactions and database constraints for financial/stock/OTP invariants and row locks for concurrent writes; test the actual database engine where locking semantics matter.

Normalize and validate incoming values; resist mass assignment and unsafe serializer fields. Use pagination/filtering, constrained querysets, `select_related`/`prefetch_related` where measured, privacy-safe audit logs, idempotency where retries are plausible and structured error envelopes. Guard uploads by file type, size, ownership and storage location. Prefer services/tasks over model signals for important side effects requiring traceability.

Use Django checks, targeted pytest, migration drift, OpenAPI and `check --deploy` with a suitable production-like configuration. Do not claim a long-running `--noreload` process picked up changed source until it has actually restarted. Background jobs and email delivery require workers/SMTP and observable execution, not just saved configuration.

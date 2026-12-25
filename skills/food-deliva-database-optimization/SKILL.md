---
name: food-deliva-database-optimization
description: "Measure and optimize DELIVA PostgreSQL and Django ORM query performance, indexes, connection limits and transactional contention while preserving data and financial integrity."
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

# deliva-database-optimization

Read backend shared state, schemas/migrations, current queryset callers and deployment resource budgets. Profile representative isolated PostgreSQL queries with query counts, durations, cardinalities and safe EXPLAIN plans. Compare cold/warm runs; do not rely on SQLite for PostgreSQL concurrency behavior.
- Find serializer/ORM N+1, unbounded scans, needless counts and sorts, oversized row selection and avoidable round trips. Apply select_related/prefetch_related, projection, aggregation and pagination only when supported by evidence; ensure deferred fields do not trigger extra queries.
- Choose indexes for measured filters, joins and ordering, considering selectivity, write cost, disk, locks, migration safety, duplicate indexes and rollback. Use EXPLAIN ANALYZE only for safe isolated reads. Do not run costly analysis, DDL, maintenance or data mutation on live DB without approval.
- Bound pooled/persistent connections across processes, threads and worker replicas within actual PostgreSQL capacity; assess idle transactions, lock waits and slow queries. Avoid long network calls inside transactions where safely separable. Preserve atomicity, row locks, constraints, invoice immutability, ledger conservation, ownership and idempotency.
- Cache only justified safe data with bounded memory, correct identity/authorization, invalidation and expiry; Redis is optional. Verify stale cache and outage behavior.
- Measure before/after plans, p95 latency, query count, memory/CPU and errors with representative data sizes; test concurrent financial/order operations, migrations on isolated copy and rollback. Never reset production or shared review data.

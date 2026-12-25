# RCL / RLS Verification

**RCL is project-specific**, not an assumed universal standard. First search for a project-defined RCL policy or checklist. Otherwise explicitly label a configurable **Repository Review Checklist** as a local convention, covering: source/branch scope, coding rules, dependencies, secure configuration, user roles and permissions, API contracts, data isolation, tests, deployment controls, logging and documentation. Every item gets pass/fail/unverified/not applicable with evidence.

**RLS** means database Row-Level Security where applicable. First decide whether PostgreSQL RLS is required by threat model; Django ORM object isolation is a separate concern even when RLS is off. If enabled, test SELECT/INSERT/UPDATE/DELETE per DB role/tenant, policy activation, ownership bypass, privileged connections, default-deny, role switching and migration behavior. If not enabled, verify server-side queryset and object-level permissions with cross-account tests; do not claim UI filtering provides isolation.

Use [assets/production-checklist.md](../assets/production-checklist.md) as a customizable gate rather than a certificate.

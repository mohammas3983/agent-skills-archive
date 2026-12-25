---
name: deliva-api-security
description: Review and harden DELIVA API and BFF authentication, access control, payment, custody, OTP, provider and transactional business rules. Use for endpoint-level security changes and negative tests.
---

# deliva-api-security

Read current owner requirements and API contracts before work. Build an endpoint matrix of method, route, actor, object ownership, permission, state precondition, transaction/version/idempotency and expected rejection. Include browser BFF, direct Django endpoints, internal admin, workers and callbacks.
- Enforce server-side authorization for every object and operation; never trust client role, price, owner, status, amount or GPS identity. Test anonymous and all four roles with separate synthetic accounts, wrong owner/courier, role switch, expired session, guessed IDs and mass assignment. Verify filtered list scopes as well as detail/write scopes.
- Preserve CSRF, secure cookies, session invalidation, same-origin and trusted proxy rules. Validate schemas, bounded inputs, upload size/type, safe errors and privacy-safe logs.
- OTP: preserve cooldown, expiry, attempt budgets, resend/verify separation and provider-unknown state; no duplicate SMS or account enumeration. Verify independently with fake providers.
- Payment: preserve immutable invoices and method snapshots, trusted provider evidence for ONLINE, assigned courier collection authority for offline methods, separate delivery confirmation, supervisor-only reconciliation, atomic ledger and idempotent audit. Enforce pickup/custody and delivery ordering; reject stale versions, double-submit and replay. Test Mode A/B and race conditions.
- Use transactional isolated PostgreSQL tests and mocked external providers; no real messages, payment, university operations or live data mutation. Record endpoint coverage, confirmed issues, tests and unresolved policy questions.

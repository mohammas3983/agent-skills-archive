---
name: food-deliva-django-backend
description: "Review DELIVA Django/DRF write endpoints and worker transaction boundaries. Use for auth, OTP, stock, custody or financial state transitions and defensive regression review."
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

# DELIVA Django backend review

1. Start with the owner policy and server transition. In DRF, check permissions, role and object scoping before response or mutation. For lists and creation, check scoping or validated ownership explicitly. The BFF and browser-supplied owner are not authorization authorities.
2. Find the transaction that claims or updates a row. Check its reads, lock order, state/generation predicates, and constraints. For OTP, check that `select_for_update(skip_locked=True)` and the lease update occur in one transaction and that it commits before provider I/O. Finalize only the same generation and expected state; preserve unknown delivery instead of assuming the request can be replayed.
3. Distinguish source review from a concurrency result. When separately authorized, validate two-worker guarantees on isolated PostgreSQL with separate connections, a transactional test rather than a Django `TestCase` transaction wrapper, and a fake provider. This skill does not authorize provider calls or database runs.

References: Django 5.2 [transactions](https://github.com/django/django/blob/024c26b1e77ea5b1b158265167ade47927a64c06/docs/topics/db/transactions.txt) and [QuerySet locking](https://github.com/django/django/blob/024c26b1e77ea5b1b158265167ade47927a64c06/docs/ref/models/querysets.txt) (`select_for_update`). For queue and index details use the shared `supabase-postgres-best-practices` skill; for product contracts consult the backend's `AI_SHARED` and relevant tests.

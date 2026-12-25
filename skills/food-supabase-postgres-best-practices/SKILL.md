---
name: food-supabase-postgres-best-practices
description: "Review PostgreSQL queue locking, transaction boundaries, and multicolumn indexes for DELIVA. Use for OTP worker claims, concurrent state transitions, and slow queue queries; no Supabase service required."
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

# PostgreSQL practices for DELIVA

This is a reviewed subset of Supabase's PostgreSQL skill. Treat SQL snippets and performance figures as illustrations, not measured results. Read only the reference relevant to the task.

- **Queue claims:** [SKIP LOCKED](references/lock-skip-locked.md). Claim and persist the lease in one short transaction. Use this for queues, not to ignore locked rows in ordinary correctness-sensitive reads.
- **Transaction boundaries:** [short transactions](references/lock-short-transactions.md). Verify the claim commits before provider I/O. Finalize in a second transaction with the expected job state and challenge generation. A provider timeout is not a safe reason to replay a request. The reference's payment example is not DELIVA's payment workflow.
- **Queue query shape:** [multicolumn indexes](references/query-composite-indexes.md). Start from the actual filter and ordering. Do not recommend a migration or assert a performance gain without an authorized isolated plan and representative data.

For migrations, configuration, and backup/restore, use existing DELIVA runbooks and documentation for the deployed PostgreSQL version. This guide authorizes no DB mutation, extension installation, Supabase migration, or provider action.

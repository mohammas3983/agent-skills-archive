# Discovery and Architecture

Before editing, read project and nested `AGENTS.md`, targeted docs, Git status/diff/log, manifest/lock versions, entrypoints, routing, apps, migrations, API schema, tests and environment boundaries. Identify existing uncommitted changes by owner and avoid overwriting them. Compare implementation and design intent rather than replacing architecture with a preferred stack.

Draw a compact dependency map: browser route → frontend component/server handler → HTTP client/proxy → Django URL/view/permission → service/ORM → PostgreSQL/worker/provider. Mark each edge **REAL VERIFIED**, **IMPLEMENTED UNTESTED**, **PREVIEW/MOCK**, **MISSING** or **BLOCKED** with source path and tests. Define a smallest reversible task and acceptance criteria; add a risk or rollout note for migration and security-sensitive changes.

Use separate configuration for development, staging and production; never assert that a checked-in sample is a live service. Avoid redesigning unrelated modules. Record exact commands and exit codes if the workspace supports it.

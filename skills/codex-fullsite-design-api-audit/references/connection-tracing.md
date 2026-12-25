# Frontend, API, backend, data, and media connections

Use for every inventoried control, displayed data group, and media element. Audit actual behavior plus its implementation path. A functional backend endpoint and a working-looking frontend can still be disconnected.

## Build a per-control trace

Record the following links, using `unknown`, `not tested`, or `not applicable` with reasons instead of filling gaps by inference:

| Link | Evidence to retain |
|---|---|
| User contract | Page/control ID, role/fixture, intent, trigger, expected visible effect and persistence/permission requirements. |
| Frontend | Actual label/state, handler/component/hook or server render/action, source reference, validation, transformation, cache and fallback behavior. |
| Transport | Request method and sanitized path or operation name, payload/query field mapping, proxy/SSR/server-action chain, response status/schema, correlation evidence. |
| Backend | Matching route/resolver, authentication and permission logic, validation, service behavior, tenant/owner filters, documented contract. |
| Durable state | Permitted fixture record/field or media object, write outcome, independent reread, ownership, and resulting UI after a fresh session. |
| External system | Local adapter/mock/sandbox/live mode, actual external operation if authorized, delivery/settlement evidence, and missing confirmation. |

The ledger includes per-link verification status and evidence IDs, plus expected/actual outcomes, provenance, failed links, and the next concrete test. Reuse an evidenced shared link across controls explicitly, while checking each control's payload, role, rendering, and contextual differences.

Not every control should call an API. Navigation, disclosure, theme changes, and local draft editing can satisfy a local contract. Classify their backend link as NOT_APPLICABLE with a reason. Do not mark intentionally static copy or bundled decorative icons as broken server integration unless the requirements demand server ownership.

## Label actual provenance

Classify each data/media group as:

- Intentional static content/asset.
- Client fixture or generated demo content.
- Browser storage/cache/local state.
- Approved test data stored on the first-party server.
- First-party operational server data.
- External provider data.
- Mixed/fallback, identifying each branch.
- Unknown.

A local real database populated with fixtures proves server-backed test behavior, not operational provider data. A fallback may be legitimate, but disclose whether it conceals failure or appears falsely authoritative. Identify source, freshness, transformations, and caching for totals, counters, badges, options, permissions, statuses, charts, files, and lists—not just the main form.

Absence of a visible browser API request is not proof of disconnection: data may arrive through SSR, a server component/action, prefetch, cache, GraphQL, WebSocket, or another documented path. Trace that path with relevant source/runtime evidence. Conversely, an unrelated successful request does not prove the displayed value came from it.

## Check mapping and errors

Compare UI input to payload and response to displayed output for the same fixture/state. Verify types, IDs, field names, units/currencies, decimal precision, dates/timezones, locale formatting, status mapping, validation boundaries, pagination/filter/sort/search state, and permissions.

Exercise applicable success, empty, invalid, unauthorized/forbidden, expired session, timeout/offline/server error, partial response, and retry states using permitted test facilities. Check whether errors are visible and recoverable, submitted values survive appropriate failures, and stale/fixture data is clearly distinguished from a successful live result.

For mutations, trace create/edit/delete/cancel/submit/upload through the visible outcome and independent reread. HTTP 200 or a toast can accompany no durable write; HTTP 202 may represent pending work. Verify duplicate-submit prevention or idempotency and stale/concurrent changes where they affect the workflow. Use owned fixtures and bounded retries.

Network interception, mocks, and synthetic failures are useful for frontend recovery checks. Label them as such; they do not prove actual backend outage handling or provider integration. Preserve the original failure before any authorized fix.

## Verify persistence and isolation

For server-owned data, write a distinctive approved fixture value, reread through the appropriate API/backend path, reload the UI, and inspect it in a fresh authenticated browser context. A same-tab cached value is insufficient. Database/storage reads require applicable access and should expose only the fixture fields necessary to establish the result. Record unavailable storage access as a missing proof layer.

Use approved accounts A and B with distinct fixture records and isolated browser contexts to test server ownership. Also test logout/login and account switching in a shared context to detect stale client caches or local state. If B sees A's data without a new request, record the observed cross-account display leak; a server authorization breach still needs server evidence.

Check role boundaries in both UI and backend behavior. Hidden buttons alone do not enforce permissions. Use known owned/other-approved-fixture IDs and expected denied actions within authorization. Separate read, write, upload/download, and list/filter isolation. Do not probe arbitrary users or IDs.

A process restart may help test persistence only when authorized and safe in the target environment. Routine audit evidence does not require disrupting a live service.

## Trace server media end to end

For each image/avatar/document/video group, follow selection or upload → request → validation → persisted media record/object → retrieval URL → response → rendered element → fresh-session display. Inspect source/fallback branches and the actual asset used after loading.

Distinguish temporary blob/object URLs, base64 previews, bundled placeholders, remote stock images, CDN caches, and server-owned stored media. A CDN-looking URL or an upload endpoint definition alone cannot establish successful server storage. A preview can remain after upload failure.

Check authorized file-type/size/dimension handling, meaningful progress/errors, replacement/deletion semantics, correct ownership/read permissions, expired/private links, responsive quality, broken/missing media, caching after account switch or replacement, and accessible alternatives. Keep signed URLs, private files, and personal metadata out of shared evidence.

## Reconcile frontend and backend inventories

Cross-reference every control/data group to a trace, including intentionally local behavior. Then reconcile known backend routes/schema operations with observed UI consumers, background jobs, integrations, or API-only consumers.

An unmapped endpoint is an integration question, not automatically a defect. Classify it as intentional API-only/background functionality, obsolete/missing consumer when established, or unresolved. A schema proves a described contract; compare implementation and actual permitted runtime behavior before marking a connection verified.

Continue read-only source/contract review and safe fixture scenarios while a provider/role step is blocked. Local tests do not authorize real SMS, billing changes, paid map requests, financial transactions, or arbitrary external endpoint execution. Reuse existing valid authorization; identify any genuinely missing permission immediately before the concrete external action. Report mock, sandbox, request acceptance, handset delivery, verification, and settlement as distinct outcomes when relevant.

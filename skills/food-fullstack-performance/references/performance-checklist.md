# Performance coverage checklist

For a comprehensive audit, retain the IDs below and give each an evidence-backed status. A mechanism already present still needs runtime verification. For a targeted fix, inspect only the relevant items. Prefer existing framework facilities; add dependencies or services only when justified by evidence, capacity, and authorization.

## Browser and application UX

| ID | Practice | Implementation and verification |
|---|---|---|
| P01 | Skeletons | Preserve page chrome and approximate content geometry during loading; use lightweight accessible route/section placeholders, a real error/empty state, and reduced motion. No artificial delay, decorative media competing for bandwidth, or fake progress. Test slow navigation and CLS. |
| P02 | Modern images | Serve appropriately sized WebP or AVIF where supported and beneficial, with fallback as needed; use responsive sizes, correct dimensions, and compare actual bytes/decode time. Do not destroy originals or change formats for SVG/icons/video unnecessarily. |
| P03 | Deduplicate API reads | Share in-flight requests and cache identical safe reads by normalized query and identity/role/tenant. Invalidate or cancel on mutation, role switch and logout; never coalesce unrelated writes. Count requests under multiple consumers and rapid navigation. |
| P04 | Debounced autocomplete | Debounce input (start around 250–350 ms, tune to behavior), cancel superseded reads, reject stale responses, handle IME composition, empty queries and keyboard navigation. Test fast typing and out-of-order responses. |
| P05 | Pagination | Bound server page size, use stable deterministic ordering and cursor pagination where appropriate, preserve filters and permission scopes. Test next/previous, concurrent writes, large datasets and count cost. |
| P06 | CDN | Serve versioned public static assets from an appropriate CDN when measured beneficial. Verify CORS, MIME, compression, range requests, cache key/variants, regional access and origin fallback. Never publicly cache private API responses. |
| P07 | Stream AI output | For existing AI features, stream available chunks using SSE or a readable stream; flush through proxies, handle disconnect, abort, completion and failure, and batch rendering. Measure time to first useful chunk. Do not add an AI feature simply to implement this item. |
| P08 | Optimistic UI | Update reversible low-risk UI immediately with pending state, reconcile authoritative data, rollback on failure and handle conflicts/idempotency. Do not falsely confirm payment, custody, delivery, authentication, permissions or inventory. |
| P09 | Below-fold lazy loading | Defer noncritical images/media until near viewport; reserve dimensions. Keep LCP/hero image eager and appropriately prioritized. Verify waterfall, scroll and slow network. |
| P10 | Concurrent independent requests | Remove avoidable sequential waterfalls with bounded concurrency. Preserve dependencies, ordering, side effects, rate limits and connection budget. Avoid request bursts or unlimited Promise.all. |
| P11 | Server/static rendering | Prefer server components, SSR, SSG or incremental regeneration according to freshness, personalization and CPU budgets. Do not statically cache private role pages or stale transactional state. Verify HTML, hydration and invalidation. |
| P12 | Defer external scripts | Load optional third-party scripts after initial content or during idle/interaction, preserve security and consent requirements, measure main-thread and network impact. |
| P13 | Route-based JS splitting | Use framework route splitting and dynamically load heavy map, chart, editor or animation modules only where needed. Check route bundle/transfer sizes and loading/error boundaries. |
| P14 | Virtualized long lists | Window genuinely long client lists; preserve keyboard focus, row identity, semantic access, scroll position and server pagination. Test high item counts and accessibility. |
| P15 | Avoid redundant renders | Profile real interactions; narrow state/context subscriptions, stabilize keys and derived values, memoize only expensive measured paths. Avoid blanket memoization and stale closures. |
| P16 | Browser caching | Version static assets with long-lived immutable cache directives; use appropriate validation for mutable public data and private/no-store policies for sensitive content. Test cold/warm, role switches and fresh deployment. |
| P17 | Self-hosted fonts | Use local licensed WOFF2 fonts, appropriate Persian/Latin glyph coverage and only required weights, font-display and metric-compatible fallback. Preload only critical files; measure text visibility and CLS. |

## API, data, and deployment

| ID | Practice | Implementation and verification |
|---|---|---|
| P18 | Background jobs | Move heavy deferrable work to an existing durable worker; use bounded queues, idempotency, retry limits/backoff, explicit pending/error and observability. Enqueue after transaction commit where appropriate. Preserve deadlines and recovery; verify duplicate jobs and failure. |
| P19 | Eliminate N+1 queries | Profile serializers and ORM loops with representative page sizes. Use joins, select_related, prefetch_related, bulk queries or aggregation as appropriate. Verify bounded query counts and memory. |
| P20 | Response compression | Enable gzip or supported Brotli for compressible responses at the proper layer; avoid double compression and already-compressed media. Consider CPU, Vary, streaming and compression side channels around secrets. Inspect negotiated headers and transfer sizes. |
| P21 | Redis for hot reads | Cache repeated expensive safe reads where measured useful, with TTL, versioned keys, authorization-aware scope, invalidation, stampede prevention, memory bounds and safe cache outage behavior. Reuse an existing cache if suitable; do not introduce Redis for a trivial workload or cache OTPs, credentials or sensitive transactional truth. |
| P22 | Remove unused dependencies | Check static/dynamic imports, config, build, scripts, transitive and runtime usage before removing dependencies. Do not delete lockfiles or unrelated files. Validate clean reproducible build and affected paths; respect cleanup permissions. |
| P23 | External API timeouts | Set bounded connect/read and total deadlines with cancellation, retry budgets and jitter only for retry-safe operations. Propagate deadlines through BFF, worker and provider; treat ambiguous side effects as unknown and reconcile, not blind retry. |
| P24 | Database indexes | Use representative query plans (EXPLAIN ANALYZE only on safe isolated reads), index frequent selective predicates/joins/orderings as evidence supports. Account for composite ordering, write cost, locks, migration safety and redundant indexes. |
| P25 | OpenTelemetry | Trace slow backend requests across app/BFF, DB, workers and providers when appropriate. Use bounded sampling, low cardinality, timeouts and PII/secret redaction; prefer existing instrumentation and an approved exporter. Validate spans/correlation and overhead. |
| P26 | App/DB proximity | Measure inter-service RTT and actual geographic placement; co-locate app and DB in suitable private region/network where possible. Consider latency to users, providers and availability; never move production data without approval. |
| P27 | Read needed columns | Project only necessary data with ORM values/only/defer or explicit SQL; check serializer access to avoid creating new N+1 deferred reads. Validate payload and query plans. |
| P28 | Connection reuse | Reuse bounded HTTP clients and database connections or appropriate pooling, sized to all processes/threads and DB limits. Match session/transaction semantics, health checks and idle timeouts; verify saturation/recovery and no leaked state. |
| P29 | Load balancing | Distribute traffic across healthy stateless replicas when load and resources justify it. Shared session/storage, compatible cache semantics, readiness, graceful shutdown, connection budgets and rollback must hold. Do not add replicas on a memory-constrained single host without evidence. |

## Measurement

| ID | Practice | Implementation and verification |
|---|---|---|
| P30 | Real-user monitoring | Collect privacy-safe Web Vitals and route timings from actual users with appropriate sampling, low overhead, route templates rather than PII-bearing URLs, and approved retention/collection. Separate lab and field data and use percentiles/sample sizes. |
| P31 | Real devices and slow networks | Test cold/warm navigation on representative low/mid-range Android, iOS/Safari and desktop where available; throttle network and CPU, test packet failure/offline/recovery, accessible loading, repeat interactions and representative load in isolated environments. Label real device vs emulation; do not stress production without permission. |

## Report

For each applicable ID report source/runtime evidence, status, specific gap, proposed or completed change, verification, and risk/priority. Include before/after measurements under identical scenarios, not aggregate percentages with incomparable workloads. If a practice is inapplicable (e.g. no AI output) document why without adding functionality. If a change requires additional infrastructure or approval, provide a concrete measured recommendation rather than claiming activation.

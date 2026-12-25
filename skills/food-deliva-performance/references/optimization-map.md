# DELIVA owner's performance requests — decision map

Evaluate each item against current source and a relevant trace. Record `already present`, `measured gap`, `implemented and verified`, `unverified`, or `not applicable` with evidence; do not treat this list as an instruction to install everything.

| Area | Requested behavior | Check / trigger | Acceptance evidence |
| --- | --- | --- | --- |
| Loading | Role-appropriate skeleton instead of empty page | Next route loading and Suspense boundaries | No blank navigations; correct RTL layout and reduced motion |
| Media | WebP/AVIF, responsive dimensions, below-fold lazy loading | Asset inventory; LCP trace | Bytes/LCP before and after, no late LCP image |
| Calls | Deduplicate shared reads; debounce auto-suggest after idle typing | Browser network requests | One latest request per settled query; no stale results |
| Calls | Server-side pagination, parallel independent calls | DRF pagination, Next fetch trees | Bounded items and waterfall reduction |
| Calls | External API timeouts, retries and circuit limits | Service adapter traces | Bounded worst-case latency; safe errors and no duplicate writes |
| Rendering | SSR or build-time rendering where data is safe to share | Page and data ownership | First HTML contains useful content without leaking roles |
| Rendering | Route-level JS splitting, deferred third-party scripts | Next build analyzer and waterfall | Smaller critical JS; no broken roles |
| Rendering | List virtualization, fewer React renders | Browser long tasks and list length | Lower INP/CPU without focus or screen-reader regressions |
| Rendering | Optimistic feedback where reversible | Action state machine | Immediate visual feedback, rollback, server reconciliation |
| AI | Stream model output token by token only if AI is a real feature | Provider supports streaming | Measured time to first output, cancellation and errors |
| Static delivery | CDN, long browser cache for content-hashed assets | Arvan/Nginx response headers | Correct cache HIT and immutable headers for versioned assets |
| Static delivery | Gzip or Brotli text compression | CDN/origin `content-encoding` | Reduced transfer bytes; no duplicate compression |
| Static delivery | Self-host variable fonts and limit weights | CSS and network waterfall | Correct `font-display`, no font layout shift |
| Data | Query N+1, minimum columns, targeted indexes | Django query counts and PostgreSQL EXPLAIN ANALYZE | Measured query reduction and appropriate plan |
| Data | Reuse DB connections / bounded pooling | Settings, worker concurrency, DB max connections | Fewer handshakes within connection budget |
| Data | Redis for safe high-read data | Profile repeated read pressure and memory | Lower p95, correctness on writes and invalidation |
| Jobs | Background queues for slow work | Worker runtime, outbox semantics | UI request returns promptly with durable job status |
| Observability | OpenTelemetry backend traces and real-user metrics | Privacy-safe sampled spans and web-vitals | p75 LCP/INP/CLS and p95 endpoint breakdown by release |
| Infrastructure | Place servers near DB; scale across replicas | RTT, CPU/RAM capacity, load tests | Improved p95 and controlled DB connections |
| Cleanup | Remove unused dependencies | Bundle/package usage and lockfile | Reduced install/bundle; unit and build pass |
| Final | Mobile and throttled-network acceptance | Low-end Android, 3G/4G simulation | Comparable before/after numbers and no critical user-journey failure |

Never globally cache sensitive data, make unsynchronized financial state optimistic, or turn on extra containers on a constrained production host merely to tick a row.

---
name: food-deliva-performance
description: "Diagnose and optimize DELIVA's Next.js/Django application performance, including slow loading, user-search request storms, images, caching, database queries, and production latency. Use for requests to make DELIVA faster or implement an owner performance checklist."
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

# DELIVA performance

Make the student, courier, staff, and supervisor journeys responsive on ordinary phones and slow networks without changing their business semantics. Read `AGENTS.md`, `AI_SHARED/README.md`, `AI_SHARED/CURRENT_STATE.md`, and the current authorization record before edits. Check existing source and active agent claims; preserve other agents' changes and the release boundary. Treat this skill as guidance, not permission to deploy or mutate production.

## Diagnose and prioritize

1. Pick a real journey (e.g. first dashboard load, supervisor user search, catalog view, courier map). Capture the actual build, device/viewport, network, cache state, request count, transferred bytes, and server timings. Compare production and local runs only when conditions are comparable. Use field Core Web Vitals p75 and a browser trace when available; label static-only findings as hypotheses.
2. Follow the request from browser to Next BFF to Django/DRF to PostgreSQL/worker. Separate DNS/TLS/TTFB, response size, JS/hydration, media/LCP, excessive API calls, slow SQL, and external providers. Trace one representative slow action before changing it.
3. Check what already exists. In the 2026-12-03 source snapshot: Next 16 uses `next/image` with WebP and a local variable Vazirmatn font; `/dashboard/loading.tsx` has a skeleton; DRF uses bounded pagination; some UI fetches use AbortController and parallel calls. Reconfirm in the current revision rather than duplicating them.
4. Choose the smallest high-impact change. For searches, debounce *network requests* and cancel/ignore superseded responses, keeping Enter and manual refresh usable. For loading screens, use role-appropriate lightweight skeletons that preserve layout and announce progress. For API lists, keep bounded pages and separate their authorization scope.
5. Verify behavior and before/after request counts, latency distributions, transfer size, Core Web Vitals and error rate using identical conditions. Test empty, slow, offline, error, rapid typing and role changes as relevant. Run focused TypeScript/unit/Django tests and browser checks. Report exact commands, exit codes, measured or unmeasured outcomes, and remaining work through the project's shared logs.

## Technical guardrails

- Never cache user-specific, role-specific, payment, identity, OTP, admin, dispatch, or location responses in a shared CDN/Redis cache without correct authorization-aware keys, expiry and invalidation. Do not optimistically confirm monetary, delivery, university or provider actions before authoritative success.
- Gzip/Brotli, CDN and immutable caching belong at the actual serving edge; validate response headers instead of adding duplicate compression. Hashed assets may be cached long-term; HTML, sensitive API and unhashed CMS assets need separate rules.
- Add Redis, indexes, persistence, background workers, OpenTelemetry, load balancing, or new packages only when evidence and capacity justify them. Redis on a low-memory host may make latency worse; a new index adds write cost; connection persistence must respect PostgreSQL's max_connections and app worker count.
- Lazy-load below-fold media and heavy components but prioritize the actual LCP resource; do not lazy-load it. Use AVIF/WebP, responsive sizes, bounded image quality and self-hosted fonts where appropriate.
- Do not add a streaming AI UI if DELIVA does not expose a compatible streaming provider; do not invent streamed content. Only use optimistic updates for reversible, conflict-safe changes with rollback.
- Observe immutable invoices, audit, RBAC, CSRF, version/idempotency and offline collection rules. Do not edit frozen marketing pages or live server configuration casually. Never claim an improvement from a static code change without measuring it.

Use [the owner's optimization map](references/optimization-map.md) to cover the full request, and the existing `AI_SHARED/skills/performance` and `core-web-vitals` references when tracing browser performance.

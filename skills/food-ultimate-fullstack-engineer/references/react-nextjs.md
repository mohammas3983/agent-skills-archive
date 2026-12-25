# React / Next.js / TypeScript

Inspect `package.json`, installed Next documentation at `node_modules/next/dist/docs`, TypeScript strict settings and actual route structure. Do not assume React/Next features from a version label alone.

Use Server Components for safe server data where appropriate, Client Components for interactions, route handlers for server-only secrets and explicit cache/no-store policy for user-specific state. Verify request identity, same-origin cookies, CSRF and `Set-Cookie` forwarding when proxying Django. Prevent stale responses after role/account switch; clear or namespace browser caches and persistent storage by the authenticated account and role. RSC, React actions, route handlers and redirects do not replace server authorization.

Avoid unbounded effects, hidden hydration discrepancies, request waterfalls, unnecessary global state and client-shipped secrets. Type request/response boundaries, validate untrusted input on both sides, handle pending/empty/error states and include a fallback for disrupted networks. Run typecheck, lint and targeted browser regressions for changes to navigation, cache, role gating or persistence.

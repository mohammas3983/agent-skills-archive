# API Contract and Integration Matrix

For every frontend operation record **consumer file + line, exact method/path, request/query/headers, auth/cookies, CSRF/CORS, response/error shape/status, Django view/serializer/permission, environment and evidence**. Statuses must distinguish REAL VERIFIED, REAL UNTESTED, PREVIEW/MOCK, MISSING, BLOCKED. Do not infer integration from a button or generated type alone.

When OpenAPI is authoritative, verify it against running code and generate typed consumers from the verified source. Compare actual payload/status, not just an endpoint name. Include error validation (401/403/404/409/429/5xx), duplicate submission, stale user session, account isolation and negative RBAC. Contract tests should prove roundtrips, not only schema generation. The local helper checks declared method/path membership only; it cannot certify runtime compatibility.

Use [assets/api-contract-matrix.md](../assets/api-contract-matrix.md) to record evidence and unresolved ownership. Split migrations by domain with rollback strategy; never silently fall back to Preview after a real request fails.

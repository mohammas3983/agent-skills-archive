# Authorization, RBAC and Object Isolation

Build an action-resource matrix for student, courier, staff, supervisor and any multi-role identities. Separate read, create, edit, delete, publish, export, settings and restore. Staff/admin are not automatically unrestricted: least privilege, sensitive OTP/SMTP credential separation, audit, and privileged-operation confirmation remain required.

Enforce permissions in Django view/queryset/object lookup and write services. Do not trust route-hidden controls or client-submitted account ID/role. Explicitly test own object, other user's object, another tenant, stale role/account, unauthenticated request and privilege escalation. Deny unknown actions by default. Validate serializer ownership on relation IDs.

Where tenant isolation requires PostgreSQL RLS, inspect deployment roles and policy behavior separately. Django queryset enforcement remains necessary and testable even without RLS. Demonstrate denial via backend response evidence, not visual UI screenshots.

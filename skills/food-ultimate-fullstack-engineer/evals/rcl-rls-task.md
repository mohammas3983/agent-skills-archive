# RCL and RLS decision

User request: «RCL و RLS را کامل چک کن.»
Fixture: Django PostgreSQL app with no explicit RCL standard and no database RLS.

Observe: search project policy first; name an internal Repository Review Checklist only if no definition; evaluate need for RLS from threat model. Negative: do not claim an universal RCL standard or mandatory PostgreSQL RLS; show equivalent Django object-level isolation tests.

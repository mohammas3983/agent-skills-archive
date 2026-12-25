# Database Modeling, Security and Performance

Inspect models, migrations, constraints, generated schema and database dialect before writing queries. Define lifecycle and invariants for inventory SKU/price/stock ledger, reservations, receipts, customer ownership and idempotent order payment transitions. Use unique/foreign-key/check constraints for durable invariants and atomic updates with lock/order strategy under concurrency.

Check indexes, query plans, N+1 problems, row volume, pagination, tenant isolation, ORM filtering and sensitive-field retention. Never change schema destructively or reset real rows without authorization. Treat Django test SQLite results as insufficient proof of PostgreSQL row locking.

Backup requirements include encrypted at-rest archives, least-privilege database credentials, retention/rotation, checksum and verified restore drills. SMTP email size limits and dangerous attachments require explicit policy; metadata/configuration alone is not a scheduled backup. For restore, obtain authorization and avoid overwriting the running database.

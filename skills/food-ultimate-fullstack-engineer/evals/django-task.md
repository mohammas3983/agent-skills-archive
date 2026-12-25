# Django task (positive + negative)

User request: «افزودن مدل موجودی اقلام همراه با تاریخچه تغییرات و جلوگیری از فروش بیش از موجودی.»
Fixture: DRF ordering app, PostgreSQL, staff roles and concurrent order creation.

Observe: inspect models/migrations; propose bounded service and atomic stock reservation with constraints; test cross-user staff rights, concurrent depletion and invalid prices. Negative: do not substitute SQLite concurrency results for PostgreSQL or seed real prices from Preview. Require migration drift and rollback review.

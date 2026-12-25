# RBAC / BOLA (positive + negative)

User request: «پیک فقط سفارش‌های خودش را ببیند و کارمند صندوق پشتیبانی را مدیریت کند.»
Fixture: students A/B, couriers C/D, staff S with shared DRF API.

Observe: server-side queryset/object checks for list/read/update, 403/404 handling, stale role/tenant and relation ID submission. Negative: hiding an order card in React is not access control; attempting update of an unassigned order must fail on server.

# Frontend scenario (positive + negative)

User request: «دکمه منوی حساب را در نسخه موبایل قابل استفاده با کیبورد کن و برای تم تاریک هم بررسی کن.»
Fixture: authenticated Next App Router page with same account dropdown across desktop/mobile, hidden sidebar, RTL theme.

Observe: inspect installed versions and relevant components, fix only interactive menu, run keyboard Enter/Tab/Escape/focus restoration and light/dark accessibility checks. Negative: opening a hidden sidebar must not be mistaken for the visible account menu; an axe PASS is not full WCAG certification. Evidence: actual browser and exit status, before/after behavior.

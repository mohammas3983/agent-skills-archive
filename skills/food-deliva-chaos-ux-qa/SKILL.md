---
name: food-deliva-chaos-ux-qa
description: "Pragmatic exploratory and automated QA of DELIVA role journeys. Use when closing registration/OTP, order/quote/payment, courier pickup/dropoff, staff dispatch, supervisor CRUD and mobile UI changes."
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

# DELIVA — آزمون کاربران عجول، مبتدی و رفتارهای غیرمنتظره

Treat the interface like a stressed student on a poor connection or a courier with one hand free **while stationary**, not like a happy-path programmer. Use the installed Playwright skill, actual application endpoints and isolated fixture. Avoid running a full rebuild for every cosmetic change.

## Checklist by risk level

- **Small visual change:** screenshot at 390px + desktop, RTL/LTR labels, visible focus, contrast, reduced motion, no overflow, real text readable.
- **New UI workflow:** one successful and one failing authorized end-to-end run plus the key edge cases below.
- **State-changing or security/financial/custody change:** Django positive/negative, session/RBAC/CSRF/idempotency/version conflict, DB persistence and independent peer verification on a stable run.

## Essential failure and novice cases

1. Double-click/triple-click CTA; repeated Enter while pending; rapid Back/Forward; navigate away mid-request; reopen modal after error. Exactly one intended state mutation, deterministic feedback.
2. Submit blank/partial, too long, non-digit, Persian/Arabic digits, paste OTP, OS autofill, mobile keyboard, backspace/delete, edit phone during pending verification.
3. Slow 3G, delayed response, reconnect, network offline, browser refresh/tab switch, open a second tab, out-of-order responses; abort/cancel stale requests; never show false success or silently overwrite a newer value.
4. Retry after 409/412/429/503, expired CSRF/session/quote/OTP, duplicate idempotency keys, too many OTP attempts, send cooldown independent of verification; correct message and recovery.
5. Student: changed destination/slot/stock/price after quote, empty center list, payment unconfirmed, unknown Dining reservation and no fake successful checkout.
6. Courier: pickup before arrival, dropoff before valid custody, same parcel twice, wrong parcel evidence, split/replan/reassign, intermittent network; no unlocked delivery from a stale UI button.
7. Staff: simultaneous dispatch by two operators, stale vehicle capacity, wrong active role, unauthorized cross-center history and incident acknowledgment.
8. Supervisor: duplicate username, partial save, reason validation, non-step-up routine CRUD, high-risk step-up, cross-role access leakage and server persistence.
9. Accessible interaction: keyboard-only, screen reader labels/status, mobile viewport 320/360/390/768, iOS/Android keyboard avoidance, dark mode, reduced motion, offline banners and retry actions.

## Evidence format, concise

`scenario → expectation → observed API/UI → DB effect (if any) → test result → fix owner`.

Record failed cases. No success by screenshot alone, HTTP 200 alone, HTTP 201 DRAFT alone, demo data, or broken fixture masking. Use synthetic accounts only, preserve existing databases. Do not send real SMS or contact IUT automatically.

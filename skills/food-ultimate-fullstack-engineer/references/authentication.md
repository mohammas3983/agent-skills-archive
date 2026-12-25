# Authentication, OTP and Sessions

Define what is proven: phone possession ≠ account ownership ≠ university identity ≠ role authorization. Determine whether a flow is preview, login, secondary factor, recovery or phone update before designing it. Require an explicit verified account binding to convert a phone code into a login; never grant roles based only on a correct OTP.

Use server-held provider credentials, bounded OTP lifetime, single-use challenge, session or subject binding, storage as digest, rate limits by phone/session and correctly trusted IP, resend cooldown, lockout, safe error envelopes, CSRF and secure cookie attributes. Handle provider failures without rolling back attempts/abuse counters. Distinguish requested, accepted upstream, delivered and verified — API success does not prove receipt.

Any live SMS/voice/email test needs specifically authorized recipient, sender/provider and permitted scope; never log key, OTP, phone or cookies in shared files. Where provider IP restrictions exist, report them rather than bypass. Retest cross-tab logout, role switch, replay, expiration, wrong code, duplicate request, cooldown and offline fallback. See [authorization](authorization.md) for server permission checks.

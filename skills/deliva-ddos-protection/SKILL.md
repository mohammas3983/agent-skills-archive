---
name: deliva-ddos-protection
description: Assess and improve DELIVA resilience to DDoS, application resource exhaustion, abusive automation and costly provider requests. Use for rate limits, CDN/WAF defenses, origin protection and incident readiness.
---

# deliva-ddos-protection

Start with actual deployment topology and authorized read-only evidence: CDN/proxy status, DNS, edge policy, trusted forwarding chain, origin exposure, capacity, current limits and error rates. Do not equate public HTTPS with active anti-DDoS protection. Volumetric attacks need upstream provider mitigation; application controls limit resource exhaustion, not upstream bandwidth saturation.
- Prefer Arvan edge protection for volumetric traffic and appropriate WAF/CDN rules; verify plan capabilities and evaluate origin protection without locking out SSH, ACME, mail or approved integrations. Do not expose private services or trust spoofable client IP headers. Review current firewall/allowlists and rollback first.
- Bound request body, header and upload sizes, concurrent expensive operations, pagination, query complexity, connection/read deadlines, worker queue depth and resource budgets. Rate-limit endpoint groups by appropriate IP/account/session/resource keys with fair treatment of university NAT/shared networks; use 429 and Retry-After where appropriate. Protect OTP, login, search, map polling, uploads, providers and expensive reports. Do not weaken existing protections.
- Keep public static assets cacheable; never share private or financial responses. Consider CrowdSec only if evidence and memory/CPU budget support it; use installed crowdsec skill for configuration review after authorization. Begin WAF policy in observation/test mode and check false positives, accessibility, mobile and legitimate traffic.
- Define incident alerts, escalation, mitigation and rollback; retain privacy-safe counters. Use deliva-load-testing for bounded synthetic tests on isolated environments; no live floods, third-party scans or stress testing of provider services. Record verified controls versus proposed controls and residual risk.

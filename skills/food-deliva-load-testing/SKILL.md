---
name: food-deliva-load-testing
description: "Plan and execute bounded capacity, latency, concurrency and recovery tests for DELIVA in an isolated production-like environment. Use for release capacity gates, slow-network and workload measurements."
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

# deliva-load-testing

Choose an explicitly authorized isolated environment, verify build identity and database identity, use synthetic accounts and fake providers, and define workload mix, expected user concurrency, ramp, duration, request ceilings and stop conditions before execution. Use k6 (https://github.com/grafana/k6) or existing local harness when available; do not install tools on live server or test live traffic without separate approval.
- Establish single-user baseline then incrementally increase bounded concurrency. Include representative public reads, login flow with fake OTP, student catalog/order, staff search/dispatch, courier map/mission, supervisor reporting and safe synthetic writes. Model realistic think times and request mix; keep payment/delivery invariant tests separate where appropriate.
- Measure p50/p95/p99, throughput, timeout/error rates, queue age, DB connections/locks, CPU, RSS, memory limit/OOM, disk and dependency latency. Track request counts and build/config under comparable cold/warm states. Stop on saturation, unexpected errors, resource limits or any external provider traffic; capture logs and recovery.
- Verify throttling, backpressure, retries, bounded queues, graceful degradation and post-test recovery; inspect false positives and legitimate user experience. Measure safe capacity with headroom, not theoretical maximum.
- Never send high-volume traffic to the public domain, CDN, production DB, real SMS, mail, payment or university providers. Record actual measured limits and unknowns, no invented concurrent-user capacity.

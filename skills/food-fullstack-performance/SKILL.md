---
name: food-fullstack-performance
description: "Measure, audit and improve web application loading, responsiveness, API latency, database efficiency and production resource usage. Use for slow pages, performance regressions, performance-conscious feature work, mobile/slow-network tests, and explicit full-stack speed audits."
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

# Full-stack performance

Make real user journeys fast, responsive and reliable under realistic devices, networks and load. Prefer the smallest measured improvement that preserves business behavior. Treat the practices in [references/performance-checklist.md](references/performance-checklist.md) as a coverage checklist for broad audits, not a requirement to install every technology.

## Workflow

1. Inspect the active architecture, repository rules, current deployment, existing mechanisms and owners. Identify the slow journey and its critical path. For DELIVA read [references/deliva.md](references/deliva.md) before proposing changes.
2. Establish a baseline on a production build, with repeatable scenarios, cold/warm caches, representative data, and mobile/slow network. Use a waterfall, browser CPU/heap profiles, server timings, query counts/plans and resource saturation as appropriate. Separate network, rendering, application, database, queue and provider latency. A development server, a single synthetic score or a successful build is not sufficient evidence.
3. For a broad audit, inspect every applicable checklist ID. Classify as VERIFIED, IMPLEMENTED BUT UNVERIFIED, GAP, NOT APPLICABLE (with reason), or BLOCKED. Identify the actual source and runtime evidence; do not infer absence from a missing dependency or config file alone.
4. Prioritize bottlenecks by user impact, measured improvement, cost and correctness risk. Reuse existing frameworks and infrastructure. Apply changes in small reversible batches; avoid indiscriminate caching, memoization, parallelism and new services. A request to optimize a specific journey does not require a full infrastructure redesign.
5. Verify the same journey before/after with comparable conditions. Run relevant functional and negative tests; check failure, retry, cancellation, stale data, authorization, accessibility, and resource usage. Validate production configuration in an isolated environment before any authorized deployment.
6. Deliver baseline/results, exact reproduction instructions, changed files, checklist coverage, tradeoffs, and remaining gaps. Never label an unmeasured improvement a verified speedup. Preserve durable project logs and permissions; do not deploy, alter live infrastructure or activate external services merely because this skill applies.

## Acceptance

- Track p75 LCP, INP and CLS with goals of <=2.5 s, <=200 ms and <=0.1 respectively where applicable. These are targets, not claims about the application. Distinguish field metrics from lab proxies (e.g. TBT is not INP).
- Record route-level TTFB, transfer bytes, initial JS, critical requests, duplicate calls, API p50/p95/p99, query count and time, memory/CPU, error rate and queue delay as relevant. Report sample counts, build identity, test conditions and cold/warm state.
- Exercise narrow mobile and desktop, throttled network and CPU, cache miss/hit and representative concurrency. Use actual devices and real-user metrics when available; label emulated and unrun tests.
- A skeleton or optimistic state improves perceived speed only; it does not prove reduced latency. No artificial waiting or mandatory splash duration.
- Never sacrifice correctness, isolation, accessibility, security, payment or delivery guarantees to satisfy a performance metric.

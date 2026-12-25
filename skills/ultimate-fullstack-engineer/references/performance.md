# Measurement-Led Performance

Collect representative measurements before optimizing. Browser: LCP, INP, CLS, JS bundle size, image load, font behavior, network waterfalls, server/client rendering and caching boundaries. Backend: route latency, query count, N+1, transaction lock waits, index use, cache hit/miss, queue lag and serialization cost.

Specify workload, device/browser/network, test dataset and sample size, then compare before/after with caveats. Do not optimize at the expense of correctness, auth scoping or accessibility. Prevent caching of user-private responses in shared caches and unnecessary rerenders or giant table payloads.

Use performance/load tools only on authorized targets; don't run uncontrolled load against production or providers.

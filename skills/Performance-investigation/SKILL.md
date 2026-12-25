---
name: "Performance investigation"
description: "Find out why something is slow by measuring first, fix the real bottleneck, and prove the improvement with numbers."
---

# Performance investigation

1. **Define slow**: which action, how slow now, how fast it needs to be.
2. **Measure before changing anything**: timings, a profiler, query plans, network traces. Reproduce with realistic data.
3. **Find the bottleneck** in the measurement: the part that dominates the time. Ignore everything else for now.
4. **Fix that part**, typically less work (fewer calls, queries or re-renders), caching, better algorithms or indexes, or doing it later.
5. **Measure again** under the same conditions and report before and after numbers.
6. Keep correctness: run the tests, and watch memory and error rates as well as speed.

---
name: "Debug systematically"
description: "Find the root cause of a bug with evidence before changing code, then fix it with a test that proves it."
---

# Debug systematically

Use this for any bug, failing test or unexpected behaviour.

## Rules

- **No fix before a root cause.** A change that makes the symptom disappear without an explanation usually moves the bug.
- Change **one thing at a time.**

## Steps

1. **Reproduce.** Write down the exact steps, input and actual vs expected output. If it does not reproduce reliably, collect more evidence (logs, timing, environment) instead of guessing.
2. **Read the error completely**: message, stack trace, line numbers.
3. **Look at what changed recently**: commits, dependencies, configuration.
4. **Trace the data backwards** from where it goes wrong to where the bad value first appears. Add temporary logging at component boundaries if needed.
5. **State one hypothesis**: "X happens because Y." Test it with the smallest possible experiment.
6. **Fix at the source**, not where the symptom shows. Add a test that fails before the fix and passes after.
7. **Verify**: run the test suite, remove temporary logging, and re-check the original reproduction.

If three fixes in a row fail, stop and question the design instead of trying a fourth.

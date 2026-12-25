---
name: "Test-first bug fix"
description: "Fix a bug by first writing a test that reproduces it, then making the smallest change that turns it green."
---

# Test-first bug fix

1. Find the project's test framework and how to run a single test.
2. **Write a failing test** that reproduces the bug through the public interface. Run it and confirm it fails *for the right reason* (the bug, not a typo).
3. Make the **smallest code change** that makes the test pass. No unrelated refactoring.
4. Run the whole test suite. Fix anything you broke.
5. Look for **siblings of the bug**: the same mistake elsewhere, or neighbouring edge cases (empty, one, many, very large, unicode, concurrent). Add tests for the ones that apply.
6. Report the root cause in one or two sentences, the test you added, and the suite result.

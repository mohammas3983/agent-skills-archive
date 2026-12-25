---
name: "Refactor safely"
description: "Improve the structure of existing code without changing what it does, in small verified steps."
---

# Refactor safely

1. **Make sure tests cover the behaviour** you are about to touch. If they don't, add characterisation tests first.
2. **One kind of change at a time**: rename, extract, move or simplify, never all at once, and never mixed with new features or bug fixes.
3. **Small steps**, running the tests after each one.
4. **Keep the public interface stable** unless changing it is the goal; update every caller if it changes.
5. Follow the surrounding code's style and patterns.
6. Summarise what moved and why, and confirm that behaviour is unchanged (tests, types, a quick manual check).

---
name: "Security review"
description: "Check code or a change for common security problems such as injection, secrets, unsafe file access and weak permissions."
---

# Security review

Use this on a change, a module or a small app before it ships.

## Look for

- **Injection**: user input reaching a shell command, SQL, file path, URL, HTML or template without escaping or parameterisation.
- **Secrets**: keys, tokens or passwords in code, logs, error messages, URLs or client-side bundles.
- **File and path access**: path traversal (`../`), following symlinks, writing outside an intended folder.
- **Authentication and authorisation**: missing checks, checks only in the UI, IDs that let one user reach another's data.
- **Unsafe defaults**: debug modes, permissive CORS, disabled TLS verification, world-writable files.
- **Dependencies**: known-vulnerable or abandoned packages, unpinned versions.

## Report

For each finding: where, how it could be exploited in one sentence, how bad it is (high, medium, low), and the fix. Do not print working exploit code. If nothing serious is found, say what was checked.

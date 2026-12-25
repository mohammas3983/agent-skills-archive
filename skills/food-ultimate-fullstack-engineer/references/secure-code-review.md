# Security Code Review

Review the actual changed diff and enough callers to prove impact. Check secret handling, authentication, authorization, session invalidation, user-controlled URLs, parser/serializer validation, SQL/query building, file uploads, command execution, missing transaction isolation, error reporting and dependency changes.

Require actionable introduced regressions; cite smallest path/line range and demonstrate source-backed triggering scenario. Rate CRITICAL/HIGH/MEDIUM/LOW/INFO with confidence and status verified/suspected, never manufacture CVSS without defensible inputs. For independent review do not alter files or post comments unless explicitly asked.

Keep a regression-test recommendation for each finding. Report positive results and test gaps separately, and preserve earlier failed runs. A reviewer should not conflate a Preview-only vulnerability model with a confirmed production flaw unless the same path is actually used.

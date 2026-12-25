# Testing and Evidence

Select the narrowest meaningful test stack: unit tests for pure transformations, Django pytest/APIClient for permissions and transactions, OpenAPI contract tests for provider/consumer alignment, Playwright for real route/UI flows, axe checks for automated accessibility and manual keyboard checks for focus. Security regressions require negative cases: other account, expired OTP, revoked session, duplicate requests, disallowed roles, stale browser tabs and provider outages.

Run on an isolated test server/environment where possible. Record command, source revision/worktree, target URL/DB, date, exit code, actual counts and artifacts (including failures) without credentials. Distinguish tests merely listed/compiled from executed. Playwright headless browser is real execution but not a physical device or full screen-reader audit.

Status vocabulary: PASS (observed), FAIL (observed), BLOCKED (external dependency/permission), NOT RUN (not executed), NOT APPLICABLE. Do not change selectors/tests merely to mask an actual regression; if the test assumption is wrong, state why and prove the visible UI state.

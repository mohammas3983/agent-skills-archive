# Coverage, evidence, and report contract

Use this reference when planning an audit, recording observations, or reconciling the final result. Formats may be Markdown, CSV, or JSON; retain the fields and distinctions below. Choose one canonical ledger rather than duplicating inconsistent tables.

## Define the denominator

Discover pages from source routes, navigation, direct/deep links, redirects, nested tabs, feature flags, and role menus. Compare with the supplied brief and runtime behavior. A reachable route count does not include all dialogs, steps, or control states.

For dynamic routes, inventory the route pattern and meaningful record classes: owned/other-account, empty/populated, editable/read-only, active/expired, and supported status transitions. Do not enumerate every possible ID or claim every record was exercised. Report the class boundary.

Record:

| Inventory | Required information |
|---|---|
| Page | Stable ID; route/pattern; title; source of discovery; entry points; redirects; roles; relevant feature flags |
| Variant | Exact viewport size; emulated/physical device; theme; locale/direction; zoom; relevant input method and motion preference |
| Control/content | Stable ID; visible label or accessible name; page/region; control type; intended task; displayed data/media group; applicable states |
| Scenario | Role and fixture alias; preconditions; numbered steps; expected result; data class; permission boundaries; recovery path |
| Connection | Control/content ID; provenance; frontend/request/backend/storage links; evidence and unresolved links |

Plan the page × role × viewport × theme cells first; expand other dimensions according to requirements and the actual product. For a requested full-site review, every known page needs mobile/desktop and light/dark observations where supported. If a required mode is missing, report that requirement gap. Explain unsupported modes instead of simulating them with arbitrary CSS and claiming product support.

List controls revealed only by hover, selection, scrolling, tabs, dialogs, or a later workflow step. Include disabled controls and their explanation. Shared components may reuse a common behavioral test when their implementation and preconditions match; link that evidence explicitly and still inspect each page's placement, content, responsive behavior, and permission context. Sampling is a declared limitation, not exhaustive coverage.

## Keep capture, execution, and success separate

Each check record has:

`check_id`, `page_id`, `control_or_content_id`, `role`, `fixture_alias`, `variant`, `scenario`, `check_type`, `expected`, `expected_contract_source`, `observed`, `status`, `evidence_ids`, `reason_or_next_check`, and `checked_at`. Mark an unknown contract/source explicitly.

Use distinct check types for visual inspection, interaction, data mapping, persistence, account/role isolation, media, help/manuals, and accessibility behavior. A page screenshot cannot set all check types to PASS.

| Status | Meaning |
|---|---|
| PASS | The stated expectation was exercised and supported by accepted evidence. Scope the claim to that check. |
| FAIL | The check was exercised and the observed behavior violated the stated expectation. |
| OBSERVED | The action/sequence was exercised, but its intended contract is unresolved, so no PASS/FAIL verdict is justified. Retain the actual evidence and identify the contract to establish next. |
| BLOCKED | A specific prerequisite prevented execution, such as role access, unavailable capture, or provider authorization. Record the prerequisite and next step. |
| NOT_TESTED | Known applicable work has not been executed. Record what remains. |
| NOT_APPLICABLE | The check logically does not apply, with a concrete reason. Time pressure, missing credentials, and missing required features are not this status. |

Keep screenshot capture status separately: accepted, rejected, missing, or blocked. A screenshot of a login wall is accepted blocker evidence, while capture of the protected target page remains blocked.

For each check type, report planned, not applicable, eligible, passed, failed, observed, blocked, and not tested counts. `Eligible = planned - not applicable`; `executed = passed + failed + observed`; `assessed = passed + failed`. Report assessed coverage as `assessed / eligible`; label execution coverage separately as `executed / eligible`. OBSERVED checks have execution evidence but remain unresolved in assessed coverage. Blocked and not tested remain in both denominators. Report acceptance rate separately if useful. A zero or unknown denominator has no meaningful percentage.

For example, a Save action writes localStorage and loses the value in a fresh session, but the required persistence scope is unknown. Record the action as OBSERVED with its actual sequence and unknown contract; do not call it PASS, FAIL, or an unexecuted action. Its backend-persistence check may separately remain NOT_TESTED. Resolve the intended contract, then assess the recorded behavior or rerun when the new criterion requires more evidence.

Example: eight accepted page cells out of twelve required cells is **8/12 captured (66.7%)**, with four blocked. It says nothing about the proportion of controls, scenarios, or backend connections verified. Even twelve screenshots do not establish twelve fully audited workflows.

“Complete within the inventoried scope” requires every eligible check to have an evidenced PASS or FAIL, with no observed/unresolved, blocked, or untested checks, and a reconciled inventory. State discovery limits and failed requirements. Broader claims such as “all backend data is real” need proof for every in-scope data group, not a few successful requests.

## Evidence manifest

Give each artifact a stable evidence ID. Record run/date, source build or revision when known, environment, sanitized URL, page/state, role/fixture aliases, exact viewport, theme/locale, evidence origin, and its real location or supplied identifier.

Evidence origin is explicit: current capture/execution, user-supplied, historical, source inspection, or synthetic. Do not convert old logs or supplied notes into fresh execution. If dates, build, file paths, or identifiers are missing, mark them unknown; never invent them.

For screenshots:

- Observe the target state, capture it, save the exact image, and inspect the saved artifact before accepting it.
- Confirm correct page, role, state, viewport, theme, and legible content. Check below the fold, sticky elements, and overlays.
- Reject wrong-window, blank, accidental crop, or incomplete loading captures for their intended check. An intentional detail crop can support a local finding when paired with context; it cannot establish whole-page coverage.
- An error/loading/blocked state can be intentional evidence when that is the scenario under test. Label it; do not use it as a successful target-state capture.
- Retain source screenshots; annotate a copy. For motion or transient feedback, record a short sequence or video with timing when available.

For behavior and connections, retain safe request method/path/status, redacted schema/value comparisons, source file/line references, and captured command exit codes. Avoid raw cookies, tokens, auth bodies, personal addresses, signed media credentials, or unrelated account data. Use synthetic/approved fixture labels. A started test or output log without completion is not a pass.

## Finding record

Each finding includes:

- ID; priority; category; classification (`confirmed defect`, `heuristic risk`, or `improvement opportunity`); confidence.
- Affected page, role, variant, control, scenario, and numbered reproduction steps.
- The expected result and its requirement/convention, actual result, precise location, and user impact.
- Evidence IDs/links; observed facts; separately stated inference; untested boundaries.
- A concrete recommendation and acceptance check; related findings for shared causes.

Describe the exact defect: which button is faint, what overlaps, which label misleads, what state loses data. “Looks bad,” “needs modern design,” or an unexplained score is not actionable.

| Priority | Use when supported by the impact |
|---|---|
| P0 | Immediate critical harm or widespread irreversible failure requires stopping the affected operation. |
| P1 | A core journey fails, important data is exposed/lost, or a major accessibility barrier blocks the task. |
| P2 | Significant usability, accuracy, recovery, or accessibility problems affect normal use. |
| P3 | Localized consistency, clarity, or polish improvements with limited task impact. |

Severity is independent of confidence. A visually suspected contrast problem remains a heuristic risk until measured or behaviorally established. Do not create defects to meet a quota. Preserve useful strengths and distinguish optional aesthetics from broken requirements.

## One worked record

This is **synthetic**, not a product finding. Evidence aliases are placeholders for supplied facts, not fabricated file paths.

| Field | Example |
|---|---|
| Check | `orders.save.account-persistence`; member; desktop light; fixture A; date/build unknown |
| Contract | Supplied requirement R2 promises account-level saving across sessions. |
| Action/actual | Change a preference and press Save; toast appears; value is lost in a fresh authenticated context. |
| Provenance | Browser storage observed. UI handler writes localStorage; backend/request/storage links not established. |
| Status | FAIL for account persistence. Database implementation and exact root cause remain unknown. |
| Evidence | Supplied aliases `S-save-toast`, `N-no-save-request`, `B-fresh-session-reset`; no new run claimed. |
| Impact/next | User believes a preference was saved. Trace its handler and persistence contract, then verify approved write and fresh-session reread. |

Without R2 or another established persistence promise, use OBSERVED for the browser-only action, mark `expected_contract_source` unknown, and report the ambiguous saving scope; do not invent a server requirement for every local preference.

## Final report order

1. **Verdict and scope:** product/build/environment/date, user goals, authorization boundaries, overall health, and the material limits.
2. **Coverage:** denominators and status counts by page/role/viewport/theme and check type; separate execution, assessed results, and accepted captures; all observed/unresolved, blocked, or not tested items with concrete next checks.
3. **Ordered page/flow record:** each page/step, general health, accepted captures, controls exercised, strengths, findings, and gaps. Large audits may keep the full ordered gallery in a linked artifact while showing key screenshots inline.
4. **Prioritized findings:** actionable evidence-backed records; shared issues cross-reference all affected pages without erasing their coverage.
5. **Connection ledger:** controls/data/media, actual provenance, confirmed layers, unresolved links, and API-only or unmapped endpoints.
6. **Next checks and retest:** exact remaining scenarios, blocked prerequisites, and evidence needed to close them. Preserve failures and distinguish current results from historical ones.

Audit recommendations are reviewable proposals. If fixes are separately authorized, retain this baseline and verify affected behavior after the change.

---
name: codex-fullsite-design-api-audit
description: "Use when a user requests a comprehensive page-by-page website or web-app audit covering responsive UI/UX, role flows, and frontend/API/backend/data or media connections, or asks whether visible controls and content work beyond demo or browser-only state. For a single visual screen critique, prefer the installed Product Design audit skill."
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

# Fullsite Design & API Audit

Make “every page and control” measurable. Reconcile the known in-scope inventory with inspected evidence, verified behavior, failures, and explicit gaps. A completed audit can contain defects; it does not certify a production release.

## Workflow

1. **Ground the scope.** Read project instructions and current authorization. Identify the target build/environment, roles, approved test accounts, journeys, locales, viewports, themes, and mutation boundaries. Use known context; state remaining assumptions. Preserve existing work and the project's logging/handoff conventions.
2. **Build the inventory.** Read [coverage-and-report.md](references/coverage-and-report.md). Reconcile routes, navigation, nested tabs/dialogs, dynamic detail pages, feature flags, frontend handlers, and backend routes/schema. Record every visible control, displayed data group, media element, and role-specific scenario. Keep inaccessible and undiscovered areas explicit.
3. **Inspect page by page.** Capture mobile and desktop, light and dark, and other requested/supported variants. Save and inspect the actual screenshots before accepting them. Inspect the entire page and meaningful interaction states. A login wall can evidence a blocker, not the target page. Test every inventoried control; expand navigation, forms, menus, dialogs, errors, empty states, loading, and recovery. Apply [visual-and-journeys.md](references/visual-and-journeys.md) for strict visual, accessibility, help/manual, graphics, and motion judgment.
4. **Trace the connections.** Apply [connection-tracing.md](references/connection-tracing.md). For each control/value/media group, record its intended effect, actual source, frontend handler, request or server render, backend behavior, durable data/media evidence, and missing links. Local interaction can be correct without an API. HTTP success, a schema entry, a remote-looking image URL, and a success toast each prove only their observed layer.
5. **Exercise scenarios.** Cover each role's successful, invalid, empty, denied, expired-session, failure, and recovery paths where applicable. Verify authorized persistence across fresh sessions and two-account isolation. Use approved fixtures for mutations. Keep real provider delivery separate from local/sandbox proof; continue independent checks when an external step is blocked.
6. **Reconcile and report.** Follow the report contract in the coverage reference. Give an evidence-backed verdict, separate coverage counts, ordered page/flow records, prioritized findings, connection ledger, and exact remaining checks. Preserve failed attempts. After authorized fixes, rerun affected cases and attach new evidence without relabeling old runs.

## Tools and scope

Use relevant installed capabilities: Product Design audit for screenshot-led critique; the available Browser, Playwright, or computer-use skill for interaction capture. Read their current instructions before using their tools. Choose by actual access and capability, respecting the user's browser choice. If capture is unavailable, report the visual blocker and continue permissible source/contract work.

Use security, analytics, image generation, document creation, or Figma capabilities only when the requested work needs them. Audit scope alone does not authorize installation, redesign, external writes, live billing/SMS/provider operations, or unrelated scans. Existing authorization remains valid.

Keep facts, inference, and improvement opportunities distinct. Missing decorative animation alone is not a defect. Screenshots alone cannot prove accessibility, persistence, authorization, or complete workflow behavior. Report in the user's requested language; preserve technical identifiers and usable evidence links.

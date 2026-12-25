# Visual, usability, accessibility, help, and motion review

Use while inspecting each page/flow. Start with screenshots of the actual experience, then use interaction and implementation evidence for claims a static image cannot support. Apply the installed Product Design audit guidance when available; keep the full-site coverage ledger as the scope boundary.

## Work through the whole experience

For each role, identify its main goal, first entry, normal task, confirmation, history/detail view, recovery, and exit. Walk through it as a first-time user using the actual labels and help. Record unnecessary steps, ambiguous choices, lost context, inaccessible information, misleading completion, and unavailable recovery.

Inspect top, middle, bottom, sticky navigation, mobile menus, tabs, drawers, dialogs, notifications, tooltips, expandable regions, and pagination. Capture the page before judging it. For interactions, observe the starting state, target the real control using current UI evidence, then inspect the resulting state. A stale selector or accidental click does not establish behavior.

Use the requested device sizes. If unspecified, declare practical mobile and desktop defaults, such as 390×844 and 1440×900 CSS pixels, and add a narrow/breakpoint check where content changes layout. Emulation is not physical-device testing. Include landscape, touch keyboard, or device safe areas when they affect the task and available tools can exercise them.

Inspect supported light/dark modes explicitly: backgrounds, text, borders, overlays, form controls, selected/disabled/hover/focus/error states, charts, logos, and images. A theme toggle changing its icon does not prove the page theme works. Record missing requested support as a scope/requirement gap.

## Judge visible quality precisely

| Lens | Inspect and describe |
|---|---|
| Hierarchy | Obvious page purpose and next action; meaningful headings; readable grouping; competing primary buttons; density and information overload. |
| Buttons/controls | Faint or invisible boundaries, ambiguous labels/icons, discoverable disabled reasons, meaningful selected states, destructive-action clarity, adequate targets. |
| Layout | Alignment, spacing rhythm, wrapping, clipping, overflow, header/avatar bounds, sticky content occlusion, mobile reach, consistent component placement. |
| Content | Useful empty states; comprehensible status and validation; consistent units, money, dates/timezones, names, translations, and instructions. |
| Feedback | Loading/progress, completion, partial failure, retries, connection loss, prevention/recovery of accidental repeated actions. |
| Consistency | Same action uses consistent label/shape/placement; differences between roles or screens have a task reason. |

Use a screenshot location and observed consequence for each criticism. Strict review means precise evidence and user impact. Different aesthetic taste alone is an opportunity, not a failing requirement. State useful strengths so remediation preserves what works.

## Accessibility checks beyond appearance

Record the target standard when supplied. WCAG 2.2 AA is a useful default lens, not a certification implied by this audit. Distinguish a visual risk, a measured criterion result, keyboard testing, and assistive-technology testing.

- **Contrast:** measure computed foreground/background colors, including alpha, actual surfaces, and relevant states. Normal text generally needs 4.5:1; large text 3:1 (at least 24 CSS px regular or about 18.7 CSS px bold). Relevant non-text controls/graphics generally need 3:1; apply the criterion and its exceptions correctly. A faint-looking screenshot without measurement supports a risk, not an invented ratio.
- **Keyboard/focus:** tab order, visible focus, focus not hidden by sticky UI, operability without pointer, escape/close behavior, dialog containment and return, menu/tooltip reachability, skip navigation, and no traps.
- **Semantics:** accessible names, roles, state, labels/instructions, heading order, validation association, alt text, and useful status/error announcements. Inspect DOM/accessibility data and test with assistive technology when possible; source inspection is not a screen-reader run.
- **Target/reflow:** measure target size/spacing and apply WCAG 2.2's 24×24 CSS px target criterion with its exceptions. Larger comfortable touch targets are a design recommendation. Exercise 200% zoom/text resizing; check 320 CSS px reflow or equivalent 400% zoom where applicable. Document justified two-dimensional content such as data tables.
- **Color and media:** meaning must not depend solely on color; text alternatives must communicate purpose; decorative images should not create noise; captions/transcripts matter for meaningful audio/video.
- **Locale/RTL:** test Persian/other requested RTL layouts, mixed-direction numbers and identifiers, icon direction, reading/tab order, long translations, punctuation, date formats, form alignment, and truncation. A translated string is not evidence that the layout was exercised in RTL.
- **Timing/motion:** evaluate adjustable timing where relevant, pause/stop controls, flashing, automatic movement, and `prefers-reduced-motion`. Record behavior actually observed for each preference.

If a tool cannot exercise an item, label it NOT_TESTED or BLOCKED with the missing capability. A static desktop screenshot cannot verify mobile reflow, all themes, focus, touch, reading order, or dynamic announcements.

## Graphics and purposeful motion

Check imagery for resolution at actual size, responsive crop/focal subject, aspect ratio, stretched pixels, missing/loading states, legibility of text over images, theme compatibility, consistent icon weight, compression/layout shift, and semantic relevance. Trace dynamic images with the connection reference; a polished placeholder can still conceal a failed integration.

Assess motion by its task purpose: acknowledge input, orient a transition, communicate progress, or reveal a state change. Observe timing, interruption, repeated input, performance, focus continuity, and the final stable state. Check that reduced motion retains essential feedback without unnecessary movement.

Missing motion is actionable when a required state change lacks understandable feedback or orientation. Clear text, an appropriate progress indicator, or a stable visual state may satisfy that need. Absence of decorative animation or confetti alone is not a defect. Excessive motion, auto-advancing content, layout shifts, or distracting effects can harm completion.

## Role-specific help and user manuals

Inventory help entry points and documentation for every role: onboarding, inline explanations, tooltips, empty states, error recovery, FAQ, support, and any full manual. A role may use a shared manual; verify it actually covers that role and its permissions.

For each important task, record role, goal, help entry point, document version/date if known, prerequisites, linked scenario ID, accurate/missing/stale steps, and recovery instructions. Walk through the instructions against the current UI. Verify labels, screenshots, step order, permissions, destructive consequences, mobile behavior, keyboard access, and the outcome shown after success/failure.

Identify tasks that require insider knowledge, unexplained terms, instructions for unavailable actions, help hidden behind hover, cropped support links, or obsolete multi-step flows. Explain the resulting confusion or failure and propose exact content/location changes. A missing manual is a defect when required by the brief or necessary for safe task completion; otherwise classify the evidence-backed help need or opportunity. Creating/replacing manuals is a separate deliverable when requested.

## Choose relevant installed capabilities

| Need | Appropriate capability and limit |
|---|---|
| Visual flow critique | Product Design audit with actual screenshots; follow its current evidence rules. |
| Browser interaction and responsive capture | Available Browser/Playwright/computer-use tooling, using its documented surface and the user's browser preference. |
| Runtime network/DOM/console evidence | Browser developer tooling, connectors, or permitted source/CLI inspection; preserve redacted artifacts. |
| Security finding validation or a requested security audit | A matching installed security skill with the requested scope. An ordinary UI audit does not require an unrelated full security scan. |
| Funnel/retention evidence | Analytics tools only when the task calls for those metrics and access is authorized. Screenshots do not prove conversion impact. |
| Visual alternatives | Image generation/Product Design ideation only when alternatives or assets are requested; generated art is not audit evidence of the existing UI. |
| Deliverable documents or Figma board | Relevant document/PDF/Figma skills when that output is requested; inspect rendered artifacts before delivery. |

Availability is not a mandate to use or install a plugin. When a capability is missing, record what remains unknown and continue independent checks. Keep audit results separate from any later redesign, implementation, publication, or generated assets.

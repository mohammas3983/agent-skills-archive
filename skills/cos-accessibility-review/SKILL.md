---
name: cos-accessibility-review
description: "Check a web page or app screen for accessibility problems: keyboard use, labels, contrast, structure and screen readers."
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

# Accessibility review

Check against WCAG 2.2 AA and report concrete fixes.

- **Keyboard**: everything reachable and usable with Tab, Shift+Tab, Enter, Space and arrow keys; a visible focus indicator; no keyboard traps.
- **Names and labels**: every button, link, input and icon-only control has an accessible name; form fields have labels; images have useful alt text (or empty alt if decorative).
- **Structure**: one main heading, logical heading order, landmarks, lists as lists, tables with headers.
- **Contrast and colour**: text at least 4.5:1 (3:1 for large text); meaning is never carried by colour alone.
- **Motion and timing**: respects reduced motion; no content that flashes; timeouts can be extended.
- **Dynamic content**: status messages are announced; dialogs move and trap focus correctly and return it on close.

For each problem: element, impact, fix.

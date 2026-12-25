# Accessibility, RTL and Responsive

Target WCAG 2.2 AA when practical, report the automated subset checked (e.g. Axe WCAG 2.1 A/AA) rather than claiming certification. Inspect headings/landmarks, label-control correspondence, accessible names and states, error messages with status/live region, native dialog focus/return, modals/menu keyboard order, skip link, focus visibility, contrast, reduced motion and zoom.

For Persian use `lang=fa`, `dir=rtl`, correct visual vs DOM ordering, logical CSS properties, readable digits and explicit `dir=ltr` for phone/IDs when required. Test 320/390/768/1440 where the project warrants, including fixed headers/bottom navigation, horizontal overflow, text resizing and back/forward.

Prefer native semantics over ARIA patches. Visible content in a control should appear in its accessible name. Decorative glyphs use `aria-hidden`, not redundant labels. Verify both light and dark themes, especially native file controls and small explanatory text; color-only status and animation-only instructions are insufficient.

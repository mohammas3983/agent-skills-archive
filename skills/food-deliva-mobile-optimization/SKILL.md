---
name: food-deliva-mobile-optimization
description: "Audit and optimize all DELIVA mobile web UI elements and interactions for speed, responsiveness, touch usability, RTL and accessibility. Use for responsive regression and real-device acceptance."
disable-model-invocation: true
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

# deliva-mobile-optimization

Inventory every actual public and authenticated route and reusable component in each role, including loading/error/empty states, dialogs, tables, forms, maps, menus, filters, payment and checkout. Preserve owner-approved design and business behavior. Use existing Playwright, web-design-guidelines and react-best-practices where relevant.
- Test 320/360/390/430 CSS px and tablet/desktop widths, portrait/landscape, RTL Persian and mixed numerals, long strings, dark/light, reduced motion, large text/zoom, keyboard and safe-area insets. Check overflow, clipping, sticky headers, dialog scroll, mobile keyboard, focus, touch targets, accessible names, contrast and semantic order. Prefer 44px touch targets where feasible; meet applicable WCAG 2.2 AA criteria.
- Verify every interactive element with success/error, network loss/retry and rapid input; preserve form state, cancel stale reads, handle slow loading and avoid duplicate submits. Ensure maps and animations have low-cost fallback, appropriate touch gestures and cleanup; pause offscreen work and respect reduced motion.
- Use route/section skeletons without decorative network costs, responsive WebP/AVIF, lazy below-fold resources, eager LCP, scoped JS and fonts, bounded lists and stable layouts. Measure waterfalls, long tasks, memory, JS and Web Vitals using production builds and slow network/CPU conditions. Follow fullstack-performance for quantitative gates.
- Run Chromium and WebKit emulation, and actual Android/iOS Safari if available. Clearly distinguish emulator from real-device evidence. Check four roles on representative data. Report route/component coverage, screenshots, interaction results, metrics and untested devices.

# Quality gates for public cinematic home

This is a verification **matrix**, not a guarantee from source inspection alone. Record observed browser/device evidence and actual command exit codes.

## Product and trust

- The hero states what the organization actually does, with a meaningful H1 and a direct primary action.
- Primary CTA, navigation, account/session routing, accessible footer, support and legal links remain available without waiting for video.
- Don't put sample prices, fake live courier dots, unverified delivery-time promises, testimonials or real-location labels into public operational UI.
- Distinguish illustrative imagery from licensed documentary media. Verify every asset's license/provenance; confirm consent for people or campus imagery if needed.
- Existing CMS or backend-published content remains the authoritative source where configured. Preview copy, UI animation and placeholders must not overwrite live business data.

## Interaction and accessibility

- Desktop: 1440px and a smaller laptop; mobile: ~390px and narrow 320px; test tablet and touch as relevant.
- Keyboard Tab, Skip link, Escape, focus-visible, correct headings, landmarks and visible form labels.
- RTL / LTR translation: line wrapping and stable animation DOM, with local language fonts.
- Reduced-motion, stalled video, failed media, slow network, offline and disabled-JavaScript content are useful and understandable.
- No unsolicited loud audio, no hover-only navigation, no scroll hijack, no fake progress or infinite pinned section.

## Media and performance

- Confirm real dimensions, codec, frame rate and bytes. Poster is optimized and requested promptly; videos are lazy or conditionally loaded.
- Measure Core Web Vitals with representative mobile throttling and actual browser runs; target good LCP/CLS/INP rather than only a source PDF's example threshold. Large assets require evidence-based budgets, not an arbitrary one-size-fits-all maximum.
- Check CPU/memory/frame stability during continuous and rapid reverse scrubbing; verify seek timing and fallback on Safari/iOS if available.
- Avoid rendering heavy canvas/GSAP trackers offscreen, repeated listeners, unnecessary setState on scroll, unbounded frames or third-party scripts without necessity.

## Release evidence

1. Record paths touched and any installed dependency.
2. Capture desktop and mobile screenshots and at least one scroll interaction or video evidence when motion was actually implemented.
3. Report build/typecheck/lint/tests only when run, with exit codes. Report unavailable browsers honestly.
4. Compare existing navigation, public login/roles and conversion flow before/after.
5. Keep deployment, paid generation, provider calls and Git push outside implied design approval; request explicit consent if later needed.

## Acceptance levels

- **Concept:** responsive preview and proposed story, with known placeholders.
- **Implemented/unverified:** code and assets integrated, browser/QA not completed.
- **Verified locally:** documented device/browser/tests for that exact revision.
- **Launch-ready:** additionally requires content licensing, operational/SEO/a11y/performance acceptance and owner release authorization.

---
name: food-cinematic-public-home
description: "Design or implement cinematic scroll-led public home and landing pages from a brand brief, PDF, visual reference, or existing frontend. Use for storyboards, scene imagery, scroll-scrub video, responsive visual prototypes and production-ready public-page integration; not for ordinary dashboards or backend-only changes."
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

# Cinematic Public Home

Create an evocative public-facing homepage that remains useful, accessible and truthful. This skill is **a method**, not a fixed visual theme, framework, provider, or permission to publish. Reuse it for any brand; never copy the reference brand's logo, palette, product, subject, prices, footage, or claims.

## Choose the requested outcome

- **Explore / “what would it look like?”:** inspect the supplied reference and existing website; produce a visual direction, 4–7 beat storyboard, and an independent viewable concept. Do not replace live routes.
- **Implement:** build the approved experience using the project's actual stack, preserving existing content contracts, authentication, navigation, and domain behavior. A prior concept or illustrative frame is not evidence of working video, CMS, or API.
- **Review / tune:** inspect current browser behavior and actual assets, identify concrete motion/performance/accessibility issues, and make scoped fixes.

## Workflow

1. **Inspect:** read the project's instructions, current homepage, styles, brand assets, user journeys, content provider, tests, and change status. Identify whether the request is concept-only or authorized to modify the public route. Keep other work and dirty changes intact.
2. **Define the narrative:** identify who visits, the one primary action, and 4–7 visual beats with meaningful beginning/transformation/arrival. State what is factual, what is illustrative, and what awaits content or legal clearance. Keep the primary CTA and accessible navigation reachable without completing the animation.
3. **Design one coherent visual language:** choose the project's own colors/type, lighting, framing, spatial continuity, still fallback and mobile crop. Use a *scene bible* to keep each subject/object consistent across generated frames. Read [references/storyboard-and-media.md](references/storyboard-and-media.md) when using AI frames, image-to-video, media assembly, or prompts.
4. **Prototype before integration:** create a self-contained HTML or isolated application route, depending on what the project already supports; label mock controls, fake telemetry and illustration clearly. Verify at desktop and mobile sizes. No third-party media generation or paid services without authorization.
5. **Select playback strategy:** scroll-directed video, image sequence, or CSS/DOM motion based on evidence of asset quality, network cost, browser support, and user preference. The source guide uses scroll-linked video, **not** autoplay as a substitute. Read [references/scroll-implementation.md](references/scroll-implementation.md) when writing the effect.
6. **Integrate without inventing business truth:** keep existing content/permission/API boundaries. Do not wire visual scenes to live order/payment/location state unless corresponding real, authorized data exists. Preserve CMS editability if the site already has it.
7. **Verify and document:** check phone and desktop views, touch scrolling, Safari where feasible, reduced motion, keyboard order, poster/loading states, layout shift and key conversion links. Use [references/quality-gates.md](references/quality-gates.md) for the acceptance matrix. Report tests with commands and actual results; do not present a still concept as a functioning finished site.

## Deliverables

For a concept: concise concept rationale, scene/storyboard table, viewable responsive mockup, and media/assets still needed. For implementation: modified file list, source-of-truth boundaries, responsive and accessible fallbacks, test evidence, remaining blockers. Keep an explicit separation between “concept”, “implemented but unverified”, “verified”, and “external dependency”.

## Routing

- Scene prompts, object continuity, codecs, poster and mobile variants → [storyboard-and-media.md](references/storyboard-and-media.md).
- GSAP ScrollTrigger/video scrubbing, alternatives and lifecycle cleanup → [scroll-implementation.md](references/scroll-implementation.md).
- Performance, accessibility, semantic content and browser acceptance → [quality-gates.md](references/quality-gates.md).

This method was informed by the supplied *Golestan Tea — Build Journal V2* (2026), especially its six-keyframe narrative, short inter-scene clips and Chapter 9 risk analysis. Its original sample uses a different brand and an older Next.js version; **adapt the mechanism, not its concrete branding, defaults or tooling instructions**.

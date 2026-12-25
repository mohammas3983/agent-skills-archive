# Scroll-linked animation engineering

Read only when implementing or debugging the animated public page. Scroll-scrub playback maps **scroll progress to narrative progress**, not to user's actual operational state.

## Choose the lightest trustworthy renderer

| Strategy | Prefer when | Caution |
|---|---|---|
| CSS transitions / layered illustration | 3–5 simple transitions, weak devices, no footage | Avoid parallax excess and scroll traps |
| Image sequence on canvas / HTML | Need frame-accurate scrub and controlled preload budget | Many frames, memory, loss of accessibility without DOM copy |
| Video currentTime scrubbing | Good pre-produced continuous footage, desktop bandwidth/support | Seeking may stutter on Safari/mobile or highly compressed media |
| Short ambient looping clip | Hero atmosphere without strict scroll-sync | This is **not** a cinematic scroll implementation by itself |

Use the project's current animation dependencies if appropriate. Do not install GSAP merely because a reference uses it; add a new library only if the actual implementation requires it and the user authorized package changes.

## ScrollTrigger-style video contract

Conceptual timeline:

```text
document scroll fraction 0..1
    -> bounded story fraction 0..1
    -> video currentTime = fraction * duration
    -> HTML overlay visibility by story beats
```

Implementation invariants:

- A normal semantic document exists **without** JavaScript. Make each message and the CTA readable to screen readers outside the video.
- If using a pinned hero, limit its length to the actual narrative; provide an obvious skip link to the next section. Do not block native wheel/touch or trap keyboard navigation.
- Initialize only after video metadata is available, guard duration and seekability; use a stable ref, no re-render per wheel event.
- Coalesce rapid progress updates with requestAnimationFrame or a similar scheduler, clamp time, and avoid excessive seeking for tiny progress changes. GSAP ScrollTrigger scrub must be cleaned up on unmount, route transition and component reinitialization.
- The element uses muted, playsInline, a poster and an explicit fallback. Test Safari in reality; setting attributes alone does not prove decoding or seeking support.
- Keep text overlays in the DOM, preserving reading order and legible contrast. For RTL, test visual positioning, character shaping, focus and direction during transitions.
- On prefers-reduced-motion, disabled JS, reduced bandwidth, video failure or unsupported scrubbing: render the poster and a concise ordinary explanation with action(s), not an empty 400vh region.
- Consider mobile still-first by default; do not automatically download a large desktop video on phones.
- Fetch media only when appropriate; reserve element aspect ratio to avoid layout shift. Do not preload full videos indiscriminately across the site.

## Recommended architecture (adapt to current stack)

```text
PublicHome (server/static content and SEO headings)
  ├─ PrimaryNav + SkipToContent + PersistentCTA
  ├─ StoryHero
  │   ├─ Poster / source-set or verified video
  │   ├─ ScrollProgressController (client-only, disposable)
  │   └─ SemanticOverlayTimeline (DOM content)
  ├─ CoreServiceSections (normal document flow)
  └─ Footer
```

Use isolated CSS names/design tokens. Never overwrite shared dashboard, checkout, accessibility or auth styles merely to achieve visual effects. In an existing React/Next app, examine its installed Next version's local documentation before modifying App Router conventions.

## Failure diagnosis

1. **Black first frame or layout jump:** poster, aspect ratio and loading fallback missing.
2. **Video jitter:** long GOP/high compression, too many seeks, multiple scroll listeners or unsupported browser codec; profile before recoding.
3. **Long blank scroll:** sticky region too tall relative to meaningful beats, content invisible or media failing.
4. **Motion sensitivity:** reduced-motion fallback absent or scroll physically hijacked.
5. **Wrong overlay timing:** use named story beats, not hardcoded percentage markers copied from another site's narration.
6. **Bad mobile composition:** create separate art direction/crops, not desktop center-crop blindly.

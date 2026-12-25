# Storyboard and media production

Read this reference when preparing scenes, prompts, video/audio assets, or a content production brief. The source reference is the supplied **Golestan Tea — Build Journal V2**, chapters 1–4 and 8 (PDF, 22 pages); it describes *one example workflow*, not universal requirements.

## Story before tooling

Write a short scene bible:

| Field | Record |
|---|---|
| Brand | Legal name, real brand colors, approved logo/font and tone |
| Audience/action | Visitor need and the CTA that remains visible at every stage |
| Fixed subjects | Identical rider/product/object/clothing/vehicle details across frames |
| Environment | Real/licensed site, illustrative environment or abstract set; label correctly |
| Visual continuity | Camera position, lens, lighting direction, palette, subject scale and silhouette |
| Story beats | 4–7 ordered frames with what changes, overlay intent and transition |
| Truth boundaries | Any illustrative location, ETA, status, price or customer feedback |
| Asset status | Approved/licensed, generated concept, missing, or external permission needed |

Each beat must have a reason to exist: **explain**, **reassure**, **invite**, or **show the service**. Avoid making visitors scroll through an unrelated film to reach the real action.

## Prompt card for a scene

Use this as a flexible *template*, not copy-paste content for every brand:

```text
Brand and intended visitor:
Visual mood and palette:
Frame [number] — transition from previous frame:
Same recurring subject/object, wardrobe/materials, approved logo placement:
Setting and license status (real / conceptual / abstract):
Composition, lens, focus, contrast and light direction:
Action/motion within this frame:
Where UI text can safely overlay without losing legibility:
Aspect ratio and required crops (desktop/mobile):
Exclude fabricated real-world claims, text artifacts and other brands:
```

For image-to-video, describe the **movement between adjacent frames**, object continuity, camera action, duration and easing; check the generated result rather than trusting the prompt. Logo and UI text are usually safer as HTML overlays than as generated pixels. No particular image generation provider is required.

## Practical sequence

1. Design a small set of *key* frames, normally 4–7 depending on narrative.
2. Review every still for consistency, provenance, typography safety and feasible crops.
3. Generate or animate short transitions only if motion materially helps comprehension. The PDF's illustrative sequence uses six stills and five clips of a few seconds each.
4. Assemble a continuous timeline with scene-appropriate cuts or restrained dissolves, without introducing unintended action jumps; export silent if sound is unnecessary.
5. Produce a first-frame poster (desktop and mobile). Where scrub performance requires frequent seeking, test appropriate keyframe intervals, codec and compression empirically.
6. Maintain a mobile-specific crop or a still/low-motion story. Crop must preserve the focal subject and CTA.

## Delivery package and provenance

- Storyboard/shot list, key image files, optional short clips and master timeline.
- A dated asset provenance table (file, author/source, license/approval, resolution, target use).
- Responsive poster(s), video variants if approved, codecs/size and dimensions verified with actual tools.
- Alt text for informative stills; decorative imagery gets empty alt. Captions and HTML carry actionable content, not hardcoded text baked into a video.
- A no-video fallback with equivalent essential information and primary action.

### Reading the original guide critically

The PDF mentions Next.js 14, Kling 3.0, CapCut, GSAP, Framer Motion and Vercel as **its chosen example tools**. A site running newer Next.js or Motion need not switch versions or deploy to Vercel. Its video export page contains an inconsistent portrait-resolution/landscape label: always verify actual width, height and aspect ratio rather than reproducing that typo. Specific MB/bitrate/keyframe guidance is a starting experiment, not a guarantee across browsers.

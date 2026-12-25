# Colors

Use the brand, brief, or reference files when they set colors. Otherwise, start from a palette below and adjust it to the subject. For Excalidraw Canvas diagrams, use the palette in `formats/excalidraw.md` instead.

## Build a palette

Give every color a job: a neutral background, dark text, one primary accent, one or two supporting accents, a muted gray for secondary text, and a light color for rules. Presentations name these `background`, `text`, `primary`, `secondary`, `muted`, and `line`.

Pick accents that relate on the color wheel:

- **Complementary:** opposite hues. The strongest contrast. Use one for the main accent and the other for a single highlight.
- **Split complementary:** a base plus the two hues beside its opposite. Vivid but balanced, and a safe default when you need three accents.
- **Triadic:** three evenly spaced hues. Let one lead and use the other two sparingly.
- **Analogous:** neighboring hues. Calm and cohesive, but too similar to tell categories apart.
- **Monochromatic:** shades of one hue. Good for ordered values, not for separate categories.

Keep most of the page neutral and save bold color for what needs attention. Several bright colors at full strength overwhelm the content; add a neutral or tone the extra accents down. Keep accents clean and saturated, not pale or washed out.

## Contrast and color vision

- Text needs 4.5:1 against its background, or 3:1 for large text.
- Chart marks, icons, and rules that carry meaning need 3:1 against their background.
- Red-green color blindness is common. Don't separate things only by red versus green of similar lightness. Vary lightness as well as hue.
- Don't rely on color alone. Add labels, direct series names, markers, or patterns.

## Charts

- **Categories:** use distinct hues of similar weight, with the primary accent first. Keep to about six colors and group the rest as "Other".
- **Ordered values:** use one hue from light to dark. For values above and below a midpoint, use two hues around a neutral middle.
- **Emphasis:** color the series that matters and gray the rest.
- Never reuse text or rule grays as series colors.

Paperworks picks chart colors on its own. It starts with `primary` and `secondary`, then uses Bionic's light or dark `primary`, `secondary`, `success`, `warning`, and `danger` strong accents in that order. It skips colors that look alike for typical or red-green color-blind vision and searches additional hues when a chart needs more distinct colors. If it cannot find enough distinct colors on a slide, change the palette or set the colors yourself with `design.chart_style.colors`. Paperworks warns when a specified color is faint on a chart's slide or when colors look alike for color-blind viewers. For multiple area series, translucent fills reveal overlap while opaque outlines carry the contrast; use a line chart if the trends are still hard to follow.

## Starter palettes

Each lists background, text, then accents. Check an accent's contrast before using it for text. Light accents work as fills and highlights, not as text or thin chart marks.

- Formal: `#F6F7F8`, `#18212B`, `#0868E0`, `#9CBFDF`, `#C66A36`
- Casual 1: `#F5F1E8`, `#26332F`, `#F48067`, `#00B49B`, `#FFEFAE`
- Casual 2: `#EDF2EF`, `#24312D`, `#217F73`, `#A5CBB4`, `#E46146`
- Modernist: `#F2F0E9`, `#181817`, `#E33B2E`, `#1458C0`, `#F0BB24`

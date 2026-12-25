# Presentations

Use the user's brief and references to decide what the deck needs to say. Propose an outline before building it. Don't invent claims, numbers, or quotes.

## Build the deck

Use the Paperworks SDK in `run_python`. Stage images with `stage_files`, then refer to them by their `/inputs/...` paths. For accurate text fitting, stage the fonts you use (including needed weights) under `/inputs/paperworks/fonts/` with `stage_files` for each build run.

```python
from paperworks.ppt_builder import Deck

deck = Deck("Project update", design={"palette": {"primary": "#0868E0"}})
deck.add_title("Project update", subtitle="Decisions and next steps")
deck.add_bullets("Decisions needed", ["Confirm scope", "Agree on next steps"])
deck.add_statement("Agree on scope before committing to dates",
                   appearance={"surface": "inverse"})
print(deck.build("/outputs", "project-update-draft"))
```

`build()` writes a draft PPTX you can render. Print its result and check `status` and `lint`. Fix errors and review warnings.

## Pick a slide

Any slide can have `sources` and `notes`. Put full citations in `sources`; Paperworks adds them to the notes. You can also set `appearance`, `title_size`, `body_size`, `density`, and `line_spacing` per slide. `tight`, `normal`, and `relaxed` spacing adjust each text role's default, so titles stay tighter than body copy. A number from 0.8 to 1.5 sets the same spacing for all text on the slide.

Use lists for collections. Paperworks names the slide and field if something is invalid. A deck can have up to 60 slides.

The table below is a quick map, not the full set of options. Most `add_*` methods take `**fields`, so their signatures won't show you every layout or style choice. Check the options for the slides you plan to use:

```python
from paperworks.ppt_builder import deck as spec
print(spec._FIELDS["image_text"])  # required and optional fields
print({field: choices for (slide, field), choices in spec._ENUMS.items()
       if slide == "image_text"})  # layout choices
```

For nested image options, read `_check_image` in `paperworks/ppt_builder/deck.py`. Chart and table options are in `_check_structure`. If two layouts sound similar, `BUILDERS` in `paperworks/ppt_builder/slide_types.py` points to the code that draws each one.

| Method | What it's for |
| --- | --- |
| `add_title(title)` | Cover. Add a `subtitle` or `image`. `layout` can be `split`, `centered`, `overlay`, or `poster`. |
| `add_section_divider(title)` | Starts a new section. One divider can separate two content sections. |
| `add_statement(text)` | One large thought. Optional `kicker`. |
| `add_quote(text, attribution)` | Quote with optional `detail`. |
| `add_bullets(title, bullets)` | Short list. Set `style` to `bullet`, `numbered`, or `plain`. `layout="two_column"` splits longer lists. An item can have `{"text": "…", "sub": ["…"]}`. |
| `add_columns(title, columns, reason)` | Two to four groups with `bullets` and optional `heading`. `reason` explains the grouping. |
| `add_options(title, options)` | Two to four choices, each on its own card. Each needs a `title`, `detail`, and an `image` or `icon`. Optional `subtitle` and `prompt`. |
| `add_image_text(title, image, bullets)` | Pair an image with bullets. Put it on the `left` or `right`. |
| `add_timeline(title, events)` | Two to six dated events with `label` and `title`. Optional `detail`. |
| `add_process(title, steps)` | Two to six ordered steps with `title`, optional `detail` or `icon`. Horizontal steps keep all text inside their chevrons; use `layout="vertical"` when copy needs more room. |
| `add_before_after(title, before, after)` | Two centered sides, each with `heading` and `bullets`. Uses larger list text by default and adds spacing for short comparisons. Explicit `body_size` choices still apply. |
| `add_matrix(title, x_axis, y_axis, items)` | Two labeled axes. Each item has a `label` and `x`/`y` coordinates from 0 to 100. |
| `add_cycle(title, steps)` | Three to six steps around a loop. |
| `add_image_grid(title, images)` | Two to six images, with optional captions. `layout` can be `grid` or `strip`. |
| `add_stat_callout(stats)` | One to four stats with `value` and `label`. Each may have a `detail` or `icon`. Slide `title` is optional. |
| `add_table(title, table)` | Editable table. Columns, rows, and styling are below. |
| `add_chart(title, chart)` | `chart` needs `type`, `categories`, and `series` with `name` and `values`. Types: `bar`, `horizontal_bar`, `stacked_column`, `line`, `area`, `pie`, `donut`. Use `area` for a single series; for several trends use `line`. Side layouts (`chart_left`/`chart_right`) need an `insight`. |
| `add_full_bleed_image(image)` | Image across the slide. Optional `caption`. |
| `add_closing(title)` | End slide. Optional `lines`. |

Section dividers, statements, quotes, and closings also take `background_image`. Paperworks adds a wash so the text stays readable.

Look at layout choices before building the whole deck. A vertical timeline gives longer labels room; a horizontal one makes short milestones easy to scan. An image can sit on either side of the copy, fill the slide with a caption, or join others in a strip. Keep the deck's colors and fonts consistent, but choose the composition for each slide's point.

Visible text can be a string or styled runs. This works in titles, bullets, captions, tables, and footer labels:

```python
{"runs": [{"text": "Ready for "}, {"text": "launch", "bold": True, "color": "primary"}]}
```

A run inherits the field's style unless you set `bold` or `color`. Use a palette role or `#RRGGBB` for color. Chart category and series names, paths, notes, sources, and image alt text stay plain strings.

Built-in text boxes and table cells preserve spaces and render each tab as four spaces. Use columns or tables for alignment rather than padding text with whitespace.

## Tables

A table has one to six columns and one to thirty rows. Every row needs the same number of cells as columns.

Columns can be strings or objects with `text`, `width` (a fraction of the table), `fill`, `bold`, `header_border`, and `align`. Columns without a width share the remaining space. Rows can be lists or `{"cells": [...], "shade": True}`. A row can also use `highlight` or `fill`.

A cell can be a string or `{"text": "…", "emphasis": True, "fill": "secondary", "align": "right"}`. Cell fill takes priority, then row fill, then column fill, so a shaded or highlighted row spans the whole table. Set a cell's fill to `transparent` to leave it unfilled. For horizontal text alignment, set `align` to `left`, `center`, or `right` on a column to align its header and cells; an individual cell can override it. The default is left-aligned.

Standard tables draw thin rules between rows. For a comparison, put the criteria in the first column. To leave the corner above the criteria open, keep that header's text empty, as below. A labeled header should keep its fill and border. Set `style` to `{"variant": "comparison"}` for roomier headings. Add `grid` inside `style` to choose the line color, width, and outer border.

```python
deck.add_table("Model tiers", {
    "columns": [{"text": "", "width": 0.2, "fill": "transparent",
                 "bold": True, "header_border": False},
                {"text": "Air", "align": "center"}, {"text": "Pro", "align": "center"}],
    "rows": [{"cells": ["Best for", "Drafting", "Analysis"], "shade": True},
             ["Speed", "Fast", {"text": "Faster", "emphasis": True, "align": "right"}]],
    "style": {"variant": "comparison", "grid": {"color": "line", "width_pt": 1}},
})
```

## Style the deck

Choose colors for this deck using `formats/colors.md`. Don't reuse the example blue by default. Set them in `design.palette`: `background`, `text`, `primary`, `secondary`, `muted`, and `line`. Use `appearance={"surface": "inverse"}` to invert one slide. Define more palettes in `design.surfaces`. A slide can also change its `appearance.accent` or hide its frame or footer. The next slide returns to the deck palette.

You can also set heading and body `fonts`, `density`, `margins`, text sizes, a `frame`, and footer `chrome`. For a top band, use `{"frame": {"style": "band", "edges": ["top"]}}`. PowerPoint doesn't embed fonts, so pick ones the recipient has. Nested bullets sit closer to their parent than separate list items. Dense bullet lists tighten the gaps between items before reporting overflow. If a title or list still overflows, shorten it or split the slide. Those layouts won't shrink text to cram it in.

`design.image_style` sets the default fit and border. Use `contain` to keep a screenshot or diagram whole. Use `cover` for photos that can crop. An image can override `fit`, `focal_point`, `border`, `border_color`, and `border_width_pt`. Charts can set borders through `design.chart_style` or `add_chart`. Series colors start with `primary` and `secondary`, then add the fixed accents listed in `formats/colors.md`. To set them yourself, pass two to eight `#RRGGBB` values in `design.chart_style.colors`, and fix any warning about faint or look-alike colors. Highlighting a series keeps its assigned color and uses a stronger stroke for emphasis.

Paperworks won't download images from URLs. Use a staged file: `{"path": "/inputs/hero.png", "alt": "Description"}`. Convert SVGs to PNGs before building.

## Custom slides

Use `add_custom(reason, code)` for layouts the built-ins can't make, such as an annotated diagram. `code` gets `slide`, `prs`, `theme`, and python-pptx helpers like `Inches`, `Pt`, and `RGBColor`. Paperworks checks slide bounds. Check the render for text that doesn't fit, overlaps, and unreadable labels.

## Must follow rules

- Pick a look for this deck before building: palette, fonts, and image treatment. Use the brief or references. Don't reuse the example blue by default.
- Find a visual motif: a shape, color, icon style, or frame. Repeat it on the cover, dividers, and visual slides so they belong to the same deck.
- Make one point per slide. Put the takeaway in the title, not a topic like “Results.” Covers and section slides can orient the reader.
- On custom slides, avoid cards or panels, shadows, and rounded corners. Use spacing, typography, imagery, and simple shapes for hierarchy instead.
- Cut setup lines like “Here's the thing,” “What most people miss,” and “As you can see.” If a slide answers a question, put the answer in its title.
- Use facts instead of vague praise like “significant improvement” or “game changer.” Leave out claims you cannot support.
- Skip “not just X, but Y,” dramatic fragments, and clever-sounding last lines. End on a conclusion, decision, or next step instead of recapping the deck.
- Keep text readable at slide size. Check contrast and label differences instead of relying on color alone. Remove frames or accents that fight the content.
- No emoji in deck content unless the user asks for them. Use real icons when they help, and keep their style consistent.
- No em dashes in deck copy. Use a period, comma, or colon.

## Check the deck

Build a draft to render. Take one slide at a time. Read every bullet under **Must follow rules** for that slide, in order. Decide whether it applies and whether the slide passes. Fix failures and render again.

Check the deck-wide rules against the full sequence: the palette, fonts, image treatment, and visual motif. Also look for cut-off text, overlaps, tiny labels, bad crops, and misleading charts. If you cannot inspect a slide, it has not passed. Do not build or deliver the final deck until every slide passes every applicable rule.

If an Office processor is available, check that the file opens and render it:

```text
bionic_tool(name="office.validate", args=["--source-path", "presentation.pptx"])
bionic_tool(name="office.render", args=["--source-path", "presentation.pptx"])
```

Use `--page-number` and `--quality` to inspect small text. If those tools are unavailable, use another way to review the deck. Once it passes, build and validate the final PPTX, then save it with `deliver_file_to_user`. Attach an image with `attach_file` before showing it to the user.

## Export to PDF

When needed, use `office.convert` to export the full deck as a PDF using the same conversion as `office.render`:

```text
bionic_tool(name="office.convert", args=["--source-path", "presentation.pptx", "--format", "pdf"])
```

## Edit an existing deck

Use existing PPTX files directly in `run_python`. For FODP, ODP, OTP, POTX, PPS, PPSX, or PPT, convert to PPTX first:

```text
bionic_tool(name="office.convert", args=["--source-path", "presentation.odp"])
```

Without `--format`, presentation conversion produces PPTX. Stage the returned `output_path` under `/inputs/` in `run_python` to inspect or edit it.

To convert an edited PPTX to FODP, ODP, OTP, POTX, PPS, PPSX, or PPT, add `--format` with the output extension:

```text
bionic_tool(name="office.convert", args=["--source-path", "presentation-edited.pptx", "--format", "odp"])
```

Other formats must go through PPTX: ODP → PPT requires ODP → PPTX → PPT, for example.

Conversion leaves the original untouched and writes a new scratchpad file. It may lose formatting, macros, signatures, or unsupported features. Tell the user about the conversion and any losses you identify; do not promise a lossless round trip. Input and output are limited to 100 MiB each; Python inputs share a 100 MiB total budget. If the Office Document Processor is unavailable, do not keep retrying.

Paperworks makes new decks. Use `python-pptx` in `run_python` to edit an existing PPTX. Change only what the user asked for. Keep its slide size, theme, layouts, notes, charts, and formatting. When changing text, edit the runs so you don't wipe out their styling. Render the affected slides and check that nothing else moved.

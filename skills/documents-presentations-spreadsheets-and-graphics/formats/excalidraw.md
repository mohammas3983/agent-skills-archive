# Excalidraw Canvas diagrams

A canvas is a `.excalidraw` JSON file for editable flows, architecture, state machines, mind maps, and wireframes. Once delivered, the user can edit it in Bionic’s Canvas tab; their changes are saved automatically.

SVG suits finished illustrations; charts suit quantitative data (see `formats/graphics-and-images.md`). Honor the user’s requested format. For Canvas, use the fonts and palette below rather than the generic document styling choices.

## Document structure

Example of a complete document with two labelled boxes and a connector:

```json
{
  "type": "excalidraw", "version": 2, "source": "https://lmstudio.ai",
  "elements": [
    {
      "id": "box-a", "type": "rectangle", "x": 0, "y": 0, "width": 200, "height": 100,
      "strokeColor": "#1971c2", "backgroundColor": "#a5d8ff", "roundness": { "type": 3 }, "roughness": 0, "seed": 41207,
      "boundElements": [{ "type": "text", "id": "label-a" }, { "type": "arrow", "id": "arrow-a-b" }]
    },
    {
      "id": "label-a", "type": "text", "x": 10, "y": 36.5, "width": 180, "height": 27,
      "text": "Editor", "originalText": "Editor", "fontSize": 20, "fontFamily": 6, "lineHeight": 1.35,
      "textAlign": "center", "verticalAlign": "middle", "containerId": "box-a", "seed": 12904
    },
    {
      "id": "box-b", "type": "rectangle", "x": 320, "y": 0, "width": 200, "height": 100,
      "strokeColor": "#2f9e44", "backgroundColor": "#b2f2bb", "roundness": { "type": 3 }, "roughness": 0, "seed": 60318,
      "boundElements": [{ "type": "text", "id": "label-b" }, { "type": "arrow", "id": "arrow-a-b" }]
    },
    {
      "id": "label-b", "type": "text", "x": 330, "y": 36.5, "width": 180, "height": 27,
      "text": "Canvas file", "originalText": "Canvas file", "fontSize": 20, "fontFamily": 6, "lineHeight": 1.35,
      "textAlign": "center", "verticalAlign": "middle", "containerId": "box-b", "seed": 33471
    },
    {
      "id": "arrow-a-b", "type": "arrow", "x": 208, "y": 50, "width": 104, "height": 0,
      "points": [[0, 0], [104, 0]], "endArrowhead": "arrow", "roughness": 0, "seed": 20755,
      "startBinding": { "elementId": "box-a", "focus": 0, "gap": 8 },
      "endBinding": { "elementId": "box-b", "focus": 0, "gap": 8 }
    }
  ],
  "appState": { "viewBackgroundColor": "#ffffff", "gridModeEnabled": false },
  "files": {}
}
```

`elements` lists drawing elements back to front. Omit `index` on new elements. Keep `appState` to background/grid settings; omit scroll, zoom, and selections. `files` stores embedded images; leave it empty for shape-based diagrams, but preserve it when editing.

## Shapes and coordinates

Every element has a unique string `id`, a `type`, and numeric `x`, `y`, `width`, and `height`. Units are pixels; y grows downward. Shapes use their top-left corner. Negative positions are fine; dimensions must be nonnegative. Elements with both dimensions zero disappear.

Diagram types: `rectangle`, `ellipse`, `diamond`, `text`, `arrow`, `line`. Common defaults: dark stroke `#1e1e1e`, transparent fill, solid stroke/fill, `strokeWidth: 2`, `opacity: 100`, `angle: 0` (radians), `roundness: null`, `groupIds: []`, `locked: false`.

Prefer `roughness: 0` on new shapes, arrows, and lines for clean, precise strokes. Omitting it uses the library’s sketchy default of `1`. `strokeStyle` accepts `solid`, `dashed`, `dotted`; `fillStyle` accepts `solid`, `hachure`, `cross-hatch`. Rounded rectangles use `roundness: {"type": 3}`; diamonds/lines use type `2`.

Shared `groupIds: ["group-storage"]` group elements. A `frame` with `name: "Backend"` encloses members whose `frameId` matches its id. Optional `link` accepts absolute HTTP(S) URLs; Bionic opens them in the system browser, not Canvas. File/relative links are not opened.

## Text and labels

Text requires nonempty `text`, matching `originalText`, `fontSize`, `fontFamily`, `lineHeight`, and dimensions. Import does not measure or wrap text; `\n` separates lines.

| Use | fontFamily | lineHeight |
| --- | --- | --- |
| Nunito: titles and labels | 6 | 1.35 |
| Cascadia: code/monospace | 3 | 1.2 |
| Excalifont: hand-drawn | 5 | 1.25 |

Keep existing fonts when editing. `textAlign` is `left`, `center`, or `right`; `verticalAlign: "middle"` helps later resizing but does not position newly written text.

Rectangular box label geometry:

```python
padding = 10
label_width = box_width - 2 * padding
label_height = font_size * line_height * len(text.split("\n"))
label_x = box_x + padding
label_y = box_y + (box_height - label_height) / 2
```

Set `containerId` to the box id, use centered/middle alignment, and add `{ "type": "text", "id": "label-id" }` to the box’s `boundElements`. One bound label per container. Standalone text uses no container. Give diamonds/ellipses extra inset space.

Estimate each line’s glyph width at `0.6 * fontSize` per Latin character, `1.0 * fontSize` per CJK character, plus breathing room. Enlarge boxes or insert newlines instead of shrinking below 16px. Shape labels can use the inner box width for centering. Arrow labels instead need estimated glyph width: bind them to the arrow the same way; their center is computed at its midpoint.

## Connectors

Arrows and lines require a `points` array of at least two numeric coordinate pairs, relative to their `x`, `y`, beginning with `[0, 0]`. Width/height are the points’ bounding dimensions, not signed endpoint offsets.

```text
Right: [[0, 0], [120, 0]]                         width=120, height=0
Left:  [[0, 0], [-120, 0]]                        width=120, height=0
Bent:  [[0, 0], [60, 0], [60, 120], [180, 120]]   width=180, height=120
```

Route edge-to-edge, not through boxes. Use `startBinding`/`endBinding` as in the example and reciprocal arrow entries in each box’s `boundElements`. `focus: 0` aims at the center; `gap: 8` leaves space at the boundary. Bindings do not determine the initial route. Use ordinary multi-point arrows for bends; omit `elbowed` and fixed-point routing metadata on new arrows.

`startArrowhead` defaults to `null`; `endArrowhead` defaults to `arrow` for arrows, `null` for lines. Other useful values: `triangle`, `dot`, `bar`. Use `null` for no head.

## Layout and color

Default layout: 200×100 boxes, 120px horizontal gutters, 80px vertical gutters, 20px grid. Align rows/columns. Use 28px titles, 20px labels, 16px annotations. Keep connectors clear of unrelated labels and shapes.

| Meaning | Stroke | Fill |
| --- | --- | --- |
| Neutral | `#1e1e1e` | `transparent` or `#e9ecef` |
| Blue | `#1971c2` | `#a5d8ff` |
| Green | `#2f9e44` | `#b2f2bb` |
| Red | `#e03131` | `#ffc9c9` |
| Yellow | `#f08c00` | `#ffec99` |
| Violet | `#6741d9` | `#d0bfff` |

Use three meaningful hues plus neutral, dark label text, and a white canvas unless requested otherwise. Prefer the editor’s palette to custom tints so later user edits stay coherent.

## Editing and delivery

Generate geometry with a small Python script using named dimensions and `json.dump`, not repeated hand calculations. No external dependencies are needed.

Re-read existing files immediately before editing: the user may have moved things. Patch by id; preserve unrelated geometry, styling, ordering, images, and metadata. Update both `text` and `originalText` for changed labels. Leave `version`, `versionNonce`, `updated`, and `index` untouched on unrelated elements; omit them on new ones. When deleting, remove references from bindings, `boundElements`, `containerId`, and `frameId` too.

Before delivery, parse the JSON and check unique ids, finite coordinates, nonzero geometry, valid point arrays, text heights, label fit, and unintended overlaps. All references must resolve; text/arrow bindings must be reciprocal.

## Rendering and visual review

Call `excalidraw.render` through `bionic_tool`. Arguments are alternating flag/value strings, not a shell command. `--source-path` is required. Relative paths resolve from the working directory; absolute paths require read access.

```text
bionic_tool(name="excalidraw.render", args=["--source-path", "diagram.excalidraw"])
bionic_tool(name="excalidraw.render", args=["--source-path", "diagram.excalidraw", "--scale", "1"])
```

`--scale` is a positive number, defaulting to 2. Renders the saved scene with the same Excalidraw library and bundled fonts as the Canvas tab, in light mode with the document background and 20 scene pixels of padding. It does not capture the editor viewport or unsaved changes. External embeds stay inert and are reported as warnings; missing images or fonts fail explicitly. Empty drawings cannot be rendered.

Input shares the Canvas tab's 100 MiB limit. Output is limited to 8,192 pixels per side, 32 Mi-pixels, and 64 MiB of PNG data. Reduce `--scale` if the output is too large. Rendering times out after 30 seconds, including queue time. Region/frame selection is not supported yet.

Rendering returns a PNG in the session scratchpad without modifying the source. To display it to the user, call `attach_file` with its output path first. Use `deliver_file_to_user` to save the PNG into the workspace if requested; keep the `.excalidraw` file as the editable deliverable.

Inspect the saved drawing for text clipping, label placement, and connector routing; revise and render again before delivery. If rendering is unavailable, state what remains visually unverified.

If the `.excalidraw` source was generated with `run_python`, deliver that file with `deliver_file_to_user`. Open the delivered `.excalidraw` file with `open_file_in_side_editor` when available so the user gets the editable Canvas tab, and link it in your reply.

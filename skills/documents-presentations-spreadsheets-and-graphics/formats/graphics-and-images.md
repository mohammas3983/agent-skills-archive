# Diagrams, charts, and graphics

- **Editable diagrams:** default to `.excalidraw` in Bionic’s Canvas tab for flows, architecture, state machines, mind maps, and wireframes, unless the user requests another format. Read `formats/excalidraw.md` for authoring, fonts, palette, rendering, and delivery.
- **Finished illustrations:** generate SVG with a `viewBox`, explicit dimensions, and enough padding for labels and arrowheads. Keep text as text.
- **Data charts:** use plotting tools and verify values, units, axes, and legends against the source.

## SVG rendering and visual review

Call `svg.render` through `bionic_tool`. Arguments are alternating flag/value strings, not a shell command. `--source-path` is required. Relative paths resolve from the working directory; absolute paths require read access.

```text
bionic_tool(name="svg.render", args=["--source-path", "diagram.svg"])
bionic_tool(name="svg.render", args=["--source-path", "diagram.svg", "--scale", "3"])
```

`--scale` is a positive number relative to the SVG’s intrinsic dimensions; it defaults to 2. Transparency is preserved. Input is limited to 50 MiB, and output to 8,192 pixels on either side. Reduce the scale if the output exceeds that limit.

## Output and visual review

Rendering returns a PNG in the session scratchpad without modifying the source. To display it to the user, call `attach_file` with its output path first. Use `deliver_file_to_user` to save scratchpad output into the workspace when needed.

Inspect every rendered diagram, chart, and graphic. Treat the initial layout as provisional: labels must fit without overlap or overflow, especially at right and bottom edges. Resize containers around labels, keep icon/text groups balanced with consistent gaps, and route connectors around unrelated content. Check arrowhead sizes. Revise and render again until the result looks intentional and polished. If visual inspection is unavailable, check dimensions and bounds mechanically and state what remains unverified.

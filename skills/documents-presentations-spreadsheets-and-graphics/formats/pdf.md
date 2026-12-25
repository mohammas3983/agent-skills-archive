# PDF

## Export Office documents to PDF

Use `office.convert --format pdf` for supported Office documents, spreadsheets, and presentations:

```text
bionic_tool(name="office.convert", args=["--source-path", "presentation.pptx", "--format", "pdf"])
```

Use the returned scratchpad `output_path` with `deliver_file_to_user` to save the PDF into the workspace when needed. Input is limited to 100 MiB. If the Office Document Processor is unavailable, do not keep retrying.

## Rendering and visual review

Call `pdf.render` through `bionic_tool`. Arguments are alternating flag/value strings, not a shell command. `--source-path` is required. Relative paths resolve from the working directory; absolute paths require read access.

```text
bionic_tool(name="pdf.render", args=["--source-path", "report.pdf", "--quality", "low"])
bionic_tool(name="pdf.render", args=["--source-path", "report.pdf", "--page-number", "1", "--page-number", "3", "--quality", "high"])
```

Omit `--page-number` for a labeled overview of the first 20 pages; the result reports the total page count and whether the overview was truncated. Repeat `--page-number` to render up to eight distinct, 1-based pages as separate images in the requested order. `--quality` is optional: `low` for layout checks, `medium` (default) for normal inspection, and `high` for small text.

Quality controls resolution, not PNG compression. Selected pages target a longest edge of 800 / 1,500 / 2,000 pixels, respectively, with a 4× PDF-scale cap. Overviews use thumbnails at every quality, so select individual pages to inspect text. Pages have a white background. Input is limited to 200 MiB, and selected-page output is limited to 32 Mi-pixels per call. Password-protected PDFs are unsupported. Rendering requires a vision-capable model.

Rendering returns PNGs in the session scratchpad without modifying the source. To display an image to the user, call `attach_file` with its output path first. Use `deliver_file_to_user` to save scratchpad output into the workspace when needed.

Render, inspect, revise, and render again. Start with an overview or low resolution to check layout, then inspect selected pages for detail. Check page breaks, clipping, margins, overlaps, blank pages, inconsistent spacing, and content crossing page bounds. If visual inspection is unavailable, check structure and dimensions mechanically and state what remains unverified.

# Spreadsheets

Keep new spreadsheets simple. Double-check data before and after exporting or overwriting files; verify formulas, totals, and number formats as well as source values.

## Edit other spreadsheet formats

Use XLSX directly in `run_python`; `openpyxl` also supports XLTX. CSV needs no Office conversion. For FODS, ODS, OTS, XLS, XLSB, or XLT, convert to XLSX first:

```text
bionic_tool(name="office.convert", args=["--source-path", "budget.ods"])
```

Without `--format`, spreadsheet conversion produces XLSX. Stage the returned `output_path` under `/inputs/` in `run_python` and edit it with `openpyxl`. Python spreadsheet libraries do not calculate formulas.

To convert an edited XLSX to FODS, ODS, OTS, XLS, XLT, or XLTX, add `--format` with the output extension:

```text
bionic_tool(name="office.convert", args=["--source-path", "budget-edited.xlsx", "--format", "ods"])
```

XLSB is input-only. Other formats must go through XLSX: ODS → XLS requires ODS → XLSX → XLS, for example.

Conversion leaves the original untouched and writes a new scratchpad file. It may lose formatting, macros, signatures, or unsupported features. Tell the user about the conversion and any losses you identify; do not promise a lossless round trip. Input and output are limited to 100 MiB each; Python inputs share a 100 MiB total budget. If the Office Document Processor is unavailable, do not keep retrying.

## Editing XLSX workbooks

Inspect the workbook before editing it. openpyxl shows either a cell's formula or the value last saved in the file, depending on `data_only`, so open the workbook both ways to see formulas next to their values. Use `read_only=True` for large workbooks. Save what you inspect to text files under `/outputs` once, then read and search those files with `read_file_lines` and `search_file_line` instead of reloading the workbook. Save them again after editing.

Edit with openpyxl and save a new file under `/outputs`. openpyxl doesn't compute formulas, so their values stay empty until the workbook is recalculated. Recalculate a workbook by passing its scratchpad or workspace path:

```text
bionic_tool(name="office.recalculate", args=["--source-path", "/path/to/model-edited.xlsx"])
```

The recalculated copy is saved in the scratchpad; the source is unchanged. LibreOffice computes the values and rewrites the whole workbook, so use the copy to check values and deliver it only if the user asks. A few functions can compute differently than in Excel. If the workbook uses iterative calculation, recalculation turns it off so every formula updates; formulas in circular references then show errors.

Use openpyxl to check edited values and formulas against the original. To check computed values too, recalculate both files and inspect their saved values with `data_only=True`, including new errors and downstream changes. Fix what shouldn't have changed and check again. If recalculation is unavailable, say which values remain unchecked.

## Validation and visual review

Office commands support FODS, ODS, OTS, XLS, XLSB, XLSX, XLT, and XLTX files, but not CSV. They require a compatible Office Document Processor. If it is unavailable, do not retry; use another review method and state what remains unverified.

Call these commands through `bionic_tool`. Arguments are alternating flag/value strings, not a shell command. `--source-path` is required. Relative paths resolve from the working directory; absolute paths require read access.

Validate the workbook:

```text
bionic_tool(name="office.validate", args=["--source-path", "workbook.xlsx"])
```

Validation accepts only `--source-path`, with a 200 MiB input limit. A `valid` result means the processor opened the file cleanly, not that its formulas, values, or layout are correct. For `invalid`, inspect or repair the file and validate again. A tool error means validation did not complete. Validation does not require vision.

Render an overview or selected print pages:

```text
bionic_tool(name="office.render", args=["--source-path", "workbook.xlsx"])
bionic_tool(name="office.render", args=["--source-path", "workbook.xlsx", "--page-number", "2", "--quality", "high"])
```

Rendering converts the workbook to PDF and returns PNGs in the session scratchpad without modifying the source. Page numbers refer to converted print pages, not worksheets. Omit `--page-number` for a labeled overview of the first 20 pages. Repeat it to render up to eight distinct, 1-based pages in the requested order. `--quality` is optional: `low` for layout, `medium` (default) for normal inspection, and `high` for small text. Selected pages target a longest edge of 800 / 1,500 / 2,000 pixels, respectively, with a 4× PDF-scale cap. Overviews use thumbnails at every quality, so select individual pages to inspect text. Input is limited to 200 MiB, and selected-page output is limited to 32 Mi-pixels per call.

Quality changes image resolution; it does not fix font substitutions or conversion layout differences. Rendering requires a vision-capable model. Check for clipped rows or columns, poor page breaks, unreadable values, inconsistent formatting, and other visual issues. Rendering supplements but does not replace checking formulas and source values. Revise and render again until the workbook is polished. If visual inspection is unavailable, check structure and dimensions mechanically and state what remains unverified.

To display a rendered image to the user, call `attach_file` with its output path first. Use `deliver_file_to_user` to save scratchpad output into the workspace when needed.

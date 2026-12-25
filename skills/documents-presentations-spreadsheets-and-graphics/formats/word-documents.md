# Word and text documents

## Edit other document formats

Use existing DOCX files directly in `run_python`. For DOC, DOTX, FODT, ODT, OTT, or RTF, convert to DOCX first:

```text
bionic_tool(name="office.convert", args=["--source-path", "report.odt"])
```

Without `--format`, document conversion produces DOCX. Stage the returned `output_path` under `/inputs/` in `run_python`, then use `python-docx` or Paperworks.

To convert an edited DOCX to DOC, DOTX, FODT, ODT, OTT, or RTF, add `--format` with the output extension:

```text
bionic_tool(name="office.convert", args=["--source-path", "report-edited.docx", "--format", "odt"])
```

Other formats must go through DOCX: ODT → RTF requires ODT → DOCX → RTF, for example.

Conversion leaves the original untouched and writes a new scratchpad file. It may lose formatting, macros, signatures, or unsupported features. Tell the user about the conversion and any losses you identify; do not promise a lossless round trip. Input and output are limited to 100 MiB each; Python inputs share a 100 MiB total budget. If the Office Document Processor is unavailable, do not keep retrying.

## Check the result

Use `bionic_tool` for Office checks. Pass alternating flag/value strings in `args`; `--source-path` is required. These commands support DOC, DOCX, DOTX, FODT, ODT, OTT, and RTF when a compatible Office Document Processor is available.

```text
bionic_tool(name="office.validate", args=["--source-path", "report.docx"])
bionic_tool(name="office.render", args=["--source-path", "report.docx"])
bionic_tool(name="office.render", args=["--source-path", "report.docx", "--page-number", "2", "--quality", "high"])
```

Validation confirms that the file opens, **not** that it looks right. Rendering returns preview images in the scratchpad without changing the document. Without a page number, it shows the first 20 pages; specify a 1-based page number to inspect text and layout. Use `attach_file` before showing an image to the user. If Office tools or visual inspection are unavailable, use another check and say what you could not verify. Do not keep retrying an unavailable processor.

## Comments and tracked changes in existing DOCX files

For main-body edits, use Paperworks in `run_python`. It writes a **new** document, leaving the source untouched. Keep edits focused and comments brief. New comments, replies, and tracked changes default to author **Bionic**; set the spec's top-level `"author"` to override it. Existing authors are preserved.

1. Stage the source: `stage_files=[{"source_path": "contract.docx", "sandbox_path": "/inputs/contract.docx"}]`.
2. If the user asks to change a header, footer, footnote, or text box, **skip Paperworks**. Inspect and edit the relevant DOCX XML directly with `run_python`, writing a new DOCX under `/outputs`. For main-body edits, use `read_review_state("/inputs/contract.docx")` from `paperworks.docx_redline` to inspect existing comments or changes. Check `not_covered` and tell the user about anything you could not review.
3. For main-body edits, describe changes in an `operations` list and call `redline_docx`:

```python
from paperworks.docx_redline import redline_docx

spec = {"operations": [
    {"type": "add_comment", "target": {"exact": "thirty days"}, "text": "Confirm this period."},
]}
print(redline_docx("/inputs/contract.docx", spec, "/outputs"))
```

4. When using Paperworks, check the **returned dictionary's** `status`. On success, `file_name` names the DOCX in the run's `outputs`. On error, fix the spec and try again; ambiguous quotes provide `candidates` with `range_id` values. After either editing method, validate and preview the new file, then save it with `deliver_file_to_user`.

For a text target, quote it exactly in `{"exact": "..."}`; add `prefix` and `suffix` if it appears more than once. `read_review_state` returns `body_text`, `comments`, `revisions`, and `not_covered`. Its comments have IDs for replies or resolution; readable comments and revisions have `range_id` values for precise targets. By default, quotes match the **current** text (existing insertions included, deletions excluded). Use `"view": "original"` to match deleted text.

- `tracked_insert` needs `text` and `position` (`before` or `after`); `tracked_replace` needs `text`; `tracked_delete` needs no text. All three target a quote or `range_id`.
- `reply_comment` needs `text` and `{"comment": "<id>"}` as its target. `resolve_comment` needs only that target and resolves the thread.
- `accept_revision` and `reject_revision` target a revision's `range_id`. Run them in a separate call from other operation types. They settle the **whole** revision, even if the target covers only part of it.
- An inserted `\n` is a line break. Set `"paragraph_breaks": true` on an insert or replace to create new paragraphs instead. Paragraph breaks in quotes are also `\n`; deleting one merges its paragraphs.

For edits Paperworks cannot handle (for example, edits across tables or overlapping pending changes), edit OOXML directly with a namespace-aware parser rather than abandoning the request. Preserve relationships, comments, and unrelated markup. In a tracked deletion use `w:delText`, not `w:t`. Omit dates on new comments and revisions unless the user asks for them.

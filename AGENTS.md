# Agent Instructions for Yusaku's Research Article Template

These instructions apply to all work in this template. The user's latest explicit instruction takes precedence over this file. Preserve existing behavior unless the user asks to change it.

## Project Purpose

This repository is Yusaku Horiuchi's reusable LaTeX template for research articles. Keep it generic, readable, easy to adapt, and compatible with both local `latexmk` compilation and Overleaf.

## Confirmed Defaults

- Compile `main.tex` with `latexmk main.tex`.
- Keep the title page, main sections, references, and supplementary materials in their existing modular files.
- Preserve the manuscript's current citation and bibliography configuration unless the user explicitly requests a change.
- Generate the word count automatically with TeXcount through `latexmkrc`.
- Use pdfLaTeX for the supplied automatic word-count workflow because `latexmkrc` attaches TeXcount to the `$pdflatex` rule. On Overleaf, confirm **Menu → Settings → Compiler → pdfLaTeX**. If an existing project must retain LuaLaTeX or XeLaTeX, add the equivalent TeXcount hook to that compiler's `latexmkrc` rule instead of silently switching engines.
- Exclude the title page, references, and appendix from the reported word count using the existing `%TC:ignore` blocks in `main.tex`.
- Use a separate appendix bibliography through the existing `multibib` configuration.
- Keep supplementary materials single-spaced, including appendix footnotes.
- Use the `appendix` and `minitoc` packages for the supplementary-materials table of contents.
- Format the supplementary-materials opening page with a centered title and manuscript title, followed by the native `\parttoc` “Table of Contents” layout.
- Use appendix page labels `A1`, `A2`, and so forth.
- Number appendix sections alphabetically. Number tables and figures within appendix sections, such as Table A.1 and Figure B.1.
- Preserve the appendix-only table of contents hierarchy: sections appear as A, B, and so forth; subsections appear as A.1, A.2, and so forth with dotted leaders and page numbers.

## Required style guide

Before creating, editing, restructuring or reviewing a manuscript, read the complete [Preferred LaTeX Style Guide](APPLY_GUIDE.md). Maintain detailed style rules there. Add only explicitly confirmed preferences. Preserve journal requirements and flag unresolved conflicts.

Identify the task scope using Section 2. Audit without editing when asked for a review only. For a local edit, change only affected lines and dependencies. For tracked edits use Overleaf Reviewing, preserve unresolved comments and verify the visible change history. Never accept or reject collaborators' edits without permission.

For new floats and full conversions, follow Sections 7–9. Match compiled numbers exactly, including appendix capitals and periods. In prose attach the first input to the reference before punctuation. For a heading-first appendix item use an `app:` label, `[H]` and `\noindent` before the explanation. Check generators before renumbering.

## Editing Rules

- Make focused changes and preserve unrelated user edits.
- Prefer modifying the relevant modular file rather than placing extensive content directly in `main.tex`.
- Do not replace bibliography packages, citation styles, or appendix infrastructure without explicit approval.
- Do not rename citation keys broadly or remove nonduplicate bibliography entries unless the user asks.
- Keep generated LaTeX auxiliary files out of version control according to `.gitignore`.
- Do not commit, push, publish, or synchronize changes unless the user explicitly requests it.
- Treat displayed equations as grammatical parts of their surrounding sentences and punctuate them accordingly. Give every equation referenced later an `eq:` label and cite it as `Equation~\eqref{eq:name}`.

## Verification

After substantive LaTeX changes:

1. Run `latexmk main.tex`.
2. Run `python3 scripts/check_latex_style.py` locally when available. Confirm that there are no LaTeX errors, undefined citations or references, duplicate labels, overfull boxes, or unintended bibliography warnings.
3. Inspect the resulting `main.pdf` visually when layout may have changed.
4. For appendix changes, verify the supplementary-materials title page, appendix table of contents, page numbering, section numbering, and appendix bibliography.
5. Confirm that `wordcount.tex` is regenerated and still excludes the title page, references, and appendix.

Use Sections 17–18 to verify and report the PDF path, changes, tests, exceptions and unverified items. Test both blind settings for template-wide changes.

## Project History

For substantive work, create or append to:

```text
project_history/Yusaku_Horiuchi/YYYY-MM-DD by Codex.md
```

Use the local date and time in `America/New_York`. Record the user request, model/runtime metadata, inputs inspected, files changed, commands run, outputs produced, verification results, and unresolved questions. Append rather than overwrite earlier entries from the same day.

# Yusaku Horiuchi’s Preferred LaTeX Style Guide for Research Articles

[Start or revise](#2-starting-or-revising-an-article) · [Source style](#4-readable-latex-source) · [Float files](#7-figure-and-table-files) · [Main text](#8-main-text-float-placement) · [Appendix](#9-online-appendix) · [Review](#16-overleaf-and-collaboration) · [Checklist](#17-compilation-and-final-verification)

## 1. Purpose and scope

Apply these preferences to research articles, online appendices and their source files. The user's latest instructions and the target journal's current requirements take priority. Flag conflicts before making incompatible changes. Keep working project conventions wherever compatible.

- Keep LaTeX source files clean, readable, consistent, and easy for human collaborators to edit.
- Prefer simple, standard LaTeX commands.
- Avoid unnecessary formatting commands, complicated workarounds, and excessive manual adjustments.
- Preserve the substantive content of the manuscript when the requested task concerns formatting.
- Make the smallest changes necessary to accomplish the requested task.
- Consider both the readability of the LaTeX source and the appearance of the compiled PDF.
- Always inspect the compiled PDF after making formatting changes.
- Do not assume that successful compilation guarantees satisfactory formatting.

## 2. Starting or revising an article

**New article.** Start from the [reference template](https://yhoriuchi.github.io/latex-research-article-template/). Compile the unmodified example, replace its metadata and illustrative content, then apply the full guide. Use the modules as working examples.

**Existing article.** Identify the latest version, root file, compiler, class, custom commands, bibliography, float generators, dependencies, review mode and journal rules. Establish a baseline build when possible. Preserve working infrastructure. For a full conversion, inventory references before renaming, migrate in stages and compare the source and rendered output with the baseline.

**Local edit.** Limit changes to the requested passage and its dependencies. Do not renumber unrelated floats, restructure the argument or reformat an entire file for a small correction. In an audit, report findings without editing. Do not commit, push, publish or initiate synchronization without explicit permission.

## 3. Project and file organization

Modularize the manuscript into separate files and folders.

A typical project structure is:

```text
project/
├── main.tex
├── preamble.tex
├── titlepage.tex
├── sections/
│   ├── 01-introduction.tex
│   ├── 02-theory.tex
│   ├── 03-design.tex
│   ├── 04-results.tex
│   └── 05-conclusion.tex
├── appendix/
├── figures/
├── tables/
├── bibfiles/
├── R/
├── presentation/
│   ├── figures/
│   └── images/
├── submission/
│   └── 01_JournalName/
├── codex/
└── archive/
```

Create optional directories only as needed. Keep AI-use records in the established project history. Archive materials only within authorized reorganization work.

### 3.1 Main manuscript

- Keep `main.tex` short and easy to understand.
- Place package declarations, reusable commands, and general formatting settings in `preamble.tex`.
- Place title-page information in `titlepage.tex`.
- Store each major manuscript section in a separate `.tex` file.
- Use meaningful filenames that reflect the order and content of the sections.
- Store appendix source files in the `appendix/` folder.
- Store bibliography files and associated bibliography styles in `bibfiles/`.

### 3.2 Active files and archived files

- Keep only actively used files in the relevant manuscript folders.
- Move obsolete and unused files into a clearly organized `archive/` folder at the project root.
- Preserve meaningful subfolder structures within `archive/`.
- Do not permanently delete research materials simply because they are no longer used in the current manuscript.
- Check dependencies before moving or renaming files.
- Update all affected references after moving or renaming files.
- Avoid leaving unnecessary LaTeX compilation artifacts in the project root.

### 3.3 Presentation materials

- Keep presentation-specific materials separate from manuscript materials.
- Store presentation-only figures in `presentation/figures/`.
- Store presentation-only images in `presentation/images/`.
- Do not leave presentation-only files in the manuscript's `figures/` folder.
- Verify that presentation files still compile after reorganizing their dependencies.

### 3.4 Submission materials

Organize submission materials by journal and submission sequence.

For example:

```text
submission/
├── 01_ISQ/
├── 02_JournalName/
└── 03_JournalName/
```

- Keep the current submission folder limited to files needed for that submission.
- Keep intermediate revisions, diagnostic files, temporary exports, and AI-generated working materials outside the submission folder.
- Organize Codex-related working materials under `codex/`, subject to the project's established AI-use recording conventions.
- Preserve previous submissions and editorial correspondence in appropriately labeled locations.

## 4. Readable LaTeX source

### 4.1 Place structural commands on separate lines

Avoid placing multiple structural LaTeX commands on the same line whenever possible.

This is particularly important for environment declarations, section headings, labels, and formatting commands.

Avoid:

```latex
\begin{table}[!t]\centering\begin{threeparttable}
```

Use:

```latex
\begin{table}[!t]
\centering
\begin{threeparttable}
```

Avoid:

```latex
\end{tablenotes}\end{threeparttable}\end{table}%
```

Use:

```latex
\end{tablenotes}
\end{threeparttable}
\end{table}%
```

Avoid:

```latex
\bottomrule\end{tabularx}
```

Use:

```latex
\bottomrule
\end{tabularx}
```

Avoid:

```latex
\begin{tablenotes}[flushleft]\footnotesize\item
```

Use:

```latex
\begin{tablenotes}[flushleft]
\footnotesize
\item
```

Apply the same principle to other environments and structural commands.

Inline commands that form part of a sentence, such as `\citep{}`, `\ref{}`, `\textit{}`, and `\footnote{}`, should remain within the sentence where appropriate.

The placement of `\input{}` for figures and tables in the main text is an intentional exception to the separate-line rule. See Section 8 below.

### 4.2 Use consistent indentation

Use indentation to make the structure of nested environments easy to identify.

For example:

```latex
\begin{table}[!t]
  \centering
  \begin{threeparttable}
    \caption{Descriptive Statistics}
    \label{tab:table1}
    \begin{tabularx}{\textwidth}{Xrr}
      \toprule
      Variable & Mean & SD \\
      \midrule
      ...
      \bottomrule
    \end{tabularx}
    \begin{tablenotes}[flushleft]
      \footnotesize
      \item \textit{Note:} ...
    \end{tablenotes}
  \end{threeparttable}
\end{table}%
```

Align each `\end{}` with its corresponding `\begin{}`.

Preserve the existing indentation style when it is already consistent and readable.

### 4.3 Separate paragraphs with blank lines

Use a single blank line to separate paragraphs in LaTeX source files.

Preferred:

```latex
The first paragraph ends here.

The second paragraph begins here.
```

Avoid:

```latex
The first paragraph ends here.\par The second paragraph begins here.
```

Also avoid:

```latex
The first paragraph ends here.\\
The second paragraph begins here.
```

- Do not use `\par` as a routine paragraph separator.
- Do not use `\\` to create ordinary prose paragraphs.
- Avoid unnecessary consecutive blank lines.
- Make paragraph boundaries visually identifiable in the source file.

### 4.4 Avoid unnecessary grouping commands

Avoid introducing `\begingroup` and `\endgroup` when an existing LaTeX environment already provides the appropriate local scope.

Place formatting commands inside the environment to which they apply.

Avoid:

```latex
\begingroup
\setstretch{1.0}
\small
\begin{table}[!t]
...
\end{table}
\endgroup
```

Prefer:

```latex
\begin{table}[!t]
\setstretch{1.0}
\small
...
\end{table}%
```

Use explicit grouping only when technically necessary and when a simpler environment-based solution is unavailable.

## 5. Sections and cross-references

### 5.1 Place headings and labels on separate lines

Always place section headings and their labels on separate lines.

Avoid:

```latex
\section{Research Design}\label{sec:research_design}
```

Use:

```latex
\section{Research Design}
\label{sec:research_design}

We conducted a survey experiment ...
```

Apply the same rule to subsections and subsubsections.

```latex
\subsection{Experimental Design}
\label{sec:experimental_design}

Participants were randomly assigned ...
```

### 5.2 Use exactly one blank line before section prose

- Do not insert a blank line between a section heading and its label.
- Insert exactly one blank line after the label and before the first paragraph.
- If a heading has no label, insert exactly one blank line after the heading.
- Do not place a section heading immediately after the final sentence of the preceding paragraph on the same source line.

Preferred:

```latex
The preceding paragraph ends here.

\subsection{Robustness Checks}
\label{sec:robustness}

We conducted several additional analyses ...
```

The purpose of this blank line is to make the beginning of the section's substantive content easy to identify in the source file.

This rule does not apply to figure and table labels.

### 5.3 Use one label per section

Give each numbered section, subsection and subsubsection exactly one label. Use `sec:` in the main text and `app:` in the appendix. Leave unnumbered headings unlabeled unless needed.

Avoid:

```latex
\section{Preregistration and Deviations}
\label{sec:preregistration}
\label{sec:taskmap}
```

Use:

```latex
\section{Preregistration and Deviations}
\label{sec:preregistration}
```

When consolidating multiple labels:

- Identify all references to the existing labels.
- Retain the most appropriate and informative label.
- Update all active references to the retained label.
- Verify that no unresolved or incorrect cross-references remain.
- Do not remove a label without checking how it is used elsewhere.

### 5.4 Use a logical section hierarchy

- Avoid creating a section with only one numbered subsection.
- For example, avoid having Section 3.1 when there is no Section 3.2.
- Consider integrating a very short subsection into the surrounding discussion or moving supplementary information to a footnote.
- When a section contains multiple subsections, generally include a short introductory paragraph before the first subsection.
- Avoid unnecessary levels of subsection nesting.

Do not mechanically restructure substantive arguments when the task is limited to formatting. Flag substantive organizational issues for review when appropriate.

## 6. Typography and paragraphs

- Use `microtype` when compatible with the document class and compiler.
- Write the United States abbreviation as `U.S.\ ` within a sentence.
- Keep named elements with their numbers using a nonbreaking space: `Figure~\ref{}`, `Table~\ref{}`, `Section~\ref{}`, `Appendix~\ref{}`, and `Equation~\eqref{}`.
- Use `12--18` for numeric ranges, `word---word` for an em dash, LaTeX opening and closing quotation marks, and math mode for mathematical minus signs.
- Use `\emph{}` for semantic emphasis. Reserve `\textit{}` for titles or terms that specifically require italics. Avoid decorative underlining and boldface in ordinary prose.
- Avoid manual layout commands such as `\\`, `\newline`, `\hspace`, and negative `\vspace` in ordinary prose unless a specific verified layout requires them.
- Treat displayed equations as grammatical parts of their sentences. Punctuate them, label every equation cited later with `eq:`, and refer to it as `Equation~\eqref{eq:name}`.

Use `~` for hard-coded numbers too, including `Table~1`, `Hypothesis~2` and `page~5`. The escaped `\~` is an accent. Avoid aggressive global widow and orphan penalties. Resolve conspicuous breaks locally and check adjacent pages.

Use an explicit control space (`\ `) after a period that occurs within a sentence when appropriate, particularly after abbreviations.

Preferred:

```latex
U.S.\ foreign policy
```

```latex
U.S.\ military assistance
```

```latex
U.S.\ involvement in international affairs
```

```latex
The U.S.\ government announced the policy.
```

Similarly, use appropriate spacing after other abbreviations when they occur within a sentence.

```latex
e.g.\ the following examples
```

```latex
Dr.\ Smith
```

The goal is to maintain normal interword spacing and avoid unintended sentence-ending spacing.

- Distinguish abbreviations within sentences from abbreviations at the end of sentences.
- Do not mechanically insert a control space after every period.
- Do not insert unnecessary control spaces before punctuation.
- Do not modify periods inside URLs, filenames, citation keys, mathematical expressions, or LaTeX commands.
- Check the compiled PDF for unintended spacing.

## 7. Figure and table files

The template demonstrates these rules in a fictional bus-service survey. Follow Figure 1 and Table 1 through the research design, Table 2 through the results, then Table A.1 and Figure B.1 through the appendix. Other numbers below illustrate how the same rules extend to larger projects.

### 7.1 Use separate source files

Begin each file immediately with `\begin{figure}` or `\begin{table}`, without preceding comments or whitespace. Store each figure and table in its own `.tex` file.

For example:

```text
figures/
├── figure1.tex
├── figure1.pdf
├── figure2.tex
├── figure2.pdf
├── figureB.1.tex
└── figureB.1.pdf

tables/
├── table1.tex
├── table2.tex
├── tableC.1.tex
├── tableC.2.tex
└── tableD.1.tex
```

A figure's `.tex` file should contain its LaTeX environment, graphical inclusion command, caption, label, and any associated notes or required alternative text.

A table's `.tex` file should contain its complete table environment, including the caption, label, table body, and notes.

### 7.2 Match filenames to published figure and table numbers

Use the figure or table number in the compiled manuscript as the filename.

The filenames, corresponding graphical files, and reference labels must be consistent.

| Published item | LaTeX source file | Graphical file | Label |
|---|---|---|---|
| Figure 1 | `figure1.tex` | `figure1.pdf` | `fig:figure1` |
| Figure 2 | `figure2.tex` | `figure2.pdf` | `fig:figure2` |
| Figure B.1 | `figureB.1.tex` | `figureB.1.pdf` | `fig:figureB.1` |
| Table 1 | `table1.tex` | — | `tab:table1` |
| Table 2 | `table2.tex` | — | `tab:table2` |
| Table C.1 | `tableC.1.tex` | — | `tab:tableC.1` |
| Table D.1 | `tableD.1.tex` | — | `tab:tableD.1` |

Avoid descriptive working filenames such as:

```text
comparison_final.pdf
comparison_revised_v3.pdf
main_results_corrected.tex
results_new_final.tex
```

Such names may be appropriate for intermediate analysis outputs, but they should not be used as the final manuscript-facing filenames.

When figure or table numbering changes:

- Rename the relevant `.tex` files.
- Rename the corresponding graphical files.
- Update the labels.
- Update all `\ref{}`, `\input{}`, and `\includegraphics{}` commands.
- Check any scripts that generate or copy the manuscript-facing files.
- Verify that the compiled numbering matches the filenames.

### 7.3 Place captions and labels on separate lines

Always place the label on a separate line immediately after the numbered caption.

```latex
\caption{Estimated Policy Preferences}
\label{fig:figure1}
```

```latex
\caption{Summary Statistics}
\label{tab:table1}
```

Do not insert a blank line immediately after a figure or table label.

For example:

```latex
\caption{Summary Statistics}
\label{tab:table1}
\begin{tabularx}{\textwidth}{Xrr}
```

The blank-line convention for section headings and section labels is intended to improve the readability of prose. It is unnecessary inside figure and table environments.

Place the label immediately after the numbered caption, even when an unnumbered caption or alternative text follows.

### 7.4 End every figure and table source file with `%`

This is an important formatting requirement.

Every manuscript-facing figure and table `.tex` file must end with a percent sign (`%`) as its final character.

There must be no spaces, blank lines, or newline characters after the final percent sign.

For figures:

```latex
\end{figure}%
```

For tables:

```latex
\end{table}%
```

The final `%` prevents unwanted whitespace when a file is included within a sentence using `\input{}`.

This requirement is particularly important because figures and tables in the main manuscript are often included immediately after their first cross-reference.

Do not allow an editor, code formatter, or automated script to append a trailing newline to these files.

Verify the actual final character of each file programmatically when possible. A visual inspection of the editor alone may not reveal a trailing newline.

If a script generates a figure or table source file, ensure that the script also respects this requirement.

## 8. Main-text float placement

### 8.1 Insert each figure or table at its first reference

In the main manuscript, place the `\input{}` command immediately after the first `\ref{}` that refers to the figure or table.

Preferred:

```latex
The workflow is shown in Figure~\ref{fig:figure1}\input{figures/figure1.tex}.
```

```latex
Table~\ref{tab:table1}\input{tables/table1.tex} summarizes the sample.
```

```latex
The estimated difference is six percentage points (Table~\ref{tab:table2}\input{tables/table2.tex}).
```

Avoid:

```latex
The workflow is shown in Figure~\ref{fig:figure1}.

\input{figures/figure1.tex}
```

Also avoid:

```latex
The workflow is shown in Figure~\ref{fig:figure1} \input{figures/figure1.tex}.
```

Follow these rules:

- Do not insert a space between `\ref{}` and `\input{}`.
- Do not insert a line break between `\ref{}` and `\input{}`.
- Place punctuation after the `\input{}` command.
- Use a nonbreaking space (`~`) between the item name and the reference.
- Use forward slashes (`/`) in file paths.
- Include each figure or table exactly once.
- Use only `\ref{}` for subsequent references to the same figure or table.
- Ensure that figure and table numbering follows the order of their first substantive references.

The `.tex` extension may be omitted when this is consistent with the existing project convention.

### 8.2 Default figure placement

Use top placement as the default for figures.

```latex
\begin{figure}[!t]
```

A typical figure source file should look like this:

```latex
\begin{figure}[!t]
  \centering
  \includegraphics[width=\textwidth]{figures/figure1.pdf}
  \caption{Research Workflow}
  \label{fig:figure1}
\end{figure}%
```

Use a different placement option only when there is a clear layout-related reason or when I explicitly request it.

Adjust the figure width to achieve a readable and visually balanced result. Do not automatically use the full text width when a smaller figure would be more appropriate.

### 8.3 Default table placement

Generally prefer top placement for tables when appropriate.

```latex
\begin{table}[!t]
```

Allow LaTeX to determine the appropriate location whenever possible.

Other placement options, including `[!p]` for large tables that require a separate page, may be appropriate depending on the size and structure of the table.

### 8.4 Allow natural float placement in the main text

The main manuscript presents a continuous argument across sections.

It is acceptable for a figure or table to appear at the top of a page above a section or subsection heading when this results from natural LaTeX float placement and the relationship between the item and the surrounding discussion remains clear.

Avoid forcing every figure and table to appear at its exact source location in the main manuscript.

Do not use `[H]` as the default placement option for main-text figures and tables.

## 9. Online appendix

- Keep supplementary materials single-spaced, including appendix footnotes, unless journal requirements differ.
- When compatible with the project, use appendix page labels A1, A2, and so forth; alphabetical appendix sections; section-based float numbers such as A.1 and B.1; an appendix-only contents hierarchy; and a separate appendix bibliography.
- Preserve a working appendix system rather than replacing it mechanically. If the project does not already have one, prefer the `appendix` and `minitoc` approach demonstrated in the public template when compatible.

In the template, keep the centered supplementary title and article title above the native `\parttoc`. Use `\citetappendix` and `\citepappendix` with the separate `multibib` references. The heading-first exception below overrides Section 8.

The online appendix requires different treatment from the main manuscript.

Appendix sections are often relatively independent units. Each section should be easy to locate, identify, and read on its own.

### 9.1 Keep figures and tables within their respective appendix sections

- Ensure that the section or subsection heading appears before the figures and tables belonging to that section.
- Avoid placing an appendix figure or table above its own section heading.
- Avoid allowing a figure or table from one appendix section to appear within the next appendix section.
- Ensure that readers can easily identify which section a figure or table belongs to.
- Keep section headings, associated figures or tables, and explanatory paragraphs together whenever feasible.

These considerations may take precedence over the main-text convention of placing `\input{}` immediately after the first `\ref{}`.

### 9.2 One-page appendix sections and subsections

When an appendix section or subsection consists primarily of a figure or table and its explanation, particularly when the entire section fits on one page, use the following order:

1. Section or subsection heading.
2. Section or subsection label.
3. One blank line.
4. The `\input{}` command for the figure or table.
5. One blank line.
6. `\noindent`.
7. The explanatory paragraph.

For example:

```latex
\subsection{Within-Party Comparisons}
\label{app:within_party}

\input{tables/tableC.5.tex}

\noindent
Table~\ref{tab:tableC.5} compares the estimated probabilities
across political parties.
```

In the corresponding table source file, use:

```latex
\begin{table}[H]
  \centering
  ...
\end{table}%
```

Similarly, for a figure-centered appendix section:

```latex
\section{Additional Results}
\label{app:additional_results}

\input{figures/figureC.1.tex}

\noindent
Figure~\ref{fig:figureC.1} presents the results of the
additional analysis.
```

In this specific case, use:

```latex
\begin{figure}[H]
  \centering
  ...
\end{figure}%
```

The `[H]` placement option requires the `float` package.

```latex
\usepackage{float}
```

Use `[H]` when the figure or table must appear immediately below its section heading.

### 9.3 Appendix sections that extend beyond one page

Even when an appendix section extends beyond one page, avoid placing its main figure or table above the section heading.

If the section begins by presenting a figure or table, use the same heading-first structure.

For example:

```latex
\section{Conjoint Design}
\label{app:conjointanalysis}

\input{tables/tableD.1.tex}

\noindent
Table~\ref{tab:tableD.1} presents the original wording
of the experimental attributes and levels.
```

Use `[H]` in the corresponding figure or table source file when necessary to preserve this ordering.

Additional explanatory paragraphs may continue naturally onto the following pages.

### 9.4 Figures within longer appendix discussions

When an appendix figure is embedded in a longer substantive discussion and does not need to appear immediately below the section heading, retain the general default of top placement.

```latex
\begin{figure}[!t]
```

For example, a figure introduced in the middle of a longer survey-design appendix may appear at the top of the following page.

Verify that the figure remains within the appropriate appendix section.

### 9.5 Order of appendix sections

Arrange appendix sections according to the order in which they are first substantively referenced in the main manuscript, unless the journal requires a different organization.

After reorganizing appendix sections:

- Check appendix letters and section numbers.
- Update figure and table numbers.
- Update filenames and labels.
- Update all cross-references.
- Verify the final order in the compiled PDF.

## 10. Page layout and spacing

### 10.1 Page breaks

Minimize the use of manual page breaks and float-control commands.

Avoid unnecessary uses of:

```latex
\newpage
```

```latex
\clearpage
```

```latex
\FloatBarrier
```

Do not add these commands simply to obtain a temporarily convenient layout.

Manual page breaks often become inappropriate when collaborators revise the manuscript.

Before introducing a manual page break:

1. Check the location of the relevant `\input{}` command.
2. Check the float placement specification.
3. Check the dimensions of the figure or table.
4. Check the surrounding paragraph structure.
5. Check for unnecessary vertical spacing.
6. Consider whether natural LaTeX float placement can resolve the problem.

Retain manual page breaks or float barriers only when they serve an identifiable purpose.

Examples include:

- Separating the title page from the main manuscript.
- Separating the online appendix from the main manuscript.
- Resetting page numbering at an appropriate document boundary.
- Preventing appendix tables from appearing in the wrong section.
- Avoiding a substantive layout problem that cannot be resolved through simpler adjustments.
- Meeting an explicit journal requirement.

When an existing page-break command appears unnecessary, remove it in a test compilation and inspect the result before deciding whether to retain it.

Do not replace one unnecessary page-break command with another.

### 10.2 Preserve consistent manuscript spacing

The main manuscript should maintain consistent line spacing throughout, subject to journal requirements.

Pay particular attention to:

- Paragraphs immediately preceding figures and tables.
- Paragraphs immediately following figures and tables.
- Opening paragraphs of sections and subsections.
- Transitions between the main manuscript and the appendix.
- Footnotes, captions, and table notes.

Formatting commands inside a figure or table must not inadvertently change the spacing of the surrounding prose.

### 10.3 Keep figure and table formatting local

Place figure-specific and table-specific formatting commands inside the relevant environment.

For example:

```latex
\begin{table}[!t]
  \centering
  \setstretch{1.0}
  \small
  \renewcommand{\arraystretch}{1.05}
  ...
\end{table}%
```

Avoid placing a spacing command before the environment when it can affect the surrounding paragraph.

Be particularly careful when a figure or table is included through an inline `\input{}` command.

Do not rely on manually restoring a presumed global spacing value when local scoping can achieve the same result.

The appendix may use different line spacing from the main manuscript. A figure or table should respect the surrounding document context after its environment ends.

## 11. Figure design

Prefer vector PDF. Start with `width=\textwidth` and adjust for aspect ratio and legibility. At final size, aim for text close to or slightly smaller than manuscript text. Put a short caption below the graphic. Keep titles and methodological subtitles out of the graphic. Use direct labels in place of a legend where clearer. Put coding and uncertainty details in notes.

### 11.1 Use boldface sparingly

- Avoid excessive boldface in figures.
- Use font weight to communicate a meaningful visual hierarchy.
- Do not automatically bold every axis label, category label, panel label, or numerical estimate.
- Keep the visual presentation clean and professional.

### 11.2 Make figures self-contained

A reader should be able to understand the main comparison in a figure without repeatedly consulting the surrounding text.

Check whether:

- The quantity being estimated is clearly identified.
- The direction of each comparison is unambiguous.
- The relevant population or subgroup is identified.
- The meaning of categories such as Low, Middle, and High is explicit.
- The reference category or comparison alternative is clear.
- The meaning of points, lines, intervals, colors, and symbols is explained.
- The units of measurement are clear.
- The confidence level or other measure of uncertainty is identified.

For probability estimates, explicitly identify whose or which alternative's probability is being reported.

Avoid ambiguous labels such as:

```text
Candidate A vs. Candidate B
```

when the reader needs to know which candidate's selection probability is shown.

Prefer a label such as:

```text
Probability of choosing Candidate A over Candidate B
```

### 11.3 Apply consistent labeling conventions

When several policy areas, treatments, candidates, or experimental attributes are compared, use a consistent level of descriptive detail across them.

Avoid providing detailed descriptions for only one comparison while leaving otherwise comparable items unexplained, unless there is a substantive reason for doing so.

Use consistent ordering of candidates, parties, treatment conditions, and other categories throughout the manuscript whenever appropriate.

Choose an ordering that has a clear substantive interpretation, such as vote share, chronological order, or the underlying measurement scale.

### 11.4 Maintain consistent visual spacing

Ensure that the spacing between groups of labels is visually consistent.

For example, when presenting conjoint attributes and their levels:

- Allow sufficient space between the final level of one attribute and the heading of the next attribute.
- Account for labels that wrap onto two or more lines.
- Maintain approximately the same visible gap above each attribute heading, regardless of how many lines the preceding level occupies.
- Check the final rendered figure at its actual publication size.

Do not assume that equal distances between plotting coordinates produce equal visible spacing when labels have different heights.

### 11.5 Alternative text

Include alternative text (alt text) only when required by the target journal or when I explicitly request it.

When alternative text is required:

- Follow the journal's current instructions.
- Use a consistent format across all figures.
- Describe the relevant information conveyed by the figure.
- Explain the main patterns and comparisons in accessible language.
- Avoid unnecessary repetition of the caption.
- Check that the placement and presentation of alternative text comply with the journal's submission requirements.

Do not automatically add visible alternative-text paragraphs to a manuscript when the journal does not require them.

## 12. Table design

For regression tables put robust standard errors in parentheses on the row below estimates when appropriate to the analysis. Preserve the actual estimator and uncertainty measure. Include useful fit statistics and sample sizes. Prefer `\num{}` when `siunitx` is loaded and `@{\extracolsep{\fill}}` where helpful. Check grayscale readability. Do not carry over project-specific colors or hypothesis labels by default.

### 12.1 General table formatting

For newly created publication tables, use the following conventions when compatible with the manuscript and journal requirements:

- Use `threeparttable` when appropriate.
- Use `tabularx` when it helps control the table width.
- Generally use the available text width.
- Use `booktabs` for horizontal rules.
- Avoid vertical rules.
- Place the table caption above the table.
- Place the table label immediately after the caption.
- Place table notes below the table.
- Prefer flush-left table notes.
- Use consistent numerical precision.
- Clearly identify estimates, standard errors, confidence intervals, and sample sizes.

A typical structure is:

```latex
\begin{table}[!t]
  \centering
  \renewcommand{\baselinestretch}{1.25}
  \begin{threeparttable}
    \caption{Estimated Policy Preferences}
    \label{tab:table1}
    \begin{tabularx}{\textwidth}{Xrr}
      \toprule
      Policy & Estimate & 95\% CI \\
      \midrule
      Policy A & 0.54 & [0.50, 0.58] \\
      Policy B & 0.46 & [0.42, 0.50] \\
      \bottomrule
    \end{tabularx}
    \begin{tablenotes}[flushleft]
      \footnotesize
      \item \textit{Note:} Entries are estimated probabilities.
      Standard errors are clustered by respondent.
    \end{tablenotes}
  \end{threeparttable}
\end{table}%
```

The example illustrates the preferred structure. Adapt individual formatting settings to the actual table.

### 12.2 Vertical spacing within tables

Use sufficient vertical spacing to distinguish conceptually different groups of rows.

Pay particular attention to:

- The space above each attribute heading.
- The space between different comparisons.
- The space between coefficient blocks.
- The space between estimates and summary statistics.
- The space between the final row and the bottom horizontal rule.
- The space between the table body and the table notes.

When appropriate, use modest spacing adjustments such as:

```latex
\noalign{\vskip 6pt}
```

or:

```latex
\addlinespace
```

Choose the amount of spacing based on the rendered result.

When an entry wraps onto multiple lines, adjust the spacing so that the next heading or comparison is not crowded.

Apply the same principles to appendix tables.

### 12.3 Table notes

Table notes should contain the information needed to interpret the table.

When relevant, include:

- Definitions of variables and abbreviations.
- Coding conventions.
- Reference categories.
- Units of measurement.
- The meaning of estimates and uncertainty intervals.
- Sample restrictions.
- Clustering of standard errors.
- Statistical significance conventions.

Keep table notes concise.

Move lengthy methodological explanations, translation details, or supplementary documentation to an appropriate appendix section when doing so improves readability.

## 13. Citations, footnotes and bibliography

- Preserve the project's citation and bibliography configuration unless the user or target journal requires a change.
- Preserve citation keys and nonduplicate bibliography entries unless explicitly asked to change them.
- For possessive author-year constructions, use a project helper equivalent to `\cites{key}` when available instead of writing `\citet{key}'s`.
- Keep `cleveref` disabled unless the project already depends on it or the user explicitly prefers it; use explicit reference wording by default.

### 13.1 Footnote placement

- Avoid unnecessary footnotes attached to the manuscript title.
- Place substantive footnotes at the end of the relevant sentence whenever possible.
- Place the footnote marker after the sentence-ending punctuation.
- Avoid interrupting a sentence with a footnote unless the footnote applies specifically to a word or phrase and sentence-final placement would be misleading.

Preferred:

```latex
We preregistered the study before collecting data.\footnote{An
anonymized version of the preregistration is available at
this \href{URL}{link}.}
```

Avoid unnecessary spaces between the punctuation and the footnote marker.

### 13.2 Citations to websites and online materials

Avoid embedding external hyperlinks directly in ordinary substantive words or phrases in the manuscript.

For example, avoid:

```latex
The claim was \href{URL}{falsely attributed} to the official.
```

When citing a published fact-checking article, government report, research report, news article, or similar source, create an appropriate BibTeX entry and use the manuscript's standard citation commands.

For example:

```latex
The claim was falsely attributed to the
official~\citep{factcheck2022}.
```

When a footnote is more appropriate, place it at the end of the relevant sentence and cite the source there.

Direct hyperlinks may be appropriate for materials such as:

- An anonymized preregistration.
- A replication repository.
- Supplementary online materials.
- An online resource that readers are specifically invited to access.

Use informative link text and follow the target journal's instructions.

### 13.3 Citation consistency

Apply the same citation conventions throughout the manuscript.

- Use standard citation commands rather than manually typing author names and publication years as substitutes for citations.
- Ensure that institutional authors are formatted consistently with individual authors.
- Check punctuation between author names and publication years.
- Check the formatting of multiple citations.
- Do not create a special citation format for a single source without a clear reason.
- Check author names, titles, years, publication details and identifiers against the original source. Protect institutional names with braces. Flag uncertain records. For detailed cleanup follow the [BibTeX Cleaning Agent Guide](https://yhoriuchi.github.io/bibtex-cleaning-agent-guide/).

Inspect the compiled citations and bibliography. Correct BibTeX source code alone does not guarantee consistent rendered citations.

## 14. Manuscript readability

When the task includes editorial review, check the following in addition to LaTeX formatting:

- Avoid unnecessary one-sentence paragraphs.
- Integrate short transitional sentences into adjacent paragraphs when appropriate.
- Ensure that the opening and closing sentences of adjacent paragraphs connect logically.
- Avoid abrupt transitions between sections.
- Provide a short introductory paragraph before the first subsection when it improves the organization of a section.
- Avoid presenting a long sequence of narrowly defined subsections when a simpler structure would improve readability.
- Consider using footnotes for secondary qualifications or methodological details that interrupt the main argument.
- Keep the organization of the main manuscript and online appendix consistent.

Do not make substantive editorial changes without authorization when the requested task is limited to LaTeX formatting.

## 15. Blind review and submission

- Preserve any working word-count method. If none exists and the environment supports it, add automatic TeXcount generation through `latexmkrc` and exclude the title page, references, and appendix with explicit `%TC:ignore` blocks.
- The reference template runs TeXcount through the `$pdflatex` rule in `latexmkrc`. Therefore, automatic word-count regeneration requires **pdfLaTeX** as the selected Overleaf compiler when using that file unchanged. Confirm the compiler under **Menu → Settings → Compiler → pdfLaTeX**.
- Do not silently switch an existing project away from LuaLaTeX or XeLaTeX when it depends on that engine. Instead, preserve the required engine and add the equivalent TeXcount command to the corresponding `$lualatex` or `$xelatex` rule, then verify that `wordcount.tex` is regenerated during an ordinary build.
- Preserve or add a simple blind-review switch when useful, but do not expose identifying information in a blind build.

In the template set `\blind` to `1` for anonymous review and `0` for the named version. Check authors, acknowledgments, identifying URLs, PDF metadata and supplementary files. Use `\hypersetup{hidelinks}` for clickable links without color or borders if required. Recalculate the count using the journal's actual inclusions and exclusions. The template count is a drafting default.

## 16. Overleaf and collaboration

When working on an Overleaf manuscript:

- Confirm that the correct project and latest manuscript version are open.
- Check for synchronization discrepancies before editing.
- Use Overleaf's Reviewing mode when tracked changes are requested.
- Preserve existing collaborators' edits and unresolved comments.
- Make the smallest possible tracked change.
- Edit only the affected words, commands, or lines.
- Do not replace an entire paragraph to change a single word.
- Do not replace an entire file to make a few localized formatting changes.
- Avoid introducing unrelated whitespace changes.
- Do not accept or reject existing tracked changes unless I explicitly request it.
- Verify that the visible change history isolates the intended changes.

When the purpose of a revision is to improve formatting, avoid creating large tracked changes that make substantive review difficult.

When Overleaf is connected to Dropbox:

- Verify that the latest source files have synchronized.
- Check for conflicting copies or older versions that may overwrite the current manuscript.
- Distinguish the PDF generated by Overleaf's compiler from a PDF stored as a project file.
- Do not assume that recompiling the manuscript automatically updates a separately stored submission PDF.
- Avoid updating the same file independently through both Overleaf and Dropbox.
- Verify the contents of the synchronized files after the synchronization process has finished.
- Do not rely exclusively on filenames, timestamps, or file sizes to establish that two versions are identical.
- Preserve a verified copy of the latest manuscript before resolving a synchronization conflict.

## 17. Compilation and final verification

Rebuild the current root file with its established engine and complete all bibliography and cross-reference passes. Inspect affected and adjacent pages. Use `latexmk main.tex` when that is the project's convention. Require no LaTeX errors, undefined citations or references, duplicate labels, or overfull boxes. Inspect underfull-box warnings when they correspond to visible spacing defects.

If available, run `python3 scripts/check_latex_style.py` from the template root after compilation. It checks literal commands, file boundaries, compiled labels and logs. Review exceptions manually, especially for custom macros or conditional inputs. Always inspect the PDF.

Before reporting that a LaTeX formatting task is complete, verify all applicable items below.

#### Source code

- [ ] Structural commands appear on separate lines.
- [ ] Nested environments are consistently indented.
- [ ] Corresponding `\begin{}` and `\end{}` commands match.
- [ ] Ordinary prose paragraphs are separated by a single blank line.
- [ ] Unnecessary `\par` commands have been removed.
- [ ] Unnecessary grouping commands have been removed.
- [ ] Section headings and labels appear on separate lines.
- [ ] Each section has at most one label.
- [ ] Exactly one blank line follows each section label before the substantive content.
- [ ] Figure and table labels are not followed by unnecessary blank lines.
- [ ] Abbreviations within sentences have appropriate spacing.

#### Figures and tables

- [ ] Each figure and table has a separate source file.
- [ ] Filenames correspond to the compiled figure and table numbers.
- [ ] Figure PDFs and their corresponding `.tex` files share the same base filename.
- [ ] Labels are consistent with filenames.
- [ ] Each figure and table is included exactly once.
- [ ] Main-text figures and tables are included immediately after their first substantive reference.
- [ ] No unintended whitespace appears between references and punctuation.
- [ ] Every figure and table source file ends with `%` and has no trailing newline.
- [ ] Figures use top placement by default.
- [ ] Appendix figures and tables appear after their respective headings.
- [ ] Appropriate appendix sections use `[H]` placement.
- [ ] Explanatory paragraphs immediately following heading-first appendix figures or tables begin with `\noindent`.
- [ ] Figures and tables have consistent visual spacing.
- [ ] Boldface is used sparingly.
- [ ] Alternative text is included only when required by the target journal or explicitly requested.
- [ ] Figure and table formatting does not affect surrounding prose.

#### Page layout

- [ ] Unnecessary `\newpage` commands have been removed.
- [ ] Unnecessary `\clearpage` commands have been removed.
- [ ] Unnecessary `\FloatBarrier` commands have been removed.
- [ ] Section headings are not stranded at the bottom of pages.
- [ ] No appendix figure or table appears above its own section heading.
- [ ] No appendix figure or table is incorrectly placed in another appendix section.
- [ ] There are no unintended blank pages.
- [ ] There are no pages containing only a few avoidable lines of text.
- [ ] Figures and tables fit within the permitted margins.
- [ ] All table notes, captions, and labels are legible.
- [ ] Line spacing is consistent within each part of the manuscript.

#### Citations and cross-references

- [ ] All citations resolve correctly.
- [ ] All section, figure, table, and appendix references resolve correctly.
- [ ] No duplicate labels remain.
- [ ] No unintended `??` markers remain in the compiled PDF.
- [ ] Institutional and individual author citations follow consistent conventions.
- [ ] Website citations follow the BibTeX rules in this guide.
- [ ] Footnote placement and punctuation are consistent.

#### Final output

- [ ] The manuscript compiles successfully.
- [ ] The latest PDF has been visually inspected.
- [ ] The full PDF has been checked when the task involves comprehensive formatting or submission preparation.
- [ ] Formatting-only revisions have not inadvertently changed the substantive text, numerical results, or interpretation.
- [ ] The manuscript word count has been recalculated when required.
- [ ] The exact word count is reported according to the target journal's current counting rules.
- [ ] Applicable manuscript and appendix length restrictions have been checked.
- [ ] Overleaf and Dropbox synchronization has been verified when applicable.
- [ ] The submission PDF corresponds to the intended manuscript version.
- [ ] Existing tracked changes have been preserved unless their acceptance was explicitly requested.

## 18. Reporting

After completing a LaTeX formatting task, provide a concise report covering:

1. The formatting problems identified.
2. The changes made.
3. The files and manuscript sections affected.
4. The compilation results.
5. The results of visual and programmatic verification.
6. Any remaining formatting exceptions and the reasons for retaining them.
7. Any issues requiring my attention or consultation with coauthors.
8. The location of the latest compiled PDF, when applicable.

Distinguish completed changes from proposed changes.

Do not report a formatting issue as resolved unless the relevant source files and compiled output have been verified.

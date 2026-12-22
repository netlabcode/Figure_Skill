---
name: create-latex-figures
description: Create, redraw, revise, or quality-check figures for LaTeX/Overleaf manuscripts (IEEE, Elsevier, Nature and similar): method/framework/architecture diagrams in TikZ, data plots in Matplotlib/PGFPlots, maps, multipanel figures, hybrid TikZ + transparent-PNG equipment diagrams, graphical abstracts, captions, and camera-ready checks (sizes, fonts, dpi, Type 3 fonts). Also derives animated or step-reveal versions of a verified figure for presentations. Use when the user asks for a paper figure, to fix or tidy an existing figure, to check a figure before submission, or to put a figure into a .tex manuscript. Not for web dashboards or interactive charts.
---

# Create manuscript figures

Version 0.5 | 22 December 2026

Produce scientifically faithful figures that stay readable at their final placement size. Deliver an editable master, reproducible exports, a LaTeX snippet or integrated change, and an honest QC record.

## Rules that apply to every task

- **Never invent data or claims.** Missing data is asked for or shown as clearly labelled illustrative values, never delivered as results. Do not add significance marks without the analysis behind them.
- **Report checks honestly.** Record each check as `Pass`, `Fail`, `Not checked`, or `N/A` with a reason. A tool you could not run, a build you could not do, or an Overleaf project you could not open stays `Not checked`. A passing record for an earlier export does not cover a newer one.
- **Design at final size.** Set the canvas to the placed width in millimetres and include it at 100 %. A large on-screen preview does not show print readability.
- **Keep it editable.** Labels, equations, arrows, legends, and panel labels stay native vector. A generated whole-image bitmap is never the master for a precise diagram.
- **Stay in scope.** Edit the manuscript, publish, send files, or touch an Overleaf project only as far as the user asked. Do not install upstream tools or hooks as a side effect.

## Quick start: the usual request

For a typical "make / redraw this figure for my paper" request:

1. **Read the context.** Open the manuscript, caption, data, and the asset actually included by `\includegraphics` or inline TikZ (previews and included files can be different revisions). Note the class (IEEEtran, elsarticle, ...), placement (`\columnwidth`, `\textwidth`, fraction), and any figure style already in the project.
2. **Write a short brief.** One main message, the evidence for it, figure type, final width and height, and elements to preserve. Ask only about gaps that change the result.
3. **Pick a reference pattern.** Use the problem-to-reference table in [design lessons](references/design-lessons.md) and open only that example's preview.
4. **Model the content before drawing.** For a diagram, list nodes, edges (with meaning: data, control, feedback, association), groups, and conditions from the method text. For a plot, map columns to roles, units, the observational unit, `n`, and the uncertainty measure.
5. **Build at final size.**
   - Diagram: start from [assets/figstyle.tex](assets/figstyle.tex) and [figstyle-demo.tex](assets/figstyle-demo.tex) unless the project has its own style.
   - Plot: use [manuscript.mplstyle](assets/mplstyle/manuscript.mplstyle) or adapt [plot_template.py](scripts/plot_template.py), or the project's own plotting tool.
   - Equipment imagery: follow the [hybrid PNG + TikZ workflow](references/hybrid-png-tikz.md).
6. **Check the export.** Run `python scripts/check_pdf_figure.py <fig.pdf> --placement single|double` (or `--width-mm`). Then render it and look at it at final size and enlarged. Fix, rebuild, recheck only what changed.
7. **Deliver.** Editable source, PDF, PNG preview, the build command, a caption drafted from the evidence, the LaTeX snippet (or the integrated change, compiled), and a QC record using [quality control](references/quality-control.md) section E.

Use the detailed sections below when the task is unusual, high stakes, or fails a check.

## Resources: load only what the task needs

| Task | Resource |
| --- | --- |
| Choose a design pattern; browse 15 manuscript figures | [Reference library](references/reference-index.md), [design lessons](references/design-lessons.md) |
| House TikZ style and a working starter diagram | [figstyle.tex](assets/figstyle.tex), [figstyle-demo.tex](assets/figstyle-demo.tex) ([PNG](assets/figstyle-demo.png)) |
| Data plot defaults and a grouped-bar template | [manuscript.mplstyle](assets/mplstyle/manuscript.mplstyle), [plot_template.py](scripts/plot_template.py) ([demo](assets/plot-template/plot-demo.png)) |
| Mechanical PDF check: final-size text, fonts, ppi, margins | [check_pdf_figure.py](scripts/check_pdf_figure.py) |
| Quantitative or multipanel planning, plot-template adaptation, captions | [Nature Skills adaptation](references/nature-skills-english.md) |
| Complex framework, architecture, or mechanism diagram | [Framework Studio adaptation](references/framework-studio-english.md), [framework brief](assets/framework-brief-template.md) |
| Transparent illustrations inside a diagram | [Hybrid PNG + TikZ](references/hybrid-png-tikz.md), [hybrid example](assets/hybrid-template/hybrid-example.tex) ([PNG](assets/hybrid-template/hybrid-example.png), [QC](assets/hybrid-template/hybrid-example-qc.md)), [PNG inspector](scripts/inspect_png_asset.py) |
| Journal sizes, fonts, resolution, formats | [Publication standards](references/publication-standards.md) |
| QC checklists and the QC record template | [Quality control](references/quality-control.md) |
| Animated or step-reveal presentation version | [Animation workflow](references/animated-presentation-figures.md), [storyboard](assets/animation-storyboard-template.md) |
| Add reference figures; licences and history | [Import script](scripts/import_reference_figures.py), [source manifest](references/source-manifest.json), [provenance](references/provenance.md) |

## 1. Establish the brief

Determine from the project, or infer and state as an assumption:

- The single main message and its supporting evidence; for a new figure, the necessary comparators and each panel's distinct role (avoid one panel per metric by default; keep controls and limitations that change the interpretation).
- Figure type: plot, process diagram, architecture, map, photograph or scientific image, multipanel composition, or graphical abstract.
- Target journal and template, compiler, column placement, physical width and height limit; article type, submission stage, and figure class (main, supplementary/Extended Data, graphical abstract).
- Terminology, colours, imagery, panel order, and accepted elements to preserve.
- Data and asset provenance, editable sources, and required export formats.

The [figure-brief fields](references/nature-skills-english.md#1-establish-the-scientific-purpose-before-choosing-a-template) help for new or substantially redesigned figures. The brief does not add an approval step for work the user has already authorised.

The journal's instructions and the existing manuscript govern. If venue dimensions are unknown, start from these provisional values and confirm before submission:

| Property | Provisional starting point |
| --- | --- |
| Width | IEEE-oriented: 88.9 mm single column, about 182 mm full width. Prefer the template's actual `\columnwidth`/`\textwidth` |
| Text at final size | 8-9 pt for ordinary labels; 7 pt only for credits or scale bars; inspect math indices separately. Small text in a reference is not a minimum |
| Strokes at final size | About 0.5-1.0 pt for axes and connectors |
| Background | White for a complete figure; transparency only when the placement needs it |
| Primary export | Vector PDF for plots and diagrams; raster scientific images at adequate native resolution |
| Raster delivery | Follow the venue; IEEE general guidance asks for more than 300 dpi colour/grayscale and more than 600 dpi line art. Keep text and lines vector where possible |

For a Nature target, use the [Nature production profile](references/publication-standards.md#publisher-guidance-nature-production) instead. Do not apply flagship Nature rules to every Nature Portfolio journal, or production-only checks to an initial-review submission.

## 2. Use references as evidence, not templates to copy

Choose the closest reference by communication problem, then transfer only features that fit: hierarchy, spacing, alignment, typography, palette, legend placement, connector routing. Do not copy a reference's claims, data, labels, or domain topology into unrelated work. Its aspect ratio, small fonts, and accepted compromises are not requirements; the index records known defects (for example 5 pt labels, Type 3 fonts, rescaled exports) under "Do not generalize".

When the user supplies more references: keep originals unchanged (default `references/examples/`), add explicit mappings to `references/source-manifest.json` after confirming the figure number from the include order or compiled PDF, run the importer, and extend the index. Inline-TikZ figures are supported (`inline_label`, `compiled_pdf`, `caption_search`). Distinguish a visual example from a user-approved house style or a journal requirement, and update rules only where new evidence or explicit preference supports it.

## 3. Verify scientific meaning before styling

**Quantitative plots**
- Trace values to source data and transformations; confirm units, normalisation, aggregation, denominators, sample size, and conditions.
- Identify the observational unit, independent vs repeated measurements, and what the uncertainty shows (SD, SE, CI, range, quantiles). Keep definitions consistent across comparable panels or explain the difference; keep paired units paired.
- Check axis direction, limits, log scales, missing values, exclusions, and outliers. Do not drop observations for visual convenience.
- Bars need a zero baseline; justify and mark any axis break. Do not force zero onto every line or scatter plot.
- When adapting a template, record field roles, units, and the reuse level; guard log domains, denominators, normalisation ranges, interpolation order, and missing-data handling.

**Diagrams**
- Map every node and connector to the method or system text: inputs, transformations, outputs, decisions, feedback, termination, and fallback or no-action paths.
- Decision questions must read naturally with their outgoing conditions. Each line style and arrow direction has one meaning, explained in a legend or caption.
- Distinguish proposed from implemented, observations from commands, logical groups from physical equipment, illustrative from tested hardware.
- For complex frameworks, keep the source-grounded semantic graph separate from its [visual representation](references/framework-studio-english.md#2-separate-meaning-from-its-visual-representation): internal IDs are not visible labels, carried items go to their actual consumers (no false relays through neighbouring modules), callouts differ from process arrows, and core operations appear once at the right level.

**Maps and scientific images**
- Keep context layers neutral and credit data sources and licences in the caption.
- Preserve originals; record cropping, contrast changes, compositing, and annotations. Keep conditions comparable. Derive scale bars from calibration and keep them valid after resizing. Label illustrative imagery that could be mistaken for evidence.

## 4. Build an editable, reproducible master

| Content | Source | Publication output |
| --- | --- | --- |
| Data plots | Matplotlib (with `manuscript.mplstyle`), R/ggplot2, PGFPlots, or the project's tool | Vector PDF with Type 42/embedded fonts; rasterise only dense layers |
| Process or architecture diagrams | TikZ (with `figstyle.tex` or the project style), or SVG | PDF with native text and connectors |
| Maps | Matplotlib/Cartopy/GeoPandas or GIS export at final size | Vector PDF; basemap raster at adequate ppi |
| Photographs, scientific images | Original raster plus scripted processing and annotation | Lossless PNG/TIFF or PDF composition |
| Multipanel figures | Scripted layout or TikZ composition | One PDF with consistent panel labels |
| Equipment-rich diagrams | Transparent PNG components inside TikZ | Hybrid PDF; retain PNG alpha masters |
| Presentation animation | Verified static master plus a timeline plan | Requested media, static fallback, playback QC |

Honour the user's tool or the project's existing one; otherwise choose and record. Record the build command, software versions, inputs, and random seed if layout or sampling is stochastic. Use project-relative paths and stable filenames. Always regenerate exports from the master rather than editing an exported file.

**Matplotlib specifics:** set `figsize` to the placement in mm / 25.4, keep `savefig.bbox: standard` so the size is exact, and set `pdf.fonttype: 42`. Three of the four Matplotlib PDFs in the library embed Type 3 fonts and all four are rescaled in the manuscript; avoid both.

**TikZ specifics:** use `x=1mm,y=1mm`, fix the bounding box to the placed width, reserve routing corridors before filling boxes, attach connectors to named anchors or ports, and never `\resizebox` a finished picture.

**Transparent illustrations:** define graph, grouping, and placement size first; request isolated objects with real alpha and no baked-in text, arrows, logos, or backgrounds (or accept user-supplied assets; do not assume every assistant can generate images); inspect alpha, edges on several backgrounds, padding, and effective ppi with the [PNG inspector](scripts/inspect_png_asset.py); place with `\includegraphics` in a TikZ node; save accepted bytes and origin or prompt metadata. [Geothermal Figs. 1-2](references/reference-index.md#geothermal-fig-1-the-main-hybrid-illustration-reference) are the principal hybrid references; their PNGs were recovered from PDFs and their generation tool is unknown, so do not call them AI-generated.

## 5. Design for the final size

- Set reading order and main groups first; use whitespace for grouping and alignment for relationships. Three levels of hierarchy are usually enough.
- Use a restrained palette assigned to meaning (Okabe-Ito in the bundled styles) and add a non-colour cue (dash, marker, hatch, direct label) wherever a distinction matters.
- Match manuscript typography where practical; keep units, notation, capitalisation, precision, and terminology consistent with the text and caption.
- Panel labels `(a)`, `(b)` unless the journal or manuscript uses another convention; keep them clear of ticks and annotations.
- Align related plot areas and use shared scales for fair comparison; after final layout, measure shared edges and gaps (about 1.5 PDF pt is a local tolerance, not a publisher rule) and record exceptions for spanning panels and insets.
- Put legends where they do not cover data; outside the axes is safest.
- Avoid accidental crossings, lines on borders, hidden arrowheads, and labels on bends; preserve every scientifically necessary connection.
- Cut repeated caption text and secondary detail before reducing type size. Avoid 3D effects, shadows, and decoration that compete with the evidence.

Scaling: `final font size = source size x placed width / exported width`; `effective ppi = native pixel width / placed width in inches`. Raising a dpi field or upsampling adds no detail. See [rendered-layout guidance](references/nature-skills-english.md#5-compose-and-audit-at-the-final-physical-size).

## 6. LaTeX and Overleaf integration

Prefer PDF for vector and hybrid figures and PNG for transparent raster components. Keep SVG or other masters but export a compatible PDF; do not assume Overleaf converts them. JPEG suits photographs technically, but IEEE general guidance limits it to author photos. Avoid shell-escape, unavailable fonts, external programs, absolute paths, and unnecessary packages; match filename case.

```latex
\begin{figure}[tbp]
  \centering
  \includegraphics[width=\linewidth]{figures/fig01-overview.pdf}
  \caption{State the message, then describe panels in reading order, symbols,
    and what n and the error bars represent.}
  \label{fig:overview}
\end{figure}
```

`\label` goes after `\caption`; use `figure*` for full width in two-column classes; do not set conflicting width and height; reuse the manuscript's subfigure and caption packages. Write captions from the evidence: short title, panel descriptions, then definitions and statistics (`n`, the error measure, tests and corrections where applicable). Include source-data or permission statements only when true. Let the class number the figure.

When integration is authorised, update the actual included asset and its references, keep a recoverable previous version, compile with the project's compiler, and inspect the figure, caption, page flow, and cross-references in the output PDF. A standalone test shows only that the file can be included. Without manuscript source or Overleaf access, deliver the asset and snippet and mark integration `Not checked`.

## 7. Quality control and delivery

Assess the exact export being delivered with [quality control](references/quality-control.md): sections A-E always, F for PNG components, G for quantitative or multipanel work, H for framework diagrams, I for animation. Fix failures, regenerate, and recheck the changed region and the whole figure.

Deliver what the request needs: editable source and inputs; publication PDF and PNG preview; build command; LaTeX snippet or integrated change; the QC record (artifact revision, dimensions, checks performed with evidence, remaining issues, integration status); and for hybrid figures the PNG components with origin metadata and inspector results. Suggested names: `fig01-overview.pdf`, `.png`, matching source, `fig01-overview-qc.md`; follow existing project names when present. Keep one clearly identified current export and confirm the included copy matches it.

Status: `Draft`, `Needs revision`, `Figure QC passed; integration pending`, or `Integrated and checked` (state whether locally or on Overleaf). Scientific errors or failed mandatory checks block a passing status; do not replace these gates with an aesthetic score.

## 8. Animated presentation version

Derive animation from a verified static figure; slide size, timeline, playback, and delivery checks replace manuscript-only ones. Keep the static master and PNG bytes, define motion by meaning without inventing measured timings, and verify the encoded file in the target application. Fireworks' pinned GIF exporter only supports its own semantic SVG scenes; use a local timeline or Beamer/native slide route for other topologies. Deliver media, a static fallback, the timeline, and QC evidence; use `Animation QC passed; integration pending` until the real presentation is tested. Details: [animation workflow](references/animated-presentation-figures.md) and [QC section I](references/quality-control.md#i-animated-presentation-figure-checks).

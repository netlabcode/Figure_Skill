# Reference figure library

Extracted and visually reviewed on 22 December 2026 from the author's local list of requested figures (`source_references.txt`, not published; see [source-manifest.json](source-manifest.json)). All fifteen requested figures from eight manuscript folders are preserved here: nine diagrams imported first, then six more (two inline-TikZ overviews, three maps, and one quantitative bar chart). This is a design reference library, not a scientific review or a declaration that every example meets current submission requirements.

## Browse the library

| Reference | Figure and design pattern | Original | Preview | Source availability |
| --- | --- | --- | --- | --- |
| SOAR Fig. 1 | Equipment plus grouped operational workflow | [PDF](examples/soar-fig01/original.pdf) | [PNG](examples/soar-fig01/preview.png) | TikZ and dependencies retained |
| TSG Fig. 1 | Physical network with realistic equipment | [JPG](examples/tsg-fig01/original.jpg) | [PNG](examples/tsg-fig01/preview.png) | Raster only in supplied folder |
| TSG Fig. 2 | Numbered vertical sequence | [PDF](examples/tsg-fig02/original.pdf) | [PNG](examples/tsg-fig02/preview.png) | TikZ and shared style retained |
| TSG Fig. 3 | Main path, rejection fan-in, delayed branch | [PDF](examples/tsg-fig03/original.pdf) | [PNG](examples/tsg-fig03/preview.png) | TikZ and shared style retained |
| JJCIT Fig. 1 | Parallel processing branches merging into a decision | [PDF](examples/jjcit-fig01/original.pdf) | [PNG](examples/jjcit-fig01/preview.png) | PDF only in supplied folder |
| Geothermal Fig. 1 | Accounting boundary with illustrated physical stages | [PDF](examples/geothermal-fig01/original.pdf) | [PNG](examples/geothermal-fig01/preview.png) | PDF plus recovered transparent components |
| Geothermal Fig. 2 | Six-panel taxonomy with repeated visual grammar | [PDF](examples/geothermal-fig02/original.pdf) | [PNG](examples/geothermal-fig02/preview.png) | PDF plus recovered transparent components |
| TRACE-Fire Fig. 2 | Overview with sequential panels and a lower processing path | [PDF](examples/trace-fig02/original.pdf) | [PNG](examples/trace-fig02/preview.png) | PDF only in supplied folder |
| TRACE-Fire Fig. 3 | Detailed two-branch computational architecture | [PDF](examples/trace-fig03/original.pdf) | [PNG](examples/trace-fig03/preview.png) | PDF only in supplied folder |
| SuperGrid Fig. 1 | Regional map with status-encoded links over a voltage-graded grid | [PDF](examples/supergrid-fig01/original.pdf) | [PNG](examples/supergrid-fig01/preview.png) | Matplotlib PDF only |
| GenTP Fig. 1 | Four-panel problem / method / transfer / evidence overview | [PDF crop](examples/gentp-fig01/original.pdf) | [PNG](examples/gentp-fig01/preview.png) | Inline TikZ retained |
| GenTP Fig. 2 | Two stacked map panels: diagnosis then result | [PDF](examples/gentp-fig02/original.pdf) | [PNG](examples/gentp-fig02/preview.png) | Matplotlib PDF only |
| GenTP Fig. 3 | Single-column grouped bar chart with seed whiskers | [PDF](examples/gentp-fig03/original.pdf) | [PNG](examples/gentp-fig03/preview.png) | Matplotlib PDF only |
| WAMPAC Fig. 1 | Wide strip map of a study area with layered networks | [PDF](examples/wampac-fig01/original.pdf) | [PNG](examples/wampac-fig01/preview.png) | Matplotlib PDF only |
| WAMPAC Fig. 2 | Stacked system bands with numbered control loop plus network inset | [PDF crop](examples/wampac-fig02/original.pdf) | [PNG](examples/wampac-fig02/preview.png) | Inline TikZ retained |

Contact sheets: [1](examples/contact-sheet-1.png), [2](examples/contact-sheet-2.png), [3](examples/contact-sheet-3.png), [4](examples/contact-sheet-4.png), [5](examples/contact-sheet-5.png). Use individual previews for detailed review; contact sheets are only a navigation aid.

Every example directory includes `figure-context.tex`, the exact inclusion/caption block, and `provenance.json`, containing its original path, SHA-256, source dependencies, and inspection measurements. The root mappings are in [source-manifest.json](source-manifest.json); machine-readable results are in [extraction-report.json](extraction-report.json). The original manuscript folders were not modified. For the two inline-TikZ figures, `original.pdf` is a vector crop of the figure region from the compiled manuscript PDF (it may predate later `.tex` edits) and `source/inline-figure.tex` is the TikZ block, which needs the manuscript preamble's colours and libraries to build.

## What to adopt from each example

### SOAR Fig. 1: equipment and workflow in one composition

- **Observed:** Physical infrastructure occupies the left side; three numbered analysis stages occupy the upper right; a second row distinguishes verification, compilation, and installation. External review and no-action paths remain visible. Most hardware is drawn with vector icon macros; the power-system image is raster inside a PDF.
- **Adopt:** Separate physical context from processing stages. Use explicit ports and reserved routing corridors. Keep illustrations as reusable components and all scientific labels/connectors editable. Preserve an accepted illustration when restructuring the workflow.
- **Do not generalize:** Its 16:9-like canvas, italic component names, or dense supporting text. The smallest extracted PDF text is about 5.48 PDF points at a native width of 181.86 mm; further manuscript scaling can reduce it. This is a readability warning, not a recommended minimum.
- **Inclusion:** `fig_architecture.tex` includes the figure at `.95\textwidth`; the retained `main.aux` identifies it as Fig. 1. Some historical prose says full width; the actual include block governs.
- **Editable source:** [TikZ master](examples/soar-fig01/source/figures/architecture_source/Fig1_netSOAR_editable.tex). Its dependencies were copied; equivalence of a fresh source rebuild to the installed PDF has not been tested.

### TSG Fig. 1: recognizable equipment and a traffic legend

- **Observed:** Repeated equipment images surround a central network switch. A separate legend distinguishes traffic classes. Device repetition communicates topology and device roles.
- **Adopt:** Consistent equipment views, explicit connection endpoints, and a legend for different relationship types. For a new version, put device cutouts in TikZ nodes and rebuild labels and connectors natively.
- **Do not generalize:** The whole-image JPEG construction. The original is only 1172 x 711 pixels and has no editable text layer. At 94.64 mm width (an example of `.52` times a 182 mm text width), its effective resolution is about 315 ppi; this does not make its small raster labels equivalent to vector text. IEEE's general graphics guidance does not accept JPEG for ordinary figure submissions.
- **Inclusion:** `section2_design.tex`, `figure*`, `.52\textwidth`. Native file dimensions are pixels; no physical manuscript width is inferred without the template.

### TSG Fig. 2: a compact numbered sequence

- **Observed:** Five equal-width cards, numbered bold headings, pale stage fills, and short centered arrows form one vertical reading path. Descriptive text and mathematical symbols remain typeset.
- **Adopt:** A repeated card template with a small heading/detail hierarchy. Use short stage titles and predictable spacing when the main purpose is to explain a sequence.
- **Do not generalize:** An arbitrary five-stage count, the exact domain labels, or automatically assigning a different color to every step. Long prose is better shortened before shrinking type.
- **Inclusion/source:** `section3_PQsecurity.tex` at `\linewidth`; [TikZ master](examples/tsg-fig02/source/figures/fig2_group_distribution.tex) and `figstyle.tex` retained. Native dimensions: 85.18 x 85.43 mm.

### TSG Fig. 3: immediate and delayed paths

- **Observed:** A dominant vertical stack has short rejection links into a side destination and a separate delayed branch. Dashed containers identify distinct groups. Color and spatial grouping work together.
- **Adopt:** Keep the main path straight, route secondary paths to a dedicated side corridor, and distinguish time or responsibility boundaries with labeled groups. Put condition labels on unambiguous edge segments.
- **Do not generalize:** Unlabeled line-style semantics across papers. This source's dashed containers indicate grouping; another figure's dashed arrows indicate observations. Every figure needs its own consistent legend or explanation.
- **Inclusion/source:** `section3_PQsecurity.tex` at `.95\linewidth`; [TikZ master](examples/tsg-fig03/source/figures/fig_3_multistage.tex). Native dimensions: 88.10 x 132.39 mm. Both TSG TikZ figures contain roughly 5 pt mathematical subscript spans; that measurement is not the size of all body text and is not a general typography standard.

### JJCIT Fig. 1: overview plus reproducibility context

- **Observed:** One observation block branches into two processing cards, merges into scoring, then feeds a decision. A separate lower box summarizes data roles. The serif body and mathematics integrate with manuscript typography.
- **Adopt:** Separate model structure from data-role context; numbered steps and deliberate line breaks support dense technical content. Keep the data context visually subordinate to the main pipeline.
- **Do not generalize:** Detailed numerical hyperparameters and equations in every overview. Include only details needed to understand that figure's claim; move the rest to the methods.
- **Inclusion:** `sections/methods.tex` at `.98\textwidth`; native PDF 146.26 x 105.77 mm. Its generator was not present in the supplied LaTeX folder. A text-bearing PDF is not a replacement for that editable generator.

### Geothermal Fig. 1: the main hybrid-illustration reference

- **Observed:** A dashed outer accounting boundary contains three aligned stages. A native resource schematic, a transparent plant image, and a transparent server image coexist with vector titles and arrows. Top exchanges and the lower comparison statement explain scope.
- **Adopt:** Use recognizable equipment illustrations only where they improve identification. Keep connection meaning and accounting boundaries in vector drawing elements. Differentiate a service-flow diagram from an engineering piping layout in the caption.
- **Do not generalize:** The image's apparent mechanical detail as proof of a real installation. The caption explicitly describes service exchanges rather than a specific plant.
- **Inclusion:** `manuscript.tex` at `\textwidth`; native PDF 180.00 x 94.00 mm. The clean Overleaf subtree also references this figure; the import preserves the root manuscript's asset.
- **Recovered PNGs:** [Plant](examples/geothermal-fig01/component-xref-10.png), 1774 x 887; [server racks](examples/geothermal-fig01/component-xref-12.png), 1430 x 1100. Both contain real alpha values from 0 to 255. These were reconstructed from existing PDF image/soft-mask pairs, not generated during this update. Original creation tool, prompt, and licensing metadata are unknown.

### Geothermal Fig. 2: a reusable taxonomy grammar

- **Observed:** Six aligned panels use the same header, flow row, labels, and lower qualification line. Repeated plant/server images anchor comparison; native schematic elements distinguish the architectures. The same two embedded raster assets recur.
- **Adopt:** Equal panel dimensions, repeatable icon scale, consistent destination placement, and a restrained family palette. Show meaningful structural differences while keeping the visual grammar stable.
- **Do not generalize:** The A1-A6 labels or a six-panel count. A new comparison may need fewer panels, another reading order, or different common endpoints.
- **Inclusion:** `manuscript.tex` at `\textwidth`; native PDF 180.00 x 128.00 mm. The captions explain simplified illustration roles and necessary auxiliary services; preserve equivalent qualifications in future diagrams.

### TRACE-Fire Fig. 2: overview separated from internal detail

- **Observed:** Three horizontal panels explain history, neighborhood, and next-step priorities. Small grids, directional glyphs, and a shared legend establish meaning; a lower path summarizes computation. A visible note identifies the panels as schematic rather than predictions.
- **Adopt:** Use small multiples for time or state progression, align related encodings, and distinguish conceptual pictures from measured outputs. Pair this overview with a separate detail figure when necessary.
- **Do not generalize:** Negative `\vspace` in the manuscript or equation-heavy lower strips as default layout practices. The `.82\textwidth` placement scales an already dense figure; recheck ordinary labels at the actual target width.
- **Inclusion:** `manuscript/main.tex`, second figure block, `.82\textwidth`; native PDF 175.00 x 77.00 mm.

### TRACE-Fire Fig. 3: detailed architecture with a visual key

- **Observed:** A shared input splits into two parallel processing blocks, merges at a gate, combines with a separate base, and produces an averaged output. Pale fills and a lower key distinguish input/output, trainable correction, and frozen components.
- **Adopt:** Match the conceptual graph, use a clear merge point, make the status of components explicit, and keep equations near the operation they describe.
- **Do not generalize:** Reusing this topology or formulas for another model. The design pattern is reusable; the scientific computation is source-specific.
- **Inclusion:** `manuscript/main.tex`, third figure block, `.96\columnwidth`; native PDF 85.38 x 97.79 mm.

### SuperGrid Fig. 1: a regional map carrying two encodings

- **Observed:** An existing grid drawn in a grey ramp by voltage class sits under coloured interconnector lines whose colour and dash encode project status and whose width encodes capacity. Zone nodes carry short codes. Two legends separate background context from the encoded inventory. Data credits are in the caption.
- **Adopt:** Demote context to a neutral ramp so that the encoded layer reads first; pair colour with dash patterns so status survives grayscale; give context and encoded layers separate legends; keep data/licence credits in the caption.
- **Do not generalize:** The export size. The PDF is 312.6 x 251.9 mm placed at `\linewidth` in an `elsarticle` 12 pt preprint, so 13 pt source text shrinks to roughly 6.7 pt at an assumed 160 mm text width. It also embeds DejaVu Sans as Type 3 fonts, which some venues reject. Export at the final size with Type 42 fonts instead (see `assets/mplstyle/manuscript.mplstyle`).
- **Inclusion:** `paper/manuscript_energy_policy.tex` at `\linewidth`; the basemap is one soft-masked raster layer of 3635 x 2917 px (about 590 ppi at that width) under vector lines and text.

### GenTP Fig. 1: one overview carrying problem, method, transfer, and evidence

- **Observed:** Four labelled dashed groups read left to right, (a) problem, (b) generator with a propose-then-refine loop, (c) zero-shot transfer, and a full-width strip (d) of headline results. Pale semantic fills, one dashed vermilion feedback style, a dotted association edge, and equation references in node text tie the figure to the method section.
- **Adopt:** Group panels by role, keep one feedback style, cite equation and algorithm numbers inside nodes when the figure is a map of the method, and use a subordinate strip for evidence pointers.
- **Do not generalize:** The type size. Ordinary labels are set at 6 pt and math indices reach about 5 pt at the final `figure*` size; use the 8-9 pt ladder in `assets/figstyle.tex`. Numbers in an evidence strip must be rechecked against the final results whenever the analysis changes.
- **Inclusion/source:** inline TikZ in `main.tex` (IEEEtran, `figure*`), label `fig:schematic`; crop 181.46 x 69.19 mm, already at final size. [TikZ block](examples/gentp-fig01/source/inline-figure.tex).

### GenTP Fig. 2: diagnosis and result on the same map

- **Observed:** Two stacked panels share the same extent, basemap, and legend vocabulary; panel (a) highlights stressed corridors and a binding load pocket, panel (b) overlays the built plan in a contrasting colour. In-panel data credit.
- **Adopt:** Before/after comparison on an identical geographic frame; one highlight colour reserved for the result; panel titles that state what each panel shows.
- **Do not generalize:** Its 4.2 pt smallest text (about 5 pt after scaling 152 mm to `\textwidth`) or the Type 3 fonts. Legends that repeat in both panels could be shared.
- **Inclusion:** `main.tex`, `figure*` at `\textwidth`; native 151.97 x 110.55 mm.

### GenTP Fig. 3: a compact quantitative comparison

- **Observed:** Grouped bars (trained method vs untrained + guidance) for three test grids, whiskers spanning three seeds, ratio annotations above each pair, legend above the axes, two-line category labels stating held-out status.
- **Adopt:** This is the library's plot reference: zero-based bars, a caption that states what the whiskers span and the number of seeds, annotations that carry the comparison the text discusses, and a legend that does not cover data. `scripts/plot_template.py` follows this pattern and also overlays the individual units.
- **Do not generalize:** Three seeds with min-max whiskers describe run-to-run spread, not an inferential test; do not add significance marks to such a plot. The PDF uses Type 3 DejaVu Sans, and the 84.7 mm export is scaled up 5 % to `\columnwidth`.
- **Inclusion:** `main.tex`, `figure` at `\columnwidth`; native 84.71 x 60.25 mm; smallest text about 7.35 pt after placement.

### WAMPAC Fig. 1: a wide strip map with layered networks

- **Observed:** A long, shallow map matches the island's shape; dark and light greys separate transmission voltages, blue marks the fibre layer, and orange dashed links with markers show the emulated backbone. Scale bar and legend sit in open sea areas. Serif STIX text matches the manuscript.
- **Adopt:** Pick the aspect ratio from the geography rather than a default; put legend and scale bar in empty regions; let the studied network take the strongest colour; match manuscript typography.
- **Do not generalize:** Its 141 mm export scaled 1.29x to `\textwidth`; generate at the final width instead so stroke weights and text are predictable.
- **Inclusion:** `main.tex`, `figure*` at `\textwidth`; native 141.29 x 48.61 mm; smallest text about 7.7 pt after placement.

### WAMPAC Fig. 2: system bands, a numbered loop, and an explanatory inset

- **Observed:** Three stacked bands (control plane, data plane, infrastructure evidence) with circled step numbers 1-5 tracing the control loop across bands; a right-hand inset shows a partial network with primary and reroute paths, a shared-risk corridor, and its own legend.
- **Adopt:** Layered bands for architectural tiers; circled numbers to give a loop a reading order the caption can cite; a small inset that illustrates behaviour rather than repeating the architecture.
- **Do not generalize:** The 5 pt side annotation ("link-down wake ...") squeezed between the bands. It is the smallest ordinary text in the library and fails the 6 pt local minimum in `scripts/check_pdf_figure.py`; give such notes a corridor or move them to the caption.
- **Inclusion/source:** inline TikZ in `main.tex` (IEEEtran, `figure*`), label `fig:ga`; crop 177.59 x 69.06 mm at final size. [TikZ block](examples/wampac-fig02/source/inline-figure.tex).

## Scope and inspection limits

All fifteen original file copies were checked by SHA-256 and all previews were visually inspected. Measurements describe the standalone exports, not the final printed placement. PDF text sizes include superscripts/subscripts and use PDF points (1/72 inch), which differ slightly from TeX points (1/72.27 inch). Source presence is recorded separately from source rebuild verification. No source paper was recompiled or uploaded to Overleaf during extraction. Placement-scaled sizes above were measured with `scripts/check_pdf_figure.py`; where the manuscript text width was not verified, the assumed width is stated.

The examples establish design patterns, not ownership transfers, journal acceptance, AI-generation provenance, or independent verification of the papers' scientific content. Adapt their visual grammar; use original assets in a new manuscript only within the user's intended reuse rights and venue policy.

## Refresh or extend

Add the new source folder and explicit figure mapping to [source-manifest.json](source-manifest.json), confirming the inclusion block and number first. Then run:

```text
python scripts/import_reference_figures.py
```

The importer supports file figures (located by filename in the figure block) and inline-TikZ figures (`inline_label`, `compiled_pdf`, `caption_search` in the manifest; cropped from the compiled PDF). It reads source folders, preserves native files and selected source dependencies, reconstructs existing alpha-masked PNG components, renders previews, and records hashes. It refuses to replace a changed original unless `--refresh` is supplied. After a deliberate refresh, review the changed previews and update this index and [design lessons](design-lessons.md). Do not treat an old review date as approval of new artwork.

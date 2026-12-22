# Figure quality control

Version 0.5 | 22 December 2026

Use with [Create manuscript and animated presentation figures](../SKILL.md). Review the latest exported artifact and its actual manuscript or presentation placement when available. Journal requirements override provisional manuscript defaults; presentation figures use the target slide and playback requirements.

Read [publication standards](publication-standards.md) for the official source of format, font, size, and resolution requirements. Read section F below when PNG illustrations or generated assets are used. A reference figure's inclusion in this library does not give it an automatic QC pass.

For quantitative/multipanel work, also use section G and the [English Nature Skills adaptation](nature-skills-english.md). These are locally adapted checks; the upstream audit programs have not been installed in this skill.

For framework diagrams, use section H and the [Framework Studio adaptation](framework-studio-english.md). For animated figures, use sections A-C as applicable and section I plus the [animation guide](animated-presentation-figures.md); manuscript-only section D is N/A unless a manuscript output is also requested. The [storyboard/QC template](../assets/animation-storyboard-template.md) supplies a presentation-specific record.

For each applicable check, record `Pass`, `Fail`, or `Not checked`. Use `N/A` only with a reason. Record evidence such as the source data, rendered file, measured dimensions, build log, or inspected manuscript page. A checklist entry is not evidence that the check was performed.

## A. Scientific correctness

| Check | Acceptance condition |
| --- | --- |
| Main claim | The figure and caption communicate a claim supported by the supplied evidence. |
| Data traceability | Plotted values, transformations, filtering, and aggregation trace to documented inputs. |
| Statistical meaning | Sample size, independence, uncertainty, normalization, and comparisons are correctly represented. |
| Axes and units | Labels, units, scale types, limits, and any breaks are correct and interpretable. |
| Diagram semantics | Nodes, arrow directions, branches, loops, and outcomes match the source method. |
| Scope | Proposed, illustrative, implemented, and experimentally validated elements are distinguished where relevant. |
| Scientific imagery | Scale bars are calibrated; processing and composites preserve scientific interpretation and are documented. |
| Caption consistency | Panel descriptions, terminology, notation, symbols, and numerical claims match the figure and manuscript. |

Scientific inaccuracies block delivery as a final figure even if the artwork looks polished.

## B. Visual and accessibility review

| Check | Acceptance condition |
| --- | --- |
| Actual size | The complete figure is inspected at its intended physical placement size; text, symbols, and strokes remain readable. |
| Hierarchy | The main message and reading order are apparent without searching through decoration or repeated text. |
| Containment | No clipped text, cropped ticks, cut-off markers, or truncated arrowheads; margins include all intended content. |
| Collisions | Labels, legends, borders, connectors, and data do not overlap in a way that obscures meaning. |
| Connectors | Origin, destination, direction, and relationship type remain clear, including intentional group-boundary crossings. |
| Multipanel alignment | Panel labels are consistent; related axes, margins, scales, and typography support comparison. |
| Color encoding | Important distinctions survive grayscale or have a non-color encoding; contrast is sufficient at final size. |
| Image integrity | Raster components retain adequate native detail, correct aspect ratio, and no misleading interpolation artifacts. |
| Export appearance | Exported colors, mathematical glyphs, line styles, transparency, and layering match the editable source. |

Inspect at final size for readability and enlarged for geometry and rendering defects. Neither view substitutes for the other. If a renderer displays a page at an unknown physical scale, describe the size review as approximate.

## C. Technical export and reproducibility

| Check | Acceptance condition |
| --- | --- |
| Current source | The export is rebuilt from the identified editable source and current inputs. |
| PDF geometry | Page size and crop bounds are appropriate; no excessive whitespace or accidental clipping. |
| Vector content | Intended lines and labels remain vector; any rasterized layer is deliberate and adequate at placement size. |
| Fonts and symbols | Fonts are embedded where applicable, with no substitution or missing glyphs; outlined text is identified if used. |
| Raster resolution | Effective ppi is calculated at placement size and meets the actual venue requirement or documented draft assumption. |
| Rebuild | The recorded command runs with the supplied or identified inputs and relevant environment information. |
| Portability | Asset references are relative, filename case is correct, and no undeclared local font or file dependencies remain. |
| Package consistency | Publication export, preview, source, and included manuscript asset represent the same revision. |
| Submission profile | Format, filenames, fonts, image layers/transparency, and resolution follow the target venue's actual requirements, with a separate editable master retained. |

Run the bundled mechanical check first; it covers several rows of B and C at once:

```text
python scripts/check_pdf_figure.py figures/fig01-overview.pdf --placement single   # or --width-mm <actual>
```

It reports final-size text (math indices separately), placement scale, font embedding and Type 3 fonts, raster layers with effective ppi, and outer whitespace measured on a render. Its local thresholds (FAIL below 6 pt, WARN below 8 pt, WARN below 300 ppi, WARN above 3 mm margin) are conventions to adjust to the venue, not publisher rules. Record the JSON (`--json`) as evidence; a `PASS` does not cover collisions, connector meaning, or colour.

Other useful tools, when available:

```text
pdfinfo figures/fig01-overview.pdf
pdffonts figures/fig01-overview.pdf
pdfimages -list figures/fig01-overview.pdf
pdftoppm -png -r 150 -singlefile figures/fig01-overview.pdf figures/fig01-overview-review
```

These inspect page metadata, font embedding, raster layers, and a rendered preview respectively. They do not establish scientific correctness or visual quality. An empty font list can mean outlined text or a raster-only figure; investigate rather than automatically passing it. Image listings alone do not prove that the rest of a PDF is editable vector artwork.

Do not introduce scripts or dependencies solely to check boxes. Use available tools and visual inspection, and state their limits. Run any newly written build or checking scripts before relying on them.

## D. LaTeX and Overleaf integration

| Check | Acceptance condition |
| --- | --- |
| Correct asset | The manuscript includes the reviewed filename and revision; there is no stale duplicate taking precedence. |
| Compiler | The document compiles with the intended engine, class, packages, and graphics formats. |
| Build diagnostics | No new figure-related errors, missing assets, missing glyphs, unresolved figure references, or relevant overfull boxes remain. |
| Placement | Width, height, proportions, float behavior, caption spacing, and page flow are acceptable in the actual compiled manuscript. |
| Cross-references | Figure numbering, panel references, caption, `\label`, and in-text references agree. |
| Surrounding content | Integration preserves scientific prose and does not silently remove content to resolve pagination. |
| Overleaf portability | Required assets and dependencies are included; any environment-specific dependency is resolved or disclosed. |
| Overleaf execution | If claimed, the actual Overleaf project has compiled successfully and the resulting output has been reviewed. |

Use the existing build command. For a typical pdfLaTeX project, `latexmk -pdf -interaction=nonstopmode -halt-on-error main.tex` is an example, not a requirement to change the project's compiler. Inspect the log and output; exit status alone does not establish acceptable layout. Keep local compilation and actual Overleaf execution as separate claims.

## E. Review record and acceptance

Create a short record per delivered figure or coherent figure set. The following is a template for future work, not a completed inspection:

```markdown
# Figure QC record

- Figure ID and purpose:
- Review date and revision identifier:
- Editable source and data/asset provenance:
- Publication export and preview:
- Build command and relevant software versions:
- Target journal/template and compiler:
- Article type, submission stage, and main/supplementary/Extended Data class:
- Intended placement width and height:
- Smallest final text size and effective raster ppi, where applicable:
- Reference examples used and features adopted:
- PNG assets, origin/generation records, alpha results, and native placement ppi:
- Status: Draft / Needs revision / Figure QC passed; integration pending / Integrated and checked

| Check or gate | Result | Evidence / issue |
| --- | --- | --- |
| Scientific correctness | Not checked | |
| Final-size visual review | Not checked | |
| Export and reproducibility | Not checked | |
| Manuscript compilation and placement | Not checked | |
| Actual Overleaf execution, if requested | Not checked | |

- Remaining issues and unverified checks:
- Delivered files and current included asset:
```

Expand the record with individual checks when a failure, exception, or complex figure warrants it. Include enough evidence to identify the exact artifact reviewed, such as a revision identifier or file hash when practical.

Release decisions:

- **Draft:** Design or scientific inputs are still provisional, or material review checks have not been completed.
- **Needs revision:** An applicable requirement fails. Record the defect and remedy.
- **Figure QC passed; integration pending:** Scientific, visual, and technical figure checks pass; full manuscript placement has not been verified.
- **Integrated and checked:** Figure checks pass and the actual manuscript builds and has been visually inspected. State separately whether this was local or on Overleaf. If Overleaf execution was required but unavailable, keep that requirement explicitly pending.

After a change, revisit the checks it can affect. A label edit can affect clipping, font rendering, and caption consistency; a width change can affect every final-size readability check; a data change requires renewed scientific review. Earlier passing records must not be presented as validation of a newer unreviewed export.

## F. Transparent PNG and hybrid TikZ checks

| Check | Acceptance condition |
| --- | --- |
| Asset identity | The illustration depicts the intended object without suggesting unsupported functionality, tested deployment, or measured observations. |
| Actual transparency | Decoded PNG contains visible content and meaningful alpha/transparency. An RGBA file with alpha 255 everywhere or a painted checkerboard does not pass. |
| Edges and silhouette | Light, gray, dark, and intended-background inspection finds no distracting halo, fringe, remnants, clipped structures, or erased highlights at the relevant viewing size. |
| Placement resolution | Effective ppi uses native pixel dimensions and the same placed canvas/crop dimensions; it exceeds the applicable venue threshold. Upsampled pixels are not counted as recovered detail. |
| Asset consistency | Related objects share a coherent perspective, light direction, saturation, and visual weight; identical components reuse accepted bytes. |
| Editable semantics | Labels, mathematics, arrows, stage containers, panel labels, and legends are native TikZ/vector elements, not baked into the illustration. |
| Anchors and ports | Image padding and aspect ratio are accounted for; physical connectors attach to deliberate named ports and service arrows attach to the intended stage. |
| Layer order | Group fills do not cover the PNG; transparent pixels reveal the intended background; connectors do not disappear beneath objects or cross unrelated content. |
| Portability | The `.tex` resolves all PNGs with portable, case-correct paths; the example or figure builds without an undocumented online tool/API or shell-escape dependency. |
| Origin record | Supplied/extracted/generated origin, original file, hash, and processing history are recorded. Provider/model/prompt are recorded when known, otherwise explicitly unknown. |
| Rebuild scope | The figure rebuilds from retained PNGs and TikZ. A saved generative prompt alone is not claimed to reproduce identical bitmap output. |
| Delivery profile | Alpha/layered masters are preserved; any required submission flattening is applied to a separate derivative and visually rechecked without silently rasterizing vector labels. |
| Disclosure | Illustrative content and any required generative-image disclosure follow the actual target venue's current policy. |

Run `scripts/inspect_png_asset.py` for mechanical alpha and resolution checks, then inspect its diagnostic composite. A mechanical `PASS` is not final artistic, scientific, licensing, or publication approval. Record any restricted use, such as an asset that is acceptable on the selected pale background but needs cleanup for a dark-background figure.

## G. Evidence, template adaptation, and rendered panel checks

Adapted from the pinned Nature Skills workflow; see [attribution and local decisions](nature-skills-english.md).

| Check | Acceptance condition |
| --- | --- |
| Figure question | The supported message and necessary evidence are stated; the figure does not manufacture a causal or mechanistic claim. |
| Panel necessity | Each panel contributes a distinct interpretation, comparator, control, or limitation; redundant encodings are justified or consolidated. |
| Reuse level | Direct reuse, structural adaptation, style-only adaptation, or new construction is recorded where a template is used. |
| Field mapping | Measurements, identifiers, units, groups, replicates, uncertainty, and category order map explicitly to the intended input. |
| Transformation guards | Domains, denominators, finite ranges, interpolation order, and missing-value handling are valid; exclusions/sampling have stated rules and counts. |
| Pairing and uncertainty | Matched units remain matched; comparable aggregate panels use the intended uncertainty definition with correct observational units. |
| Final geometry | Comparable plot/stage boundaries are measured after final layout; shared edges, dimensions, gutters, and label positions meet the declared tolerance or specific exception. |
| Scale-aware text | Glyph sizes, mathematical indices, crop bounds, and manuscript scaling meet the active journal profile; source font settings alone are insufficient. |
| Collision review | Each panel and the assembled figure are checked for overlapping text, text/line intersections, data/interval clearance, clipping, and ambiguous image overlays. |
| Caption truthfulness | Panel order, `n`, uncertainty, terminology, tests, source-data availability, and any attribution statement match the delivered artifact and evidence. |
| Delivery class | Main-figure, supplementary, Extended Data, preview, and editable-source files follow their respective stage/profile requirements. |

Use about 1.5 PDF pt (0.53 mm) as a local alignment tolerance when no more appropriate criterion is specified. Measure data rectangles for plot alignment and visible outer bounds for spacing. Do not require a two-row spanning panel to equal one small panel's height or treat a colorbar as an equivalent scientific panel. Document the affected panel/check and reason for each intentional exception.

For a complex multipanel figure, add this table to its QC record:

| Panel | Evidence role/source | Observational unit and n | Summary/uncertainty | Geometry measurement/exception | Collision review | Result |
| --- | --- | --- | --- | --- | --- | --- |

Record the artifact revision, final placement dimensions, and method/tool used for each measurement. Manual review and automated measurement are separate evidence. A missing dependency, raster-only export without measurable geometry, or unavailable script must be reported as unverified rather than an automated pass. Revisit only the checks affected by new edits; do not use a stale report for a changed export.

## H. Framework contract and candidate review

Adapted from the pinned Framework Figure Studio package; see the [English guide and local decisions](framework-studio-english.md).

| Check | Acceptance condition |
| --- | --- |
| Evidence and scope | Primary modules, internal operations, labels, and relationships trace to the target work; assumptions remain identifiable. |
| Semantic versus visual representation | Boxes, illustrations, labels, groups, and caption-only details preserve the source's scientific roles. Internal control IDs do not appear as accidental labels. |
| Input and endpoint accuracy | Each edge has valid endpoints and represents the actual producer, consumer, transformation, or relationship. Required ambiguous relations remain unresolved issues rather than silently omitted facts. |
| False-relay prevention | No carried item passes through a non-consuming/non-routing module solely for layout convenience. |
| Direction and multiplicity | Direction, conditions, feedback, repeated instances, subsets, and compressed connector families agree with the evidence. |
| Connector meaning | Data, control, dependency, grouping, and callout semantics remain distinguishable; decorative layers do not imply additional edges. |
| Operation location | Core operations appear in the correct module; an output picture or generic title does not replace a scientifically essential step. |
| Overview and detail | Insets add distinct supported information, preserve a recognizable parent, and avoid misleading duplication of a full process. |
| Visible text | Required English labels and mathematical symbols are complete, correct, and readable in the export, not merely retained in hidden metadata. |
| Caption burden | Caption definitions and qualifications match the actual figure without compensating for incorrect topology or missing essential distinctions. |
| Preference and revision lineage | Requested features carry into the current candidate; IDs, prompts if used, assets, and outputs refer to the correct versions. |
| Final construction | The delivered master is editable as represented; exploratory generated bitmaps are identified, and accepted PNG components retain provenance. |

Exploratory candidates may retain useful design features while their issues are logged. A final scientific failure cannot be averaged away by an aesthetic score. Classify issue severity separately from ease of repair and verify the changed export before closing the issue.

## I. Animated presentation figure checks

Use the [animation workflow](animated-presentation-figures.md). No animation was generated or certified merely by adding this checklist.

| Check | Acceptance condition |
| --- | --- |
| Static foundation | The complete static graph passes relevant scientific and visual checks before motion is added. |
| Timeline meaning | Ordering, parallelism, repetition, and direction match the intended explanation; illustrative timings are not presented as measured latency or throughput. |
| Route eligibility | An upstream exporter, if used, accepts the actual supported scene; custom animation is identified as a separate implementation. |
| Source invariants | Unanimated geometry, labels, view, and PNG bytes remain stable; intended changes are documented. |
| Direction and arrival | Motion follows the source-to-target geometry, including bends, return paths, branches, and merge points; labels appear at meaningful stages. |
| Slide readability | Text, path contrast, arrowheads, and moving indicators remain legible at the occupied slide size and preview scale. |
| Layer and alpha integrity | Motion does not obscure labels or nodes; PNG edges, GIF background compositing, palette reduction, and transparency behave as intended. |
| Encoded properties | Actual dimensions, duration, frame timing/count, format, loop behavior where applicable, and size agree with the declared export plan or documented encoder behavior. |
| Phase inspection | A labeled contact sheet covers opening, key changes, complete state, hold, and ending/reset, including relevant transient states. |
| Motion inspection | The exact encoded file is played at normal speed; no unintended freeze, jump, wrong direction, jitter, or confusing loop boundary remains. A contact sheet alone does not pass this check. |
| Replay and holds | Speaker pacing, hold duration, and reset are intentional. Duplicate frames are interpreted against the declared timeline rather than universally rejected. |
| Static and reduced-motion access | A complete static fallback is available; controls and reduced-motion behavior are tested where implemented. Important meaning does not depend solely on movement or color. |
| Target integration | The actual presentation application/version and slide-show mode have been tested, including slide transitions and local assets; unavailable tests remain explicitly pending. |
| Recoverable delivery | Editable source, retained assets, timeline, requested media, static fallback, and QC record correspond to the same revision. |

Record checks as `Pass`, `Fail`, `Not checked`, or `N/A` with a reason and artifact/time evidence. Use `Draft` or `Needs revision` for incomplete or failed checks. `Animation QC passed; integration pending` requires applicable artifact checks to pass, including playback. `Integrated and checked` additionally requires the actual target presentation to be inspected. An upstream preset's historical `user-approved` field is not local review evidence.

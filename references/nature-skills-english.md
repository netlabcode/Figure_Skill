# Nature Skills: English adaptation for manuscript figures

Adapted on 22 December 2026 from the `nature-figure` module in [Yuan1z0825/nature-skills](https://github.com/Yuan1z0825/nature-skills), revision [`4924448ea5bead6c0727f2bd28adf98a16cc32b1`](https://github.com/Yuan1z0825/nature-skills/tree/4924448ea5bead6c0727f2bd28adf98a16cc32b1/skills/nature-figure). Attribution: Yuan1z0825 and the nature-skills contributors. This is a selective English adaptation, with local changes for LaTeX, Overleaf, TikZ, and transparent-PNG composition; it is not a translation or installation of the entire repository.

The pinned root license is Apache-2.0. Its unmodified text is retained in [nature-skills-LICENSE.txt](upstream/nature-skills-LICENSE.txt). [The provenance record](upstream/nature-skills-provenance.json) records source paths, revision, hashes, and adaptation scope. This notice applies to the adapted upstream guidance; it does not relicense the user's manuscript figures or separately owned images.

## 1. Establish the scientific purpose before choosing a template

Plan the figure around a supported scientific statement. A useful brief states the question, the evidence needed to answer it, and the limits of what can be concluded. A descriptive figure may explain a system without claiming an improvement or causal mechanism.

For new or substantially redesigned figures, record a concise brief with these fields:

```text
Figure ID and manuscript role:
Scientific question:
Supported message, or provisional message awaiting evidence:
Scope and limitations:
Target journal, article type, and submission stage:
Figure class: main / supplementary / Extended Data / graphical abstract
Physical width and height:
Construction: plotting source / TikZ / hybrid PNG + TikZ
Primary evidence and necessary comparators:
Panel map: panel -> question -> evidence role -> source -> intended encoding
Replicate unit, sample size, summary, and uncertainty:
Approved terminology and category/color mapping:
Asset origins and scientific-image processing:
Export formats and checks required:
Unresolved inputs or assumptions:
```

Use available context to fill the brief. Ask only about unresolved choices that change meaning, scope, or compatibility. A brief is a specification for the artifact, not an automatic extra approval step. A narrow label edit usually needs only a brief update to the existing specification.

Group data by the claims they support rather than assigning one figure to each input table. One table can support several different questions; several tables may be necessary for one figure. Never create an unsupported causal statement to make a figure sound stronger.

## 2. Give panels complementary jobs

Use one major scientific question per figure as a planning default. Select the smallest useful set of panels; the number of available datasets or metrics does not determine the panel count.

| Panel role | Purpose |
| --- | --- |
| Setup or schematic | Identify the system, intervention, comparison, or experimental arrangement |
| Representative example | Show what the phenomenon looks like in a traceable instance |
| Primary quantitative result | Present the evidence that directly answers the main question |
| Comparator or control | Establish whether a credible alternative explains the result |
| Decomposition | Show which components or conditions contribute to the result |
| Independent validation | Check the conclusion with another relevant measurement or evidence type |
| Sensitivity or boundary | Show how the conclusion changes with assumptions or conditions |
| Limitation or failure case | Make a conclusion-changing exception visible |

Panel letters denote reading order, not fixed functions. Panel `a` does not always need to be a schematic. Allocate space according to interpretive importance and the room needed to judge the evidence; an intentionally larger main panel can coexist with well-aligned smaller supporting panels.

Use a short necessity test: what information would be lost if this panel were removed? If it contributes only another view of the same ranking, merge it or move it to supporting material when that remains within the requested scope. Do not hide a negative result or control that changes the conclusion. Suggest manuscript restructuring outside the authorized figure scope rather than silently moving results.

Useful arrangements include:

- **Numerical comparison:** aligned quantitative panels with shared terminology and scale conventions.
- **Schematic plus validation:** a workflow or device explanation beside the measurements needed to assess it.
- **Image plus quantification:** representative empirical images linked to calibrated measurements and raw-image provenance.
- **Mixed evidence:** an asymmetric arrangement combining schematic, images, heatmap, and quantitative evidence.

Across figures, avoid repeatedly answering only whether a method performs well. Later figures can address generality, sensitivity, mechanism, efficiency, or limitations when those questions are supported by the actual study.

Apply this planning method to the [fifteen-figure reference library](reference-index.md). The repository adaptation adds an evidence-based planning layer; it does not replace those local examples or their domain-specific provenance.

## 3. Choose how much of a template to reuse

| Reuse level | Appropriate when | What to retain |
| --- | --- | --- |
| Direct reuse | The scientific meaning, data schema, transformations, and rendering tool all match | Verified processing and layout, with the required input/label changes |
| Structural adaptation | The scientific question and data dimensionality match, but the schema differs | Layout and processing after explicit field mapping and transformation checks |
| Style-only adaptation | Appearance is useful but statistics, dimensionality, or purpose differ | Typography, spacing, palette, marks, and legend conventions |
| New construction | The reference answers a different question or would require replacing its scientific logic | Only the relevant design lessons |

Before adapting plotting code, record the mapping between input fields and their roles: measurement, identifier, group, unit, replicate, weight, uncertainty, and category order. A script that renders its demonstration data is not automatically valid for a new dataset.

Inspect inherited transformations:

- Logs need positive inputs, or an explicitly justified alternative transformation.
- Ratios need a valid denominator and a stated zero-denominator treatment.
- Min-max scaling needs a nonzero finite range; standardization needs a valid nonzero spread.
- Interpolation needs ordered coordinates and an explicit policy for duplicate positions. Reorder coordinates and dependent values together.
- Density estimation, binning, and smoothing need suitable support and documented choices.
- Correlations, clustering, and statistical comparisons need appropriate missing-data handling and a scientifically valid observational unit.

Use all relevant supplied observations by default. Do not drop rows or sample data simply to make a cleaner figure. If filtering or sampling is part of the requested analysis, record the rule, before/after counts, and seed where relevant. For dense displays, consider rasterizing only the dense marks or using an explicitly defined density/aggregation view while preserving the full input.

A different encoding does not automatically add evidence. For example, converting a repeated heatmap to z-scores changes its interpretation; do that only when deviation from a reference is the intended question, not to manufacture novelty between panels.

## 4. Make the statistics visible and consistent

For every quantitative panel, identify the observational unit and summary statistic. Distinguish subjects, devices, events, datasets, seeds, folds, repeated runs, and technical measurements. Repeated observations of one unit are not automatically independent samples.

When measurements are matched, preserve pairing. A paired-difference plot or connected observations may communicate within-unit changes more accurately than separate marginal distributions. Do not replace a paired analysis with an unpaired summary merely because a template expects separate groups.

Use the same uncertainty definition for panels that invite direct comparison, or explain the difference. Check each panel; one error-bar call somewhere in a script does not establish consistent coverage. Define SD, SE, confidence intervals, quantiles, or ranges explicitly. Add significance annotations only when supported by an appropriate supplied or authorized analysis.

For model evaluations, record relevant split definitions, seed/fold counts, metrics, baseline definitions, and whether uncertainty describes random runs or independent datasets. The figure should not imply population-level confidence from seed variation alone.

Choose scales to fit the scientific encoding. Preserve zero for ordinary bar-length comparisons unless a justified, clearly identified exception applies. Line/scatter limits may focus on a relevant range. Use sequential color for ordered magnitude and diverging color around a meaningful reference; do not normalize each heatmap column independently when the reader needs comparable absolute values.

## 5. Compose and audit at the final physical size

Use a consistent font system, restrained palette, and one stable condition-to-color mapping. Highlight the important evidence without making a competing result hard to see. Keep neutral references legible; color hierarchy must not become evidence suppression.

Prefer direct labels or a shared legend where they reduce eye movement. Keep canonical names intact; automatic title-casing can damage identifiers and model names. An inset, colorbar, or dedicated legend area is a deliberate layout choice, not a mandatory extra panel.

### Measure the right geometry

For comparable plots, check the final rendered **data/plot rectangles**, after fonts, legends, and layout engines have settled. For outer clearance, use the bounding boxes of ticks, labels, legends, and other visible content. A wider tick label does not necessarily mean that the plotting area is misaligned.

For repeated TikZ stages or image panels, compare their actual stage boundaries or visible content areas, as appropriate. A transparent PNG's rectangular canvas can be larger than its visible silhouette; do not align equipment by empty padding alone.

Use the following as a local measurement convention, adapted from the upstream audit:

- Approximately **1.5 PDF points**, or **0.53 mm**, tolerance for intended shared edges, equal dimensions, repeated gaps, and panel-label anchors at final size.
- Equal-span comparable panels should have equal rendered widths/heights where the layout intends equality.
- A panel spanning two rows aligns with their combined outer boundaries; it does not need the height of either small panel.
- Insets, colorbars, and deliberately larger panels require narrowly stated exceptions or separate comparison groups.
- Record any exception and its purpose rather than increasing the tolerance for the entire figure.

This tolerance is a local QC convention, not a Nature or IEEE requirement. It does not justify distorting a fixed-aspect image or violating a scientific scale.

### Check the final export, not just the source settings

Inspect each panel and the full composition for text/text collisions, text crossing a line or uncertainty mark, clipping, and ambiguous image overlays. Place quantitative annotations beyond the relevant data and interval bounds. Move labels rather than hiding observations with opaque patches.

Check actual PDF text sizes, including mathematical scripts. Source font sizes, font x-height, crop bounds, and manuscript scaling can all affect readability. Use the active journal profile; do not impose an upstream 5 pt threshold on every manuscript or treat a small subscript as proof that all ordinary text is that size.

Recheck affected geometry after changes to labels, fonts, data, error bars, layout, or placement size. Associate measurements with the final file/revision. Tool-generated overlays are diagnostic artifacts, not publication figures. A missing or inapplicable geometry tool is `Not checked` or a reasoned `N/A`, never a claimed automated pass.

The upstream auditors were not imported into this skill. Use the existing tools and measured/manual checks available in the current environment; adopt additional audit code only after inspecting its license, dependencies, behavior, and test coverage. Do not reference an unavailable upstream command as if it were installed locally.

## 6. Write a self-contained English caption

A useful caption contains a short overall title, panel descriptions in reading order, definitions of symbols/encodings, and the statistical information needed to interpret the evidence. Describe visible content in the present tense and processing performed in the past tense where natural.

For quantitative panels, include as applicable:

- Exact sample size and what `n` counts, including replicate definitions.
- Center statistic and interval/error-bar meaning.
- Comparisons, tests, multiplicity correction, and how significance is displayed.
- Units, category meanings, abbreviations, and relevant exclusions.
- Source-data availability, but only when the referenced data file is actually supplied.
- Attribution or permission wording only when accurate and supported.

Preserve the target journal's caption conventions. Do not insert literal `Fig. N |` inside a LaTeX `\caption` when the class supplies numbering and punctuation. Do not infer a universal Nature Portfolio legend word limit from a Nature Communications sample or another subjournal. Check the current journal, article type, and submission stage before enforcing a numerical limit.

Caption structure adapted from a corpus is writing guidance, not an official journal requirement. A caption should explain how to read the figure without repeating the entire Results discussion.

## 7. Keep generated imagery bounded and editable

Use AI for an explicitly defined component or concept draft, with a stated audience, message, required entities, relationships, and exclusions. Do not ask an image model to invent a final scientific mechanism from an entire manuscript.

For this workspace, the preferred precise-diagram route remains [transparent PNG components inside native TikZ](hybrid-png-tikz.md). Keep critical labels, math, connectors, and measured data in deterministic editable layers. Save accepted component bytes and metadata, because a prompt alone does not deterministically reproduce a generative output.

Distinguish internal design usefulness from submission eligibility. Check the current target venue's AI, image-integrity, disclosure, and asset-rights requirements when preparing generated imagery for submission. If unresolved, describe it as an internal concept draft with submission eligibility unverified. Do not describe an AI output or realistic illustration as measured evidence.

No OpenRouter integration, provider credentials, API calls, global installation, or automatic update hook is required by this adaptation.

## 8. Local decisions and departures from upstream

| Upstream feature or convention | Local adaptation and reason |
| --- | --- |
| Figure contract and claim-first panel design | Adopted as a concise artifact brief and evidence map |
| Complementary panel roles and necessity test | Adopted; preserve conclusion-changing controls and limitations |
| Four template-reuse levels and transformation guards | Adopted for plotting code and reference-driven design |
| Mandatory initial Python/R question and saved default | Adapted: honor the user/existing project, otherwise choose a suitable available tool; ask only when the choice materially matters. No global preference file is changed |
| Exclusive Python/R rendering and QA route | Not adopted as a blanket rule: Python/R plots, TikZ assembly, PNG components, and Poppler/PyMuPDF inspection can form one reproducible workflow |
| Mandatory confirmation of every schematic brief | Not adopted: proceed within the authorized task using documented assumptions; clarify material scientific ambiguity |
| SVG as universal primary output | Adapted: retain the native editable master and use PDF for normal LaTeX inclusion; add SVG when useful or required |
| Final-geometry alignment and collision audits | Adopted as measurable QC objectives; upstream scripts are not represented as locally available |
| Nature-specific dimensions and small text | Restricted to a verified Nature profile; do not overwrite IEEE defaults or accepted manuscript styling |
| Large demonstration canvases and font sizes | Not treated as final-print recommendations; use physical export dimensions and actual placement scale |
| Automatic tight y-limits | Rejected as a universal rule because it can misrepresent bar-length comparisons |
| Mandatory one accent, one bend, fixed legend/box counts | Treated as optional simplification heuristics; source semantics and readability govern |
| Every agent must be a loop; retrieval must be an internal tool call | Apply only when supported by the actual implementation; fixed pipelines and external retrieval can be valid |
| Third-party `figures4papers` art/code | Not copied into the reference library; its separate notice does not establish unrestricted reuse rights |
| Corpus-specific captions and source-data boilerplate | Adapted to accurate English captions and actual data availability, not automatic claims |

The upstream `design-theory.md` contains general/demo suggestions that differ from its more specific Nature production guidance. This adaptation resolves such conflicts through current journal instructions and scientific fidelity, rather than treating all repository statements as one universal standard.

## 9. Source record and maintenance

Principal source files at the pinned revision:

| Source under `skills/nature-figure/` | Adapted content |
| --- | --- |
| `SKILL.md` | Workflow routing and rendered review priorities |
| `references/figure-contract.md` | Scientific question, brief, evidence hierarchy |
| `references/multipanel-evidence-architecture.md` | Complementary panels and figure-level argument |
| `references/asset-adaptation.md` | Reuse levels, field mappings, transform/data guards |
| `references/qa-contract.md` | Panel measurements, collisions, uncertainty, final-scale review |
| `references/figure-legend-conventions.md` | Self-contained captions and terminology |
| `references/design-theory.md` | Selective composition/color ideas; conflicting defaults qualified |
| `references/vector-schematic-workflow.md` and `vector-schematic-style-rules.md` | Exact components/flows, deliberate routing, editable structure |
| `references/ai-graphical-abstract-workflow.md` | Bounded generation, evidence limits, provenance |
| `references/nature-article-requirements.md` | Journal/stage distinction; numerical rules checked separately |
| `references/backend-selection.md` | Respect existing tools; upstream mandatory gate intentionally adapted |

The upstream vector workflow credits FigGenie, and its asset-adaptation guide acknowledges academic-figure-skill. These are upstream acknowledgements, not claims that their repositories were independently reviewed or installed here.

For a later update, retrieve the relevant files at an explicit revision, compare the changes, recheck official journal requirements, and update the provenance record. Preserve this adaptation's local decisions and the user's accepted figures. Do not automatically synchronize an upstream installer into this workspace.

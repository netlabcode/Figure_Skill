# Provenance of this skill's guidance and library

Maintenance record. Not needed to make a figure; read it when updating the skill, checking licences, or re-reviewing an upstream source.

## Reference figure library

Fifteen figures from eight manuscript folders listed in the author's local `source_references.txt` (kept out of the public repository; the mappings are in `source-manifest.json`), imported on 22 December 2026 with `scripts/import_reference_figures.py`. Mappings are in [source-manifest.json](source-manifest.json); hashes and measurements are in [extraction-report.json](extraction-report.json) and each example's `provenance.json`. The original manuscript folders were read only.

| Source key | Figures | Notes |
| --- | --- | --- |
| soar | Fig. 1 | TikZ master and dependencies copied |
| tsg | Figs. 1-3 | Fig. 1 raster JPEG; Figs. 2-3 TikZ with shared style |
| jjcit | Fig. 1 | PDF only |
| geothermal | Figs. 1-2 | PDF; transparent PNGs reconstructed from image/soft-mask pairs |
| trace | Figs. 2-3 | PDF only |
| supergrid | Fig. 1 | Matplotlib PDF |
| gentp | Figs. 1-3 | Fig. 1 inline TikZ cropped from compiled `main.pdf`; Figs. 2-3 Matplotlib |
| wampac | Figs. 1-2 | Fig. 1 Matplotlib; Fig. 2 inline TikZ cropped from compiled `main.pdf` |

The source paths are absolute paths on the author's machine. The importer only needs them to refresh the library; the skill itself uses the copies under `references/examples/`.

## Local workflow sources

Workflow principles were adapted from two local files, inspected on 22 December 2026:

- `C:\Users\ThinkPad\remote-orchestration\create-publication-figures\SKILL.md`
- `C:\Users\ThinkPad\remote-orchestration\create-publication-figures\references\review-lessons.md`

They are provenance records, not runtime dependencies. Inherited principles: semantic accuracy, editable construction, deliberate connection routing, review at final size, and verification after manuscript integration.

## Upstream skills adapted in English

| Upstream | Pinned revision | Local adaptation | Record and licence |
| --- | --- | --- | --- |
| `Yuan1z0825/nature-skills` | `4924448ea5bead6c0727f2bd28adf98a16cc32b1` | [nature-skills-english.md](nature-skills-english.md) (departures in section 8) | [provenance](upstream/nature-skills-provenance.json), [licence](upstream/nature-skills-LICENSE.txt) |
| `c-narcissus/paper-framework-figure-studio-pro` | `77557418b4ca8c24fa8961206bf9b8f7f6d030e1` | [framework-studio-english.md](framework-studio-english.md) | [provenance](upstream/framework-studio-provenance.json), [licence](upstream/framework-studio-LICENSE.txt) |
| `yizhiyanhua-ai/fireworks-tech-graph` | `8a6972ba36959aaf3e7d6803fe6fb560f86aa823` | [animated-presentation-figures.md](animated-presentation-figures.md) | [provenance](upstream/fireworks-tech-graph-provenance.json), [licence](upstream/fireworks-tech-graph-LICENSE.txt) |

These are documentation adaptations only: no upstream executables, providers, update hooks, or media libraries were installed, and upstream third-party examples are not part of this library. The clones used for review were removed from the skill package on 22 December 2026; re-clone the pinned revision to re-review.

## Local assets added in version 0.5

- `assets/figstyle.tex`: house TikZ style, derived from the TSG `figstyle.tex` with text sizes raised for final-size readability.
- `assets/mplstyle/manuscript.mplstyle` and `scripts/plot_template.py`: plotting defaults and a grouped-bar template patterned on GenTP Fig. 3.
- `scripts/check_pdf_figure.py`: mechanical PDF QC, generalising the measurements the importer already recorded.
- Demo outputs (`assets/figstyle-demo.*`, `assets/plot-template/plot-demo.*`) are illustrative and use no research data.

## Change log

- **0.5 (22 Dec 2026):** imported the six remaining requested figures (inline-TikZ support in the importer); added house TikZ style, Matplotlib style, plot template, and PDF checker; PNG inspector reports visible-object width and padding; provenance moved here; SKILL.md restructured around a quick-start path; review caches and duplicate Overleaf zip removed; evals added.
- **0.4 (22 Dec 2026):** framework and animation workflows added.

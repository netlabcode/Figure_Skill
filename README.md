# Figure_Skill: `create-latex-figures`

A Claude skill for creating, redrawing, and checking figures in LaTeX/Overleaf manuscripts. It covers TikZ method and architecture diagrams, Matplotlib plots and maps, multipanel figures, and hybrid TikZ + transparent-PNG equipment diagrams. It can also derive animated versions of a figure for presentations.

The skill puts scientific accuracy first, designs at the final printed size, keeps masters editable, and requires an honest quality-control record. Every check is marked pass, fail, or not checked; nothing is assumed.

## Install

Clone into your Claude skills folder under the skill's name:

```bash
# Claude Code, personal skills
git clone https://github.com/netlabcode/Figure_Skill.git ~/.claude/skills/create-latex-figures
```

Or copy the folder into a project's `.claude/skills/create-latex-figures/`. The skill triggers on requests such as "redraw my method figure in TikZ for an IEEE paper", "make a single-column bar chart from this CSV", or "check this figure before submission".

## What's inside

| Path | Contents |
| --- | --- |
| [`SKILL.md`](SKILL.md) | The skill: rules, a 7-step quick start, and the detailed workflow |
| [`references/`](references/) | Quality-control checklists, publication standards, design lessons, framework and animation guides, upstream adaptations, provenance |
| [`references/examples/`](references/examples/) | 15 reference figures from eight manuscripts: originals, previews, caption blocks, available TikZ sources, measurements ([index](references/reference-index.md)) |
| [`assets/figstyle.tex`](assets/figstyle.tex) | House TikZ style: Okabe-Ito palette, an 8–9 pt text scale, a fixed line meaning per style; [demo](assets/figstyle-demo.png) |
| [`assets/mplstyle/manuscript.mplstyle`](assets/mplstyle/manuscript.mplstyle) | Matplotlib defaults: exact final size, Type 42 fonts, accessible colours |
| [`assets/hybrid-template/`](assets/hybrid-template/) | Working TikZ + transparent-PNG example with its QC record |
| [`scripts/check_pdf_figure.py`](scripts/check_pdf_figure.py) | PDF check at placement size: smallest text, fonts (incl. Type 3), raster ppi, margins |
| [`scripts/plot_template.py`](scripts/plot_template.py) | Grouped bar chart from a tidy CSV, with units shown, error definition, and build record |
| [`scripts/inspect_png_asset.py`](scripts/inspect_png_asset.py) | Alpha, padding, and effective-ppi checks for PNG components |
| [`scripts/import_reference_figures.py`](scripts/import_reference_figures.py) | Adds reference figures from manuscript folders (file or inline TikZ) with hashes |
| [`evals/evals.json`](evals/evals.json) | Test prompts for evaluating the skill |

## Using the tools directly

```bash
pip install pymupdf pillow matplotlib

# Check an exported figure at single-column (88.9 mm) placement
python scripts/check_pdf_figure.py figures/fig01.pdf --placement single

# Bar chart from CSV columns group,series,unit,value
python scripts/plot_template.py data.csv --out figures/fig03.pdf --ylabel "Score" --error sd

# Inspect a transparent PNG placed 40 mm wide
python scripts/inspect_png_asset.py illustrations/plant.png --width-mm 40 --require-alpha
```

The TikZ demo and hybrid example build with `latexmk -pdf` (or `pdflatex`) and need no shell escape. Poppler (`pdftoppm`, `pdffonts`) is optional but useful.

Thresholds such as 88.9 mm columns, an 8 pt target, and 300 ppi are provisional IEEE-oriented defaults. Replace them with your journal's actual requirements.

## Provenance and licences

See [`references/provenance.md`](references/provenance.md). Parts of the guidance are English adaptations of three upstream skills: `Yuan1z0825/nature-skills` (Apache-2.0), `c-narcissus/paper-framework-figure-studio-pro` (MIT-0), and `yizhiyanhua-ai/fireworks-tech-graph` (MIT). Each is pinned to a revision, and its licence text is kept in [`references/upstream/`](references/upstream/). No upstream code is bundled.

The reference figures in `references/examples/` come from the author's own manuscripts and are included as design examples. They are not licensed for reuse in other publications.

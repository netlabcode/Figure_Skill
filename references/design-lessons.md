# Design knowledge distilled from the reference figures

Read alongside the [reference library](reference-index.md). These are observed patterns and local working conventions. The separate [standards](publication-standards.md) file identifies publisher requirements.

For claim-first panel planning, statistical/template adaptation, English captions, and measured panel QA, also read the [Nature Skills English adaptation](nature-skills-english.md). Its role is complementary to the fifteen local figure examples; neither source imposes a universal visual theme.

## Select a pattern by the communication problem

| Communication problem | Best starting reference | Transferable structure |
| --- | --- | --- |
| Explain a physical system and an analytical workflow together | SOAR 1 | Infrastructure column plus grouped processing stages and explicit review paths |
| Make physical devices recognizable | TSG 1; Geothermal 1 | Consistent equipment cutouts with native labels, ports, and a relationship legend |
| Explain a short serial method | TSG 2 | Numbered cards, one reading direction, equal widths, short links |
| Explain branching, rejection, or deferred operations | TSG 3 | Main stack plus secondary side path and labeled grouping |
| Explain two branches that merge | JJCIT 1; TRACE 3 | Shared input, parallel blocks, explicit merge, one downstream decision/output |
| Define a system boundary | Geothermal 1 | Outer boundary, internal stages, external exchanges, comparison conditions |
| Compare categories using common components | Geothermal 2 | Repeated panel grammar, aligned destinations, controlled differences |
| Show a high-level workflow and internal mechanism | TRACE 2 + 3 | Separate overview/detail figures with consistent vocabulary and palette |
| Summarize problem, method, transfer, and evidence in one overview | GenTP 1 | Role-labelled groups read left to right, one feedback style, a subordinate evidence strip |
| Explain architectural tiers and a control loop | WAMPAC 2 | Stacked bands, circled step numbers the caption can cite, a behavioural inset |
| Compare methods on a few cases with run-to-run spread | GenTP 3 | Zero-based grouped bars, whiskers defined in the caption, individual runs, legend outside the data |
| Locate a system or study area | WAMPAC 1; SuperGrid 1 | Geography-led aspect ratio, neutral context layer, one strong colour for the studied network |
| Show a before/after result in space | GenTP 2 | Identical map frames, one reserved highlight colour, panel titles that state the content |

## Working design standard

1. **Semantic structure first.** Draft a list of nodes, relationships, conditions, and grouping boundaries before selecting imagery. Distinguish observed signals, physical transfers, computational transformations, and administrative actions.
2. **Three levels of visual hierarchy are usually enough.** Group/panel heading, component/step title, then brief supporting detail. Source examples use both serif and sans-serif fonts; choose one coherent family compatible with the manuscript, with appropriate mathematics.
3. **Use illustrations selectively.** Realistic equipment belongs to physical entities. Equations, operations, datasets, and decision logic generally work better as native vector content. A realistic object should answer "what is this?" without competing with "what happens next?"
4. **Preserve vector semantics.** Use transparent PNGs for isolated equipment; use TikZ for labels, arrows, groups, legends, decision branches, and panel identifiers. The assembled PDF is hybrid artwork, not fully vector.
5. **Plan routes before filling boxes.** Reserve at least one clear corridor for side branches. Attach to named ports or native shape anchors. Do not route a long connector through an unrelated card merely because its geometry is convenient.
6. **Assign colors to meaning, not decoration.** Reuse a color for the same category across a figure set. Use pale fills and darker strokes/text. The TSG style uses an Okabe-Ito palette, but a palette alone does not guarantee adequate contrast or distinguishability; use labels and redundant encodings.
7. **Use a consistent spacing rhythm.** A 2 mm grid, 1.5-2.5 mm node padding, 5-8 mm gaps, and approximately 0.5-0.8 pt strokes are useful starting conventions for diagrams at final size. They come from source styles and engineering judgment, not a journal rule. Increase room for labels and arrowheads as needed.
8. **Repeat structure in comparison figures.** Shared equipment scale, title position, panel height, and label baselines allow the reader to notice actual differences. Reuse the same PNG file rather than generating a subtly different version of the same object in every panel.
9. **Separate overview from detail when density grows.** TRACE's paired workflow/architecture figures illustrate how an overview can remain readable while another figure carries equations. Do not squeeze a full technical specification into one thumbnail.
10. **Keep qualifications visible at the right level.** Schematic data must be identified as schematic; illustrative equipment must not imply measured deployment. Put domain caveats in the caption or manuscript when they would overload the image, without removing the underlying distinction.

## Plots and maps from the library

11. **Export at the final size.** All four Matplotlib PDFs in the library are rescaled in the manuscript (0.51x to 1.29x), so their text sizes are accidents of the export. Set `figsize` to the placement in millimetres and include at 100 %; `assets/mplstyle/manuscript.mplstyle` and `scripts/plot_template.py` do this.
12. **Embed TrueType, not Type 3, fonts.** Three of the four Matplotlib PDFs (SuperGrid 1, GenTP 2, GenTP 3) embed DejaVu Sans as Type 3 because `pdf.fonttype` was left at its default; WAMPAC 1 embeds its STIX fonts as TrueType (Type 0), which is the pattern to follow. Use `pdf.fonttype: 42` (set in the style file).
13. **Say what the whiskers mean, and show the units when n is small.** GenTP 3 states "three seeds; whiskers span seeds". With so few units, overlay the individual values rather than letting a bar imply a distribution.
14. **Demote map context.** Basemaps and existing networks work as a light neutral layer; the studied system takes the strongest colour and line weight, and status or category also uses dash or marker shape.

## Avoid inheriting accidental defects

- An attractive large preview does not validate readability at `.82\textwidth` or `.95\columnwidth`. Measure the final scale with `scripts/check_pdf_figure.py`. SOAR's dense small labels, TRACE's scaled overview, and the 5-6 pt labels in the GenTP 1 and WAMPAC 2 inline figures are reminders to simplify supporting copy before shrinking type.
- Do not adopt the TSG raster architecture as the preferred master format. Reconstruct its topology with editable vector annotations and isolated equipment assets.
- A PDF can contain raster images, editable text, outlined text, or all three. Inspect its contents before describing it as vector or editable.
- A source comment saying "verified" is historical evidence only. Test the actual artifact and target placement that will be delivered.
- Transparent-background pixels do not guarantee a clean cutout. The recovered plant component has fine edge residue visible against dark backgrounds; it is useful as a workflow reference but needs an edge-quality decision for each final composition.
- The source examples use different dashed-line conventions. Define semantics within a figure and maintain them across the manuscript; never transfer a line style with an unintended meaning.
- Preserve aspect ratio, but do not impose 16:9, a fixed six-panel layout, or the same font family on every scientific figure.

## Revision strategy

For complex framework semantics, also read the [Framework Studio English adaptation](framework-studio-english.md), especially false-relay prevention and overview/detail separation. For a presentation derivative, use the [animated figure guide](animated-presentation-figures.md) to preserve the scientific graph while planning motion and slide-size readability.

For new work: settle the message and topology, choose the closest reference pattern, set physical dimensions, place vector structure, add only necessary illustrations, then refine typography and routes.

For revisions: preserve accepted imagery and layout where compatible with the request. Regenerate only the affected bitmap component if needed. Rebuild the figure and check its whole composition after changing a component, since image padding can move connector anchors even when the visible object looks unchanged.

Final acceptance uses the [QC gates](quality-control.md), not visual similarity to a reference or an averaged style score.

# Hybrid template validation

Reviewed: 22 December 2026 (header comments of the `.tex` updated later the same day; drawing code unchanged). Status: **Locally compiled teaching example; manuscript/Overleaf integration not checked.**

The example is an illustrative energy-service diagram used to demonstrate transparent PNG components with editable vector labels, stage boxes, and two distinct connector styles. It is not a scientific result or a design specification for an actual facility.

## Build and artifact checks

- Build directory: `assets/hybrid-template/`.
- Tested command: `pdflatex -disable-installer -interaction=batchmode -halt-on-error hybrid-example.tex` (MiKTeX on Windows; omit the MiKTeX-specific `-disable-installer` flag elsewhere).
- Engine: pdfTeX 1.40.28, MiKTeX 25.12; local build succeeded.
- Output: one-page PDF, 180 x 82 mm. Rendered with Poppler and visually inspected.
- Fonts: Nimbus Sans regular and bold, both embedded/subset with Unicode mappings reported by `pdffonts`.
- Type: source 9/10 TeX pt; extracted PDF spans approximately 8.97/9.96 PDF pt. No shrinking applied to the whole diagram.
- Content: 16 vector drawing paths reported by PyMuPDF, selectable text, and two raster image layers with soft masks. This is hybrid, not wholly vector artwork.
- Build log: no matching `Overfull`, `Warning`, `Error`, or `Missing character` diagnostics in the successful build.
- The build log was reviewed at the time; the scratch build folder has since been removed from the skill package. PDF SHA-256: `d302461e1af3abf8e8fa08ec5334586be4912db02fd7f2d62d0b98c5659f3389`.
- Visual review: no visible label collisions, clipped content, missing arrowheads, or opaque image rectangles on the intended pale backgrounds. Connector meaning is distinguished by line style and native legend labels.

## PNG checks

| Asset | Native size | Placed width | Effective ppi | Alpha |
| --- | --- | --- | --- | --- |
| Plant | 1774 x 887 px | 40 mm | 1126.49 | RGBA, alpha range 0-255 |
| Server racks | 1430 x 1100 px | 30 mm | 1210.73 | RGBA, alpha range 0-255 |

Both pass the PNG inspector's required-alpha and 350 ppi mechanical checks. Diagnostics were inspected on white, gray, and dark backgrounds. Fine edge residue remains in the recovered plant image at high magnification; the current pale-background, 40 mm teaching placement is acceptable as a demonstration. Refine a derivative if final publication placement makes those edges visible. Originals were preserved.

The inspector was also exercised with RGB without alpha, fully opaque RGBA, fully transparent RGBA, valid alpha, insufficient resolution, and palette transparency; invalid cases were rejected as expected. Input-overwrite protection was checked.

The unusually large proportion of partially transparent pixels is reported in `plant-inspection.json` and `racks-inspection.json`; it is not itself proof of an error. Both images were visually checked for unwanted fading. Origin and file hashes are in `asset-provenance.json`. Their original creation provider, model, prompt, and license metadata are unknown; no AI generation was performed for this example.

## Limits

- Final-size readability was assessed from source dimensions and rendered previews; the display was not physically calibrated and no paper proof was printed.
- No target manuscript was compiled, no Overleaf project was changed, and no publisher-specific submission flattening was performed.
- The example preserves PNG alpha. Apply the actual venue's delivery-layer requirements to a separate submission copy if needed.
- The retained images are user-supplied reference components. This example does not independently establish rights for external redistribution or a journal's acceptance of their origin.

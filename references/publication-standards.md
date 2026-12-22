# Publication requirements and working defaults

Checked against the linked official documentation on 22 December 2026. Verify the target journal's current instructions when preparing a submission; the manuscript class, journal-specific requirements, and explicitly supplied instructions take precedence over generic defaults.

## Publisher guidance: IEEE

| Topic | Official guidance | Application |
| --- | --- | --- |
| Size | Common widths are 88.9 mm (one column) and approximately 182 mm (two columns). | Read the actual template dimensions; these replace the earlier draft's generic 85/180 mm assumptions for an IEEE-oriented default. |
| Raster resolution | The Author Center specifies greater than 300 dpi for color/grayscale and greater than 600 dpi for black-and-white line art. | Evaluate native pixels at final placement size; leave margin above thresholds. Upsampling does not add detail. |
| Vector artwork | Vector files support resizing without raster degradation. | Keep labels and line work native where possible; raster equipment remains resolution-dependent. |

Source: [IEEE Author Center: Resolution and Size](https://journals.ieeeauthorcenter.ieee.org/create-your-ieee-journal-article/create-graphics-for-your-article/resolution-and-size/).

| Topic | Official guidance | Application |
| --- | --- | --- |
| Formats | PS, EPS, PDF, PNG, and TIFF are accepted. JPEG is restricted to author photographs in this general guidance. | Prefer a compatible PDF for diagram submission; a legacy JPEG in a reference manuscript is not a standard to copy. |
| Fonts | Recommended families include Helvetica, Times New Roman, Arial, Cambria, and Symbol. Embed fonts or outline text in submitted PS/EPS/PDF. | Prefer embedded text for a searchable PDF; retain editable source if outlining a delivery copy. Check mathematical fonts too. |
| Type size | Approximately 9-10 pt at full viewing size is recommended. | Design ordinary labels at final size. Mathematical indices need separate judgment; very small body text is not justified by the presence of small subscripts. |
| Delivery layers and size | The page instructs flattening image layers and gives maximum dimensions of 182 x 220 mm in its compression guidance. | Preserve layered/alpha masters; prepare a submission copy to the journal's actual requirements and verify its appearance. |

Source: [IEEE Author Center: File Formatting](https://journals.ieeeauthorcenter.ieee.org/create-your-ieee-journal-article/create-graphics-for-your-article/file-formatting/). Its filename convention may also matter at submission; keep readable working names and rename delivery copies only when required.

Do not confuse image-layer flattening with a blanket instruction to rasterize every vector line and label. If a journal or preflight tool rejects live transparency, composite the affected illustration against its actual background or use a verified PDF flattening workflow for the submission copy. Recheck text sharpness, edges, color, and resolution. Keep the original PNG alpha and TikZ master for editing.

## Publisher guidance: Nature production

Added with the [English Nature Skills adaptation](nature-skills-english.md); the values below were checked against official pages on 22 December 2026. Record journal, article type, submission stage, and main/Extended Data status. These are production-oriented rules, not a replacement for every initial-submission instruction or every Nature Portfolio subjournal's guide.

| Item | Nature main-figure production profile |
| --- | --- |
| Dimensions | 89 mm single column or 183 mm double column; maximum height 170 mm |
| Assembly | Arrange panels in reading order, with room allocated according to content and legibility |
| Delivery | Editable vector artwork; AI/EPS/PDF preferred, with other listed editable formats accepted. Embedded components; aim below 50 MB |
| LaTeX role | Keep TikZ/TeX as the reproducible master, but supply a compliant exported PDF; TeX alone is not accepted final figure artwork |

Source: [Nature: Building and exporting figure panels](https://research-figure-guide.nature.com/figures/building-and-exporting-figure-panels/).

Ordinary text is 5-7 pt at final size; panel letters are 8 pt bold upright lowercase. Use a consistent sans-serif font, retain editable text, and embed the required fonts rather than outlining text. Check the actual font type and mathematical glyphs. The guide specifies TrueType embedding; an embedded Type 1 font is not automatically equivalent. Use RGB, labeled axes with units, accessible encodings, and editable calibrated scale bars. [Nature: Preparing figures](https://research-figure-guide.nature.com/figures/preparing-figures-our-specifications/).

That page states a 300 dpi minimum for photographs in its image section and a 450 dpi image minimum in its export checklist. For production, target at least 450 native ppi at placement size when supported by the source; retain the discrepancy in the record and follow any more specific editorial instruction. Do not upsample to claim recovered detail. The guide's text-editability rule also means that outlining allowed by the IEEE profile is not a universal delivery solution. [Nature: Preparing figures](https://research-figure-guide.nature.com/figures/preparing-figures-our-specifications/).

### Extended Data is a separate delivery profile

Nature's Extended Data guidance specifies a maximum 180 x 170 mm page area, one item per page with space for its legend, and 0.25-1 pt lines. Delivery files are flattened/rasterized JPEG, TIFF, or EPS, no more than 10 MB; the guide allows up to ten Extended Data display items. [Nature: Extended Data formatting](https://research-figure-guide.nature.com/figures/extended-data-formatting-guidelines/).

The building/exporting guide additionally specifies RGB and no more than 300 dpi for Extended Data. Preserve the editable master and create this derivative separately; do not apply the Extended Data raster limit to a main-figure production PDF. [Nature: Building and exporting figure panels](https://research-figure-guide.nature.com/figures/building-and-exporting-figure-panels/).

### Caption and generative-image boundaries

The upstream repository describes a below-250-word flagship legend rule and separate subjournal conventions. The official initial-submission page could not be fully retrieved during this update, so this adaptation does not certify that limit as a current universal requirement. Check the current [initial-submission instructions](https://www.nature.com/nature/for-authors/initial-submission), article-specific guide, and editor's instructions when delivering. Count a complete caption if a limit applies.

Use the current [Nature Portfolio AI policy](https://www.nature.com/nature-portfolio/editorial-policies/ai) and target journal's instructions to assess generated components. A useful internal draft is not automatically eligible for submission. No particular generated asset was cleared for publication during this skill update.

The existing hybrid example is a generic teaching template, locally tested with 9/10 pt text and embedded Type 1 fonts. It has not been reformatted or certified for this Nature production profile. Recompose and inspect a journal-specific derivative when requested; do not simply shrink it until the nominal body text fits.

## LaTeX and Overleaf mechanics

Use `graphicx` and `\includegraphics`, upload the required image files, and use project-relative paths. Set width explicitly and preserve aspect ratio. The examples and build commands in this skill target PDF-producing LaTeX workflows; EPS conversion and shell-escape dependencies are not assumed. See [Overleaf: LaTeX code for including images](https://docs.overleaf.com/writing-and-editing/inserting-images/latex-code-for-including-images-in-your-document).

TikZ nodes expose anchors such as `east`, `west`, and `south`. `inner sep` adds padding inside a node; `outer sep` offsets its anchors. An image node still has rectangular geometry even if most of its PNG pixels are transparent. Name physical ports explicitly when a connector should touch an object rather than its rectangular image boundary. See the [PGF/TikZ manual: Nodes and Edges](https://tikz.dev/tikz-shapes).

PNG alpha, a node's opacity, and the transparency of a group are different mechanisms. Keep ordinary labels fully opaque. Test transparency in the actual output renderer and target format; do not assume a screenshot proves the submitted PDF is compatible. See the [PGF/TikZ manual: Transparency](https://tikz.dev/tikz-transparency).

## Local conventions, not journal rules

- The [design lessons](design-lessons.md) propose spacing, colors, routing, and illustration practices based on the fifteen supplied figures.
- The [hybrid guide](hybrid-png-tikz.md) defines a reusable workflow for transparent equipment assets and TikZ structure.
- A 350 ppi color illustration or 650 ppi monochrome raster target can provide practical margin above the cited IEEE thresholds. Native vector text and lines do not have a raster DPI requirement; embedded bitmap components do.
- Neither the presence of a figure in a manuscript nor its extraction into this library proves compliance with a publisher's requirements.
- This library does not establish a journal's policy for generative imagery. Check the target venue's current policy and disclosure requirements when generated assets will be submitted. Record the tool and origin; do not claim universal permission or a universal ban.

# Transparent PNG illustrations inside TikZ/LaTeX figures

Use this workflow when recognizable equipment or another natural-looking object improves a scientific diagram. The assembled figure keeps its exact labels, arrows, equations, grouping, and captions editable in LaTeX while individual illustrations remain raster components.

For a mixed schematic/quantitative figure, first use the [English Nature Skills planning guidance](nature-skills-english.md) to assign evidence roles and define the audience/message. Keep the illustration role separate from measured quantitative evidence. A publisher-specific production profile may require different text sizes, font embedding, or delivery formats from the generic example.

The strongest supplied examples are [Geothermal Fig. 1](examples/geothermal-fig01/preview.png) and [Fig. 2](examples/geothermal-fig02/preview.png). SOAR Fig. 1 demonstrates a related mixed construction but its power-system illustration has an opaque background inside a clipped PDF; do not describe that original as a transparent PNG workflow.

## 1. Specify components before generating them

Write a short asset brief for each object:

- Role and required identity: for example, generic server racks, a transformer, a sensor, or an energy-conversion module.
- View: front, side, or a consistent three-quarter/isometric view.
- Visual language: realistic technical illustration, restrained materials, common lighting direction, and consistent perspective across the asset family.
- Composition: one isolated object, complete silhouette, sufficient transparent margin, no baked-in labels, arrows, logos, numbers, legends, or panel frames.
- Intended placed width and native pixel budget. Use `pixels = width_mm / 25.4 * target_ppi`; round up and allow room for later cropping. At 40 mm, 350 ppi requires at least 552 pixels across the placed canvas. At 600 ppi it requires at least 945 pixels.
- Relevant functional features and features that must not be implied. Illustrations must not masquerade as measured data or proof that equipment was deployed.

Generate a small coherent family of components, not a complete labeled figure. Use the same accepted asset for repeated devices/panels. Match perspective, lighting, saturation, and apparent scale; do not combine a glossy photograph with unrelated clip art unless the distinction is intentional.

## 2. Use an available generation or editing tool

Accept assets generated with the user's chosen service, including a supported image-generation workflow in ChatGPT, Gemini, or another provider. Claude or another assistant can help prepare prompts or drawing instructions; do not assume every named assistant/model has native raster generation or true transparent-background export. Verify the capability of the actual tool/version in use, or accept a PNG supplied by the user.

In a runtime with an image-generation tool, use it for generating or editing raster assets and request its real transparency option when supported. Do not silently substitute an SVG, a white-background JPEG, or a checkerboard-painted bitmap for the requested transparent PNG. If a provider cannot emit alpha, use an appropriate supported background-removal/editing step and inspect the resulting cutout.

Do not upload an entire unpublished manuscript merely to generate a generic equipment image. Provide only the asset brief and any reference image the user has authorized for that tool. Record the actual provider/model and date; if these are unavailable for an existing asset, write `unknown` rather than guessing.

### Reusable prompt

```text
Create one isolated [OBJECT] for a scientific manuscript diagram.
Use [VIEW] with restrained realistic technical rendering, neutral materials,
and lighting from [DIRECTION]. Match the supplied asset family's perspective
and visual weight. Show [REQUIRED FEATURES]; avoid [MISLEADING FEATURES].
Keep the complete silhouette and a small margin around it. No scene, floor,
colored rectangle, strong cast shadow, text, labels, numbers, logos, arrows,
legend, or border. Export a PNG with genuine transparent alpha, not a painted
checkerboard. The object will be placed at [WIDTH_MM] mm and must remain
recognizable there. Target at least [PIXEL_WIDTH] pixels across the canvas.
```

Replace bracketed fields before invoking a tool. This is a prompt template, not a command to invent scientific features. Validate the resulting file regardless of what the model claims it generated.

For refinement, request changes to the specific defect: silhouette completeness, perspective, lighting, edge matte, unwanted text, or distracting detail. Preserve an already accepted object when changing other diagram elements.

## 3. Validate alpha and image quality

PNG is a container format; a `.png` extension or RGBA mode alone does not prove useful transparency. Require visible foreground and actual transparent pixels. Palette-based transparency is also valid if it decodes correctly. A checkerboard embedded in RGB pixels is not transparency.

Use the bundled read-only inspector:

```text
python scripts/inspect_png_asset.py assets/hybrid-template/illustrations/plant.png --width-mm 40 --min-ppi 350 --require-alpha --preview review/plant-alpha-review.png
```

Write diagnostics to a scratch or `review/` folder, not into the skill. If the PNG carries transparent padding, the report's `visible_object_width_mm` and padding warning show it; use `--object-width-mm` when you know the width the visible object should occupy.

The tool checks dimensions, alpha extrema, visible bounds, native effective ppi, and all-transparent/all-opaque cases. It produces a diagnostic composite on light, gray, and dark backgrounds when requested. It cannot establish equipment accuracy, licensing, absence of painted checkerboards inside a partially transparent canvas, or subjective edge quality.

Inspect for halos, colored fringe, stray pixels, missing thin structures, clipped pipes or cables, overly transparent foreground, baked-in shadows, and a floor/background remnant. The recovered plant example contains some fine edge residue visible on dark backgrounds: preserve the reference original and assess or refine a derivative before publication. Do not automatically delete near-white pixels; that can erase legitimate highlights and light equipment.

Retain originals. If an editing workflow crops or cleans a derivative, record the operation and recheck its alpha. Transparent padding affects the size and position of the visible object and the location of TikZ anchors. If the visible object occupies only 60% of the image width, setting the canvas to 40 mm makes that object only 24 mm wide. Compute ppi from pixels and dimensions that refer to the same canvas or cropped region.

## 4. Integrate the component with native TikZ structure

Use `graphicx` and TikZ. For an unframed image node, remove incidental padding and preserve the image's aspect ratio:

```latex
\node[inner sep=0pt,outer sep=0pt] (equipment) at (0,0)
  {\includegraphics[width=35mm]{illustrations/equipment.png}};
\node[below=2mm of equipment,font=\sffamily\small] {Equipment label};
\node[draw,right=12mm of equipment,align=center] (process) {Processing};
\draw[-{Latex[length=2mm]}] (equipment.east) -- (process.west);
```

The snippet needs TikZ libraries `positioning,arrows.meta`. The image filename is illustrative; use the supplied [complete example](../assets/hybrid-template/hybrid-example.tex) for an immediately compilable version.

The rectangular `equipment.east` anchor may be far from the visible silhouette if the PNG has empty margins. For a true physical connection, define a named port relative to the image bounds, using `calc`:

```latex
% Example position only: replace 0.92 and 0.40 after inspecting the object.
\coordinate (port-x) at ($(equipment.south west)!0.92!(equipment.south east)$);
\coordinate (port-y) at ($(equipment.south west)!0.40!(equipment.north west)$);
\coordinate (equipment-out) at (port-x |- port-y);
\draw[-{Latex[length=2mm]}] (equipment-out) -- (process.west);
```

A semantic arrow between *stage containers* should instead attach to those containers. Do not make it touch a physical pipe unless that connection is intended. Recheck the port after replacing, trimming, or resizing an asset.

Use an intentional drawing order: pale group backgrounds, connectors routed outside silhouettes, raster objects, then readable native labels/legend. Put fills on a background layer when defining them after foreground nodes. Avoid setting node opacity to make a white background disappear; it fades the equipment too. PNG alpha handles the silhouette.

Use fixed physical sizes and named anchors. Avoid global `\resizebox` as a last-minute fit fix: it scales type and strokes along with the illustration. Design an appropriate width variant when moving a double-column figure into a single column.

## 5. Build, integrate, and package

The bundled example uses two transparent components recovered from the user's Geothermal figure. It demonstrates a generic energy-service flow with a separate dashed telemetry path; it is a teaching example, not a reproduced scientific result or a claim of a tested installation.

From `assets/hybrid-template/`:

```text
latexmk -pdf -interaction=nonstopmode -halt-on-error hybrid-example.tex
python ../../scripts/check_pdf_figure.py hybrid-example.pdf --width-mm 180
```

Upload the `hybrid-template/` folder (or a zip of `hybrid-example.tex` plus `illustrations/`) to an Overleaf project, and select `hybrid-example.tex` as the main document to test the standalone figure. It requires `standalone`, `graphicx`, `tikz`, `fontenc`, and `helvet`; no shell escape, API connection, or online image generation occurs during compilation. Alternatively, build the PDF locally and include it in a manuscript:

```latex
\begin{figure*}[t]
  \centering
  \includegraphics[width=\textwidth]{figures/hybrid-example.pdf}
  \caption{Illustrative energy-service flow. Solid arrows show energy
  delivery; dashed arrows show telemetry. Equipment images are illustrative.}
  \label{fig:hybrid-example}
\end{figure*}
```

Adapt the caption and structure to the actual scientific content. Confirm the final placement scale, all fonts, and effective image ppi. A compiled hybrid PDF preserves vector TikZ content but still contains raster illustrations and may retain alpha soft masks.

Package the `.tex`, PNG components, [asset provenance](../assets/hybrid-template/asset-provenance.json), publication PDF, preview, and QC record. For new generated assets, record:

- Asset ID, filename, role, file hash, native dimensions, alpha status, and intended placement size.
- Origin type: generated, supplied, licensed, or extracted from a reference; source path/link and reuse notes.
- Provider/model/version and generation date if known; prompt and generation settings; seed only if supported and available.
- Postprocessing history, reference inputs, and whether the user accepted this revision.
- That the image is illustrative and any relevant disclosure/venue checks.

Keep the accepted asset bytes: a text prompt is not a deterministic rebuild recipe for a generative model. Do not claim reproducibility of the image itself merely because the prompt was saved; the TikZ assembly should rebuild from the retained PNGs.

Finally apply the [hybrid-specific QC checks](quality-control.md#f-transparent-png-and-hybrid-tikz-checks). For journal submission, review the [format/layer requirements](publication-standards.md) and preserve separate editable masters and any flattened delivery derivative.

## Animated presentation derivatives

Reuse the accepted PNG bytes and named ports across all frames or Beamer overlays. Animate native connectors or intentional emphasis while keeping illustration size, crop, perspective, and labels stable. Follow the [animated presentation workflow](animated-presentation-figures.md#6-integrate-transparent-illustrations-without-flicker), including background compositing for GIF, a complete static fallback, and actual playback checks. The existing hybrid example remains a static reference; no animation execution is implied.

# Animated presentation figures: English adaptation of Fireworks Tech Graph

Version 1.0 | Reviewed 22 December 2026

Use this guide to turn an accurate technical figure into a short explanatory animation, a presenter-controlled reveal, or a slide-ready motion asset. It extends the manuscript workflow in [SKILL.md](../SKILL.md). It does not require a manuscript figure to become animated and does not create an entire slide deck unless requested.

Source: [yizhiyanhua-ai/fireworks-tech-graph](https://github.com/yizhiyanhua-ai/fireworks-tech-graph/tree/8a6972ba36959aaf3e7d6803fe6fb560f86aa823), commit `8a6972ba36959aaf3e7d6803fe6fb560f86aa823`. Credit fireworks-tech-graph contributors. The [MIT license](upstream/fireworks-tech-graph-LICENSE.txt) is retained unchanged; the [provenance record](upstream/fireworks-tech-graph-provenance.json) lists reviewed files and hashes. This is an English workflow adaptation. The upstream generator, animation exporter, and validation programs are not bundled or installed here.

## 1. Choose the presentation behavior

Infer the target application, audience, and layout from the project. Clarify only a missing choice that changes the output materially. Determine whether the figure needs a timed loop, a single play-through, or presenter-controlled steps. Record the aspect ratio, occupied slide area, background, intended display resolution, and delivery formats.

Use the [storyboard and motion record](../assets/animation-storyboard-template.md) for a new animation. Begin with a brief explanation of what the motion helps the audience understand. If it adds no scientific explanation, use a static figure or a simple reveal.

| Need | Suitable route | Verification boundary |
| --- | --- | --- |
| Short loop using a supported Fireworks scene | Its validated semantic SVG-to-GIF exporter | Verify the exact scene contract and installed runtime; matching the theme alone is insufficient. |
| An existing scientific diagram with a different topology | Original SVG/TikZ master plus a local deterministic timeline and renderer, or native slide animation | Preserve the diagram; this is a local workflow extension, not a claim of upstream compatibility. |
| Presenter-paced explanation in LaTeX | Beamer overlay sequence with fixed TikZ positions or exported step PDFs | Compile and inspect all overlays and the handout; do not promise continuous GIF playback in a PDF. |
| Editable PowerPoint objects and motion | Native shapes/connectors and native animation where the available tooling supports them | Inspect in the actual slide-show application; a GIF inserted into a slide is not editable vector animation. |
| Browser presentation | Local SVG/HTML with explicit play, pause, reset, and reduced-motion behavior | Test the actual offline package. Fireworks' standard HTML exporter is a static interactive viewer, not its GIF motion player. |
| MP4/WebM required by the target | Separate verified frame-to-video workflow, retaining the original master | These formats are outside the pinned Fireworks animation exporter; verify codec and target playback separately. |

Use the existing slide ratio; 16:9 is only a provisional assumption for a new deck. Design text for the audience's viewing distance, not journal column typography. For a full-slide technical figure, roughly 24-28 pt equivalent labels can be a starting point, adjusted by actual slide area and projection review. Treat this as a local design suggestion, not a universal threshold.

## 2. Validate a static master first

Retain a complete, readable, editable static figure with its source graph and English labels. Use the [framework guide](framework-studio-english.md) for complex semantics. Fix false connections, omitted conditions, and unreadable text before adding movement.

For SVG, use a stable `viewBox`, unique IDs, explicit paths and ports, and deliberate layer ordering. Keep the canonical graph separate from temporary animation decorations. One scientific edge retains its identity even if draw-on, highlight, or packet layers refer to it. Labels stored in metadata but truncated in the visible drawing do not count as complete text.

Plan containers, header regions, aligned nodes, and routing corridors before routing edges. Treat legends, captions, edge labels, and group headings as obstacles. Prefer short clear routes and distinct ports. Preserve necessary non-planar relationships rather than deleting an edge to satisfy an aesthetic score; a different layout or separate detail view may be needed.

Upstream spacing documents describe different profiles, including an 80 px general spacing suggestion and a 40 px showcase node-spacing limit. They are not interchangeable physical standards. Declare the canvas, selected profile, and scale; assess the rendered figure at its final slide size. Do not combine all upstream pixel minima into a universal local rule.

Export a full-topology static fallback before animation. For a LaTeX manuscript, retain its existing PDF/hybrid output; a presentation's dark background, larger type, and motion timeline belong to a separate derivative.

## 3. Define what motion means

Map each animated item to a supported relationship or process stage. The timeline should explain order, interaction, iteration, or information flow without creating new scientific claims.

- Keep node positions, labels, group boundaries, and camera stable during a flow explanation. Intentional physical movement or a view change needs a separate scientific/storyboard justification.
- Reveal connections in a documented explanatory order. This is not necessarily measured execution order; say when timing is illustrative.
- Move markers along the real source-to-target path. Control path orientation and movement direction together, including curved and returning routes.
- Reveal an edge label with its meaningful route, keeping text stationary and readable.
- Show parallel activity only when supported. Do not serialize a genuinely simultaneous process in a way that implies a false dependency.
- Do not imply measured latency, throughput, distance, or causal strength through animation speed unless those values are calibrated from data.
- Animate data/control flow on meaningful edges. Group borders, legend samples, and zoom pointers should not accidentally become moving process paths.
- Distinguish an explanatory replay from a scientific feedback loop. Resetting a movie does not prove the method is iterative.

The upstream default demonstrates a useful structure: orient the audience, build the routes, hold the complete graph with restrained flow, then reset. A local animation can instead begin with the whole graph visible and highlight one route at a time. Choose based on comprehension and speaker control, not an inherited effect.

## 4. Write an explicit timeline

For each stage, record start/end time or overlay number, affected IDs, permitted visual changes, explanation, and evidence. Include the complete-state hold and replay behavior. Use seconds for the design brief and derive frame indices from the export rate. Document any endpoint convention when implementing the sampler.

The pinned Fireworks default is a 960 px-wide, 20 fps, 5.75 s GIF: 115 sampled frames with nominal 50 ms frame delays and indefinite replay. Its construction occupies early frames, with an extended settled-flow interval and a short reset. These are upstream preset parameters, not a requirement for all presentations and not evidence that this user approved a particular animation.

For independent timelines:

- Choose duration from reading time and narration; keep the complete state visible long enough to inspect.
- Choose a frame rate that represents the movement smoothly and is supported by the format. GIF stores delays in centiseconds; 20 fps gives an exact 5-centisecond cadence. Do not assume arbitrary rates have exact uniform GIF delays.
- For a constant-rate plan, use an integral sample count consistent with duration and rate. Read back encoded duration and frame delays; file encoders may combine identical frames.
- Render deterministic frame times rather than capturing an uncontrolled live clock. Fix randomness and font/runtime inputs when relevant.
- At restart, preserve legibility and make the narrative reset intentional. For narration, a single play with a full-state ending or presenter-stepped overlays often works better than indefinite looping.

Do not copy upstream frame-uniqueness requirements to every local animation. Deliberate still holds and reduced-motion variants can have repeated frames. Record intended holds and distinguish them from accidental frozen output. The upstream exporter retains its own exact scene-specific checks when used.

## 5. Use the upstream exporter only for supported inputs

The pinned upstream route accepts its generated semantic SVG with the required scene identity and motion role/stage/order metadata. PNG/JPEG input and arbitrary SVG graphs are outside that contract. A generic SVG with added attributes is not automatically compatible. Do not falsify metadata or alter scientific topology merely to satisfy a preset.

If an actual Fireworks installation is available, inspect its version and matching motion reference. The pinned documentation requires Python for the CLI and Node.js 22.12+, Chromium/Chrome, FFmpeg/FFprobe, and Puppeteer or Puppeteer Core for GIF export. Verify the runtime in that installation; the temporary reference downloads in this skill are not an installed runtime.

Conditional PowerShell example, after locating a real installation and a supported SVG:

```powershell
$fireworksRoot = 'C:\path\to\installed\fireworks-tech-graph'
python "$fireworksRoot\scripts\fireworks.py" version
python "$fireworksRoot\scripts\fireworks.py" doctor
python "$fireworksRoot\scripts\fireworks.py" animate diagram.svg diagram.gif --dry-run
python "$fireworksRoot\scripts\fireworks.py" animate diagram.svg diagram.gif --preset auto --duration 5.75 --fps 20 --width 960 --report diagram.motion.json
```

These commands are documented usage, not checks performed by this adaptation. If preflight rejects a scene, diagnose the reason and choose a suitable local construction when necessary. Do not report success without the media file and applicable checks. Use the upstream input/render budgets when using that exporter; do not silently disable them.

Keep supplied SVG inert before rendering: reject unexpected scripts, event handlers, external resources, or active embedded content. Use local retained assets and restrict network access for reproducible offline capture. An intentionally authored animation script belongs to the controlled local player, not to arbitrary imported SVG content. Preserve browser sandboxing in ordinary local work.

## 6. Integrate transparent illustrations without flicker

Use the [PNG + TikZ mechanism](hybrid-png-tikz.md) for natural-looking equipment. A presentation can reuse the same accepted PNG components in TikZ, SVG images, or slide objects, with labels and connectors kept native.

Generate or extract each component once and retain the accepted bytes. Do not generate a new equipment image for each frame: changes in silhouette, lighting, and padding would create unintended motion and alter connector anchors. Record origin, processing, and any generative prompt when known.

Keep illustration scale, crop, alpha, and physical anchor ports stable across frames. Animate native arrows or emphasis around the component unless actual object movement is the teaching objective. Inspect transparent edges on the actual slide background and at output resolution.

Keep full-alpha PNG masters. GIF cannot preserve partially transparent antialiased edges faithfully; composite against the intended background for GIF delivery and inspect halos and palette reduction. A light-background GIF is a separate asset from a dark-background one. Test a video's actual alpha support rather than assuming that it preserves PNG transparency.

For Beamer overlays, reserve a fixed TikZ bounding box and keep node coordinates unchanged. Reveal paths using overlay-aware visibility rather than rebuilding a different auto-sized layout on every step. Use retained images or PDF step exports; a successful local compile still needs visual review of each overlay.

## 7. Provide an accessible static and playback route

Deliver a complete static figure with the animation so the explanation remains available when motion is unavailable or unwanted. Keep distinctions understandable through labels, symbols, and line types, not color or movement alone. Avoid flashing or rapid full-canvas changes.

For a browser presentation, expose keyboard-operable play/pause/reset controls and honor reduced-motion preferences with the full static state or a gentle step-through. W3C's pause/stop/hide guidance covers automatically starting movement lasting more than five seconds alongside other content, subject to its stated exceptions. Apply it to the actual web presentation; this guide does not certify accessibility compliance. [W3C guidance](https://www.w3.org/WAI/WCAG21/Understanding/pause-stop-hide.html)

Test the application and presentation mode the user will use. Microsoft's guidance describes GIF playback in desktop slide-show mode but states that PowerPoint for the web does not play it in slide show; verify the current target and supply a suitable fallback. [Microsoft GIF instructions](https://support.microsoft.com/en-us/powerpoint/add-an-animated-gif-to-a-slide)

For LaTeX presentations, Beamer supports overlays for incremental explanations. A sequence of static PDF states is a reliable baseline to inspect; continuous embedded media requires separate viewer-specific testing. [Beamer package and documentation](https://ctan.org/pkg/beamer)

## 8. Inspect motion and the encoded artifact

Apply [animation QC](quality-control.md#i-animated-presentation-figure-checks) to the exact delivered revision. A still image or successful encode is not evidence of correct motion.

1. Inspect the complete static composition at the occupied slide size and at a smaller preview scale.
2. Inspect a labeled contact sheet: opening, active build, branch/merge transition, complete state, hold, and reset. Include relevant transient effects, not just evenly spaced frames.
3. Play the actual encoded file at normal speed. Check direction, timing, readability, smoothness, layering, loop boundary, and whether the motion implies unsupported semantics.
4. Probe dimensions, codec, duration, frame timing/count, loop behavior where applicable, and file size. Compare with the declared plan; account for intentional frame merging in custom exports.
5. Compare invariant elements against the static source. Nodes, labels, background, and PNG components should remain fixed unless their change was explicitly planned.
6. Test the delivered slide or browser package, including restart, slide transitions, offline assets, and static/reduced-motion behavior where implemented.

For a GIF, Pillow can inspect frames, durations, and loop metadata; FFprobe can inspect media properties when available. A contact sheet confirms selected appearances, not smooth playback. An automated pixel comparison can locate changes, but it does not prove their scientific meaning. Mark unavailable playback or integration checks as `Not checked`.

If a label changes, revisit affected text, geometry, and frames. If the timeline, canvas, fonts, or encoding changes, recheck the relevant motion/export properties. Reuse unchanged verified results; do not rerun every upstream regression suite for a content edit.

## 9. Deliver a recoverable presentation figure

Keep filenames consistent with the project. A typical package includes:

- Editable static master and any graph/data inputs.
- Retained PNG components and provenance, if used.
- Timeline/storyboard and actual animation source or commands.
- Requested GIF, video, overlay sequence, or native animated figure.
- Full-topology static PDF/SVG/PNG fallback appropriate to the target.
- Labeled contact sheet and concise QC record with renderer versions and measured export properties.
- Integration instructions or the updated local presentation when requested.

Do not promise formats not actually generated. A GIF plus SVG is not a native animated PPTX. The existing hybrid template is a static demonstration; it is not a tested animation example. This adaptation supplies instructions and planning templates, not an executed animation pipeline.

Use `Draft`, `Needs revision`, `Animation QC passed; integration pending`, or `Integrated and checked`. The last status requires inspection in the actual presentation application. Preserve unresolved scientific or playback issues explicitly. Publishing, uploading, or sending the figure follows the user's task scope.

## 10. Local decisions and source maintenance

| Upstream feature | Local decision |
| --- | --- |
| Editable semantic SVG, distinct ports, geometry checks, complete text | Adopted for SVG construction; TikZ and native slide objects remain available. |
| Stable diagram with restrained route construction and live flow | Adopted as an explanatory pattern; exact timing follows the presentation. |
| Twelve scene-specific GIF contracts | Conditional exporter route; no promise for arbitrary topologies or raster inputs. |
| Historical preset approval fields | Recorded as upstream maintenance history; never inherited as current user approval or local QC. |
| 960 px / 20 fps / 5.75 s / looping / approximately 500 KB target | Upstream default/reference budget, not a universal acceptance gate. |
| Static interactive HTML export | Kept distinct from motion playback; a local player is an additional implementation. |
| Per-scene exact frame hashes and uniqueness gates | Retained if using that exporter; custom animations use explicit scientific invariants and timing checks. |
| Multiple visual themes and engineering profiles | Select only what fits the scientific content and slide environment; do not invent protocols or metrics. |
| Upstream example GIFs, external newsletters, icon sets | No example media imported or reuse rights inferred from this adaptation. |

Pin a new revision before updating guidance. Check source behavior, dependencies, licenses, and target-application documentation again when they affect the task. Keep upstream capabilities, locally implemented capabilities, and unverified possibilities distinguishable.

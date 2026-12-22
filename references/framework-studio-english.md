# Framework Figure Studio: English adaptation

Version 1.0 | Reviewed 22 December 2026

Use this guide for method overviews, framework diagrams, system architectures, and mechanism illustrations. Apply it alongside [SKILL.md](../SKILL.md), the [reference library](reference-index.md), and [figure QC](quality-control.md). This is a selective English adaptation, not a verbatim translation or installation of the upstream package.

Source: [c-narcissus/paper-framework-figure-studio-pro](https://github.com/c-narcissus/paper-framework-figure-studio-pro/tree/77557418b4ca8c24fa8961206bf9b8f7f6d030e1), commit `77557418b4ca8c24fa8961206bf9b8f7f6d030e1`, packaged version `v3.2.15f`. Credit the repository maintainer and contributors for the workflow ideas. See the [reviewed-file and hash record](upstream/framework-studio-provenance.json). The archive includes an MIT No Attribution license bearing `Copyright 2026 OpenAI`; the [exact supplied license](upstream/framework-studio-LICENSE.txt) is retained as provenance, not a claim that this local adaptation is an official OpenAI product. Its separately sourced icons and paper examples have not been imported or cleared for reuse.

## 1. Define the scientific explanation

Start from the target manuscript or supplied method description. Identify the reader's question and the contribution that should attract attention. The visual main path can represent a computation, an interaction, a mechanism, a comparison, or a physical arrangement; a left-to-right data pipeline is only one option.

Record the source location supporting each important element: section, equation, algorithm line, caption, or implementation location. Separate documented facts, explicit assumptions, and unresolved questions. A plausible inferred connection must be recorded as an inference and resolved before it becomes an unqualified scientific claim.

Preserve differences that affect interpretation: training versus inference, local versus shared state, observations versus commands, and repeated roles versus genuinely different processes. Repeated actors do not automatically require repeated copies of the entire workflow. Use shared structure plus role-specific branches or annotations where the source supports that compression.

For substantial work, use the [framework brief template](../assets/framework-brief-template.md). A small correction can use a short change note instead.

## 2. Separate meaning from its visual representation

Maintain two linked descriptions:

| Description | What it records | Example decision |
| --- | --- | --- |
| Semantic graph | Real entities, operations, inputs, outputs, relationship types, direction, and evidence | The estimator consumes sensor measurements and produces a state estimate. |
| Visual representation | Which items become boxes, illustrations, port labels, edge labels, groups, or caption text | Draw the estimator as a module and the state estimate as its outgoing edge label. |

Give elements stable internal IDs. Keep these distinct from the exact visible English labels and mathematical symbols. Internal IDs, prompt keys, candidate IDs, and file paths must not accidentally appear in the drawing.

For each relationship, record source and destination, optional named ports, what is carried, its meaning, and its evidence. For repeated copies, distinguish the same artifact shown twice from independent instances or sampled subsets. When compressing a family of edges, preserve direction and multiplicity in a legend or concise annotation.

Intermediate variables, thresholds, weights, and scores often work best as edge or port labels. They are not forbidden as nodes: a dataset, state, or artifact can be a primary scientific object. Choose the encoding that preserves its role and explain an unusual choice. Do not demote the paper's central artifact merely to reduce box count.

Before construction, check that:

- Every required input reaches its actual consumer and every output originates at the correct operation.
- Node and edge IDs are unique, ports exist, and labels have one intended location.
- Relationships are not duplicated through separate visual encodings unless their distinct roles are explained.
- A detail panel introduces supported information rather than repeating a complete workflow already visible elsewhere.
- All visible terms come from the target work, not from a borrowed reference figure.

## 3. Prevent misleading connectors

An arrow is a scientific assertion. Its placement cannot change the underlying relationship.

If sensor measurements go directly to an estimator, a neighboring display must not appear to relay them merely because it lies between the two modules. Route around the display, use a separate input port, or revise the layout. Similarly, a dependency or annotation is not automatically a data transfer, causal link, or temporal sequence.

Use one distinguishable visual encoding per relationship meaning. For example, solid arrows might carry measured data and dashed arrows might carry commands; the actual meanings depend on the figure. Define them once. A zoom pointer should be visually distinct from both. Keep the legend consistent with the source and caption.

Reserve routing space before filling the canvas. Use deliberate ports for crowded nodes; keep arrowheads apart; treat text and group headers as obstacles. One semantic relationship should normally have one identifiable connector. Decorative strokes and motion overlays belong to that connector and do not represent additional relationships.

Do not silently omit a required relationship because its endpoint is unclear. Mark the ambiguity, continue independent layout work, and resolve the scientific fact before final delivery. Never replace missing evidence with an attractive loop or route.

## 4. Give the contribution appropriate visual weight

Organize the figure at three useful levels: overall method, major modules, and necessary internal detail. The levels need not use equal-sized boxes. Show an operation where it happens; an output icon alone may not explain the operation that is the paper's contribution.

Choose either an internally detailed module or an abstract parent linked to a detail panel. A small repeated visual anchor can help orientation, but avoid duplicating the full internal chain in both places. Explain what new information the detail view adds.

Keep background context subordinate when it is only orientation. When physical placement, network topology, or spatial constraints are the scientific subject, allocate space accordingly. Upstream module counts and area percentages are design heuristics, not journal standards or fixed local requirements.

Apply a new-information test to insets, icons, legends, and repeated explanations: removing an element should remove useful meaning, orientation, or disambiguation. Otherwise simplify it. Preserve useful whitespace for grouping, label readability, and routing; do not fill every empty region with decoration.

## 5. Explore alternatives when the task benefits

Upstream organizes work as S0 evidence, S1 strategy, S2 exploration images, S3 review, S4 refined briefs, and S5 formal candidate images. Locally, use these as optional design phases rather than mandatory approval barriers:

1. Establish facts and the semantic graph.
2. Choose one suitable layout, or explore a small number of alternatives when the user requests options or the explanation remains uncertain.
3. Compare alternatives by reader path, hierarchy, role separation, detail strategy, and caption burden. Color changes alone are weak alternatives.
4. Record useful preferences and concrete defects.
5. Refine the selected direction and complete the requested editable source, exports, and integration.

Carry explicit user preferences into later revisions: record which features to preserve, such as a swimlane arrangement or a particular cutaway. A preference for a candidate's composition does not validate its incorrect arrows or labels. Keep the preferred features while repairing those defects.

Use candidate IDs consistently across briefs, prompts, images, and review notes. Do not label a previously generated image as a new candidate without a real change. Candidate count and iteration budget follow the task; the upstream four-then-two pattern is optional here. If iteration stops improving the same defect, revise the representation or construction method instead of repeating an unchanged generation request.

## 6. Review the construction brief before rendering

For a complex diagram, prepare a compact, executable design brief in this order:

1. Supported takeaway, scope, reading direction, and target placement.
2. Required modules, entities, and distinct process phases.
3. Exact relationships and permitted ports, including conditions and feedback.
4. Exact visible labels, notation, and their locations.
5. Grouping, routing corridors, detail-view strategy, and illustrative asset roles.
6. Typography, palette, and visual reference features to reuse.
7. Specific known mistakes to avoid, derived from this figure's evidence and review.

Resolve contradictions between these sections before building. A term designated as an edge label must not also be requested as a standalone process box. A required feedback path must not disappear from a later styling prompt. Saved prompt paths and IDs must refer to the actual files passed to the tool.

For code-native construction, this brief drives TikZ/SVG geometry. AI-generated complete diagrams may serve as exploration references when useful, but precise final labels, equations, and connectors should remain editable. For natural-looking equipment, use the existing [transparent PNG + TikZ workflow](hybrid-png-tikz.md): generate only the isolated illustration, inspect its alpha, and assemble scientific meaning natively. Retain accepted image bytes and origin metadata.

## 7. Review candidates and the final deliverable differently

During exploration, record issues without discarding all useful design information. A short ledger is enough:

| Artifact/revision | Element | Observed issue | Source/evidence | Severity | Repair | Preferred feature to retain | Status |
| --- | --- | --- | --- | --- | --- | --- | --- |

Keep scientific severity separate from repair effort. A one-character symbol error can be easy to fix and scientifically serious. Useful issue categories include wrong direction, false relay, unsupported input, duplicated relation, misplaced variable, missing operation, crowded label, excessive context, duplicate detail, and caption mismatch.

For final delivery, apply the [QC gates](quality-control.md#h-framework-contract-and-candidate-review). Scientific defects block a final pass even if an exploratory candidate was useful. Rebuild and inspect the actual export after repairs. Do not inherit upstream's terminal image-only boundary: complete the editable figure and requested manuscript or presentation integration within the user's scope.

## 8. Write the caption together with the figure

The drawing carries the main mechanism, relationships, and essential visual anchors. The English caption explains scope, abbreviations, line meanings, compressed repetition, and necessary qualifications. Long definitions and derivations can stay in the manuscript.

A caption may explain a compact encoding; it cannot repair a reversed arrow or a false topology. Do not move an essential scientific distinction out of sight merely to reduce visual density. Review the figure and caption as a pair, using the actual final reading order.

## 9. Preserve reviewable state

For work spanning revisions, retain the current brief, editable master, accepted PNG assets, actual prompts if used, outputs, unresolved issues, and a small manifest mapping IDs to paths. Record hashes for externally generated or copied assets where useful. Verify referenced files exist before saying a package is resumable.

A checkpoint ZIP is optional when sharing or resuming work; it is not needed after every message. Include only relevant authorized inputs and assets. Repair missing items explicitly rather than claiming a partial package is complete. Preserve prior accepted versions and avoid destructive cleanup of unrelated files.

## 10. Adaptation decisions and maintenance

| Upstream approach | Local adaptation |
| --- | --- |
| Evidence graph, visual representation, label placement, input and edge checks | Adopted as scientific safeguards; proportional documentation for figure complexity. |
| Caption-aware design, meaningful candidate diversity, preference carryover | Adopted with flexible candidate counts and direct editable construction. |
| Fixed public stages, mandatory human stops, terminal response after S5 | Not adopted; proceed within the user's existing instructions and finish requested outputs. |
| Image-generation-only candidate outputs | Optional exploration; native TikZ/SVG and transparent component assembly remain supported. |
| Fixed module/area targets and numerous compulsory registries | Replaced with evidence-based hierarchy and a concise brief. |
| Omit an ambiguous connector | Keep ambiguity visible in the working record; do not silently drop required science. |
| No pass/fail verdict for exploration | Issue inventory during exploration; established local QC gates for final release. |
| Cumulative ZIP after each response | Optional recoverable project package, with actual file checks when created. |

Reviewed archive members are listed in the [provenance record](upstream/framework-studio-provenance.json), including review scope. No upstream scripts, agent settings, icon collections, or reference images are installed by this adaptation. On an update, pin a new commit and archive hash, review changed guidance and licenses, and revise only the applicable local rules.

# Development history and snapshot provenance

This history describes the early workflow snapshots through 4.2.1. Paths and validation status below belong to those snapshots. For the released Core workflow and its predecessor, see [Core 4.7.0](https://github.com/kmansouri/OPERA-QPRF-Reporter/releases/tag/v4.7.0) and [Reporter 4.6.0](https://github.com/kmansouri/OPERA-QPRF-Reporter/releases/tag/v4.6.0).

## How to read this history

This repository begins with selected snapshots of an existing workflow project. The version labels predate its initial Git publication. Creating one commit per retained snapshot provides an inspectable progression, but it does not reconstruct the original development commits, their authorship or their dates.

Import snapshots using the date on which the import is actually performed. Do not backdate commits, invent original release dates or describe these commits as recovered history. Use commit messages such as `Import historical workflow snapshot v4.1.1`.

The recommended initial sequence is:

| Snapshot | Why retain it | Status |
|---|---|---|
| 3.0.0 | First selected fully native-node workflow: HTML reports and raw-row audits, root-variable configuration | Historical beginning; no automated PDF generation |
| 3.6.1 | Shared native HTML/PDF presentation, GUI/CLI operation, tables and figures | Historical middle; later mechanism, coverage and performance improvements absent |
| 4.2.1 | Constraint interpretation, validity guards, coverage inventory and presentation refinements | Current publication snapshot; final maintainer smoke/visual checks pending |

The early snapshots used this source path:

```text
workflow/OPERA_QPRF_Reporter_NoPython/
```

This gives Git useful XML/CSV differences. Keeping separate copies of every workflow version on the main branch makes ordinary editing harder and duplicates bundled material. Versioned `.knwf` files belong in the corresponding GitHub release assets. Historical source snapshots remain available through their tags.

The three versions are deliberately far enough apart to show substantive changes. Closely related 4.x refinements remain in narrative history instead of becoming three nearly identical starting tags.

## Native-node beginning: 3.0.0

The selected beginning contains 106 existing KNIME nodes and 116 connections. It has no Python Script, Java Snippet, JavaScript, R or External Tool node. It reads OPERA fields, reshapes neighbors, computes native descriptive diagnostics and produces HTML QPRFs and original-row HTML audits. Fourteen model/QMRF profiles are bundled.

It does not include automated PDF generation, the later native report-view component or the current GUI configuration component. Users configure root variables, including required input and output paths, and explicitly select endpoints. Its gated online request records candidate response/status provenance without automatic identity verification. The current-version manual/command-line defaults should not be applied retrospectively to this historical interface.

The original package says it was constructed and statically checked, not imported/executed in native KNIME in its authoring environment. Earlier prototypes named as native-node packages still contained Python boundary nodes; version 2.0.0, for example, has three Python Script factories. It is intentionally excluded from this no-Python snapshot trio.

## Shared report presentation: 3.6.1

The middle snapshot adds a mature native presentation path: shared canonical sections feed native HTML/PDF writers, an A4 report template, and 31 report views comprising 20 Text Views, 9 Table Views and 2 Bar Charts. GUI and command-line operation, automatic model selection, combined/separate report grouping and output beside the prediction input are present.

Its archive contains 495 node-setting files: 493 native-node settings and two component settings. It has no runtime script-node factories. Fourteen QMRFs and basic endpoint model/descriptor/mechanism prose remain bundled. This is a reporting milestone; it does not yet contain the later separate researched mechanism library, structured `pathway_html` profiles or researched-mechanism provenance fields. Its online operation still records gated HTTP status/provenance rather than the later automatically accepted identity/property context.

Do not claim that 3.6.1 already had the latest interpretation coverage or performance. Later stages addressed both. Its authoring manifest also declares native execution unverified.

## Later scientific-library foundation: 3.8.0

Version 3.8.0 established the source content-library identity retained by later packages. It includes 14 QMRFs, endpoint-specific model and descriptor explanations, a separate researched mechanism library and structured pathway profiles, native HTML/PDF report paths, optional accepted PubChem reference enrichment and original-row audit output. It remains a narrative milestone rather than one of the selected three snapshot tags.

Subsequent work addressed import portability, relative paths to the current workflow data area, automatic model detection, GUI and command-line operation, tables and figures, neighbor interpretation, domain/accuracy evidence, document layout and performance. This repository records the significant outcomes rather than every exploratory package.

The workflow does not contain a runtime LLM or a Python, R, JavaSnippet, JavaScript-script or external executable node. Scientific prose is assembled from bundled, model-specific content and conditional KNIME logic. Reference enrichment is a separate, optional online operation; it does not replace exported OPERA predictions.

## Parallel preparation and import compatibility

Version 4.0.1 organized independent preparation branches and the eight report sections. Native keyed joins and explicit ordering preserve chemical/model correspondence. A completion barrier waits for all report views before native capture. The preferred configuration component remains accessible on the main canvas.

This revision also repaired a serialization defect from 4.0.0: the KNIME 5.4 XMLConfig parser requires literal `config`/`entry` tag names and rejected namespace-prefixed names such as `ns0:config` in two metanodes. The defective 4.0.0 package is not selected as a usable publication milestone.

Parallel preparation was useful architecture work, but it did not address the principal configuration-cache problem identified later.

## Lean preparation: 4.1.1

The 4.1 line reused typed query and neighbor values, consolidated compatible string operations into native multi-output Expression nodes, reduced joins and removed seed CSV reads from the report component. It retained reviewed numerical/formatting logic where conversion was not appropriate.

Version 4.1.0 had an import-header defect: explicitly null feature versions caused a `String.isEmpty()` failure while native Expression nodes were being loaded. Version 4.1.1 repaired those headers and completed a missing chart seed annotation. This is important narrative history, but the selected publication trio skips the closely related 4.x intermediate packages.

Measured archive counts are 488 node-setting files for 4.1.1: 486 native-node settings and two component settings. Some older inherited manifest fields still describe earlier layouts; do not use those stale fields to reconstruct structural statistics without checking the archive.

## Performance correction: 4.2.0

The investigation distinguished node computation from configuration/framework waits. Long recorded times in trivial nodes did not prove expensive arithmetic, and overlapping node timers could not be summed into total wall time.

A concrete configuration issue was identified in 211 legacy String Manipulation nodes: each contained an empty variable-binding settings block. In the inspected KNIME 5.4 path, a present empty block still caused model settings to reload. String Manipulation discarded its cached compiled expression on that reload. Removing only empty blocks retained expressions and actual variable references while avoiding this unnecessary invalidation.

The optional query and neighbor online paths were also enclosed in native components. An inactive offline input can stop the component before its internal processing jobs execute, rather than scheduling the whole inactive subtree. Existing gates, reference checks, pacing, failure handling and online settings remain.

The maintainer subsequently reported that execution was fast. The evidence supports the cache correction as the strongest explanation, with offline gating also contributing. No isolated A/B test assigns a speedup percentage to either change. Report and PDF timing counters have loop/reset semantics and must not be presented as the full run's wall time.

Measured archive counts are 494 setting files for 4.2.0 and 4.2.1: 490 native-node settings and four component settings. The extra components and their virtual I/O explain the small increase from 4.1.1; the correction did not achieve speed by removing the remaining String Manipulation calculations.

## Interpretation and presentation refinement: 4.2.1

The current package addresses findings from supplied native HTML, authored-style HTML, PDF reports and OPERA prediction files:

- Bounded-index and neighbor-count charts have consistent axes.
- Validation table labels retain source meaning while avoiding the observed long-header truncation.
- Internal prose leads are grouped with their opening paragraphs, and chemical/model identifiers appear at section boundaries.
- Target experimental constraints are compared with predictions without inventing exact observations, residuals or confidence probabilities from bounds and intervals.
- BP below MP is flagged for pressure, phase, source, material-form and endpoint review; raw exported values are retained.
- CATMoS category validity and nonpositive LD50 neighbor eligibility are handled explicitly.
- The bundled 73-entry coverage inventory records implemented cases, limits and deferred coverage. Adding a row to that inventory does not implement a new rule.

The package retains the 4.2.0 cache correction and offline gating, the same 31 native report views and the same number of processing nodes and joins for these refinements.

The latest validation summary records 173 scenarios, 177 report payloads and 5,487 native view-input comparisons, plus targeted content and boundary checks. It also records successful loading of 516 XML configurations and 490 native headers with supplied KNIME 5.4 code. These are archive-derived, expression and loader checks; they are not 173 full GUI or batch workflow runs. Rule Engine predicates include explicitly modeled checks, and online fixtures do not constitute live endpoint verification.

Full Analytics Platform execution, CEF/PDF rendering and a controlled runtime benchmark for 4.2.1 were not performed in the authoring environment. Before changing the GitHub release from draft/prerelease to stable, perform the documented fresh-import GUI/batch smoke tests and inspect the resulting PDFs. In particular, verify the manual chart axes, heading pagination and table labels on the receiving installation.

## Version identities

| Identifier | Meaning |
|---|---|
| Workflow package 4.2.1 | This workflow's implementation and publication revision |
| Scientific content library 3.8.0 | Retained baseline identity for the bundled model interpretation library, with later documented revisions |
| KNIME Analytics Platform 5.4 | Target runtime platform |
| OPERA/model version | The executable/model bundle that produced an input file; not established by the workflow package version |

Do not describe the workflow package as OPERA version 4.2.1, or treat historical QMRF performance/descriptor definitions as proof of correspondence to a later executing model.

## Source archive provenance

The following checksums identify the development archives from which publication copies were prepared:

| Original snapshot | SHA-256 |
|---|---|
| Embedded `OPERA_QPRF_Reporter_NoPython_KNIME54_v3.0.0.knwf` | `060444d7dd33eea94aa4d0338a1cca9e2bf6ec025f43a2ba37f35cfeca20a518` |
| `OPERA_QPRF_Reporter_NoPython_KNIME54_v3.6.1.knwf` | `b2b961ac816706f63f9da8438d9144862d61703c3647e36b66f12dd9346a9fbc` |
| `OPERA_QPRF_Reporter_NoPython_KNIME54_v4.2.1.knwf` | `6c8890c51d02aa072bc2211178b2636f9b5212c06c5d5f4325babd882ccc59be` |

The v3.0.0 workflow was supplied inside `OPERA_QPRF_KNIME54_NoPython_v3.0.0.zip` at `OPERA_QPRF_KNIME54_NoPython_v3.0.0/OPERA_QPRF_Reporter_NoPython_KNIME54_v3.0.0.knwf`. The outer ZIP SHA-256 is `b331bcd0a634a6e76c08932a600fecaefc53e1f5c0c2925357ba2e1fa4a0be04`. The table identifies the embedded workflow itself, not its outer distribution ZIP.

Where present, publication preparation omits an unused reference presentation and replaces absolute development-only manifest paths. Scientific assets and node settings remain unchanged. These documentation/package changes and repackaging can give a publication archive a different checksum from its original development archive. Use the checksums supplied with the publication assets to verify downloads; do not substitute the original checksums above for publication-asset verification.

## Ongoing maintenance

- Retain the inherited 4.x version labels instead of renumbering the project as 1.0 merely because GitHub publication is new.
- Add changes to `CHANGELOG.md` and the appropriate release notes before tagging a new version.
- Record GUI/batch smoke tests and visual inspection separately from static or archive-derived checks.
- Keep the scientific coverage inventory synchronized with implemented logic and actual tests.
- Review new model mappings, source documents, units, identity correspondence and descriptor definitions before claiming support for another endpoint.
- Preserve raw input evidence, cache behavior and offline gates when changing report content or organization.

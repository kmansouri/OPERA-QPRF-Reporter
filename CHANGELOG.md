# Changelog

The version labels below were established before this GitHub repository was created. Historical snapshots are imported into Git when this repository is published; their import commits are not the original development commits. Original release dates have not been reconstructed or assigned.

Workflow package versions, KNIME versions, OPERA model versions and the bundled scientific content-library version are separate identifiers. The current workflow package is **4.2.1**, targets **KNIME Analytics Platform 5.4**, and retains scientific content-library identity **3.8.0** with later documented interpretation and presentation changes.

## 4.2.1 — Current publication snapshot

### Added

- Constraint-aware comparison of exported target predictions with exact experimental entries, bounds and intervals across the 13 covered continuous endpoints. Bounds and intervals are retained rather than converted to midpoints or exact residuals.
- BP/MP consistency warnings when the same source row contains a finite exported BP prediction below its MP prediction. Both values remain unchanged and are explicitly labeled as exported prediction context.
- Independent validation of CATMoS exported category codes, including incomplete or invalid calls.
- A 73-entry interpretation coverage inventory across the 14 covered models. The inventory distinguishes implemented cases, documented limits and deferred coverage; it is not a runtime condition table.

### Fixed

- Native domain/confidence charts use a consistent 0–1 axis. Neighbor-availability charts use a 0–5 count axis.
- The external-validation table heading is shortened to prevent truncation, with its historical-source qualifications retained in nearby prose.
- Internal subsection leads share a paragraph with the first following text in the longer native report views, reducing orphaned headings without adding browser captures.
- Chemical/model identifiers appear at Sections 2–8 in both report paths. These are section identifiers, not every-page running headers.
- Nonpositive CATMoS neighbor LD50 values are excluded from local error statistics while remaining visible in the original evidence.
- Exact-agreement guards reject nonzero numeric underflow and invalid nonpositive CATMoS values. Display rounding does not establish exact agreement.

### Preserved

- The compilation-cache and complete offline-branch fixes introduced in 4.2.0.
- The preferred input component at the start of the main canvas; manual and command-line interfaces; automatic model detection; combined/separate reporting; reports beside the input prediction file.
- All 14 bundled QMRFs, the original model calculations and valid-input numerical evidence.
- The 31 native report views, with no added processing nodes, joins or browser capture components for these changes.

### Validation and limits

Archive-derived checks cover 173 scenarios, 177 report payloads and 5,487 view-input comparisons, with additional boundary and targeted checks, including 90 content cases. Supplied KNIME 5.4 loaders accepted 516 XML configurations and 490 native node headers. These checks do not constitute full Analytics Platform execution, live HTTP verification, CEF/PDF rendering or a runtime benchmark. Maintainer GUI, batch and visual PDF checks are still required before labeling this publication snapshot stable.

Native KNIME 5.4 reporting does not expose the required page-number/running-header/footer settings. True page numbering is not implemented. FUB/CACO2 and other missing-QMRF endpoints have not been added.

See [4.2.1 release notes](release-notes/v4.2.1.md).

## 4.2.0 — Intermediate performance milestone

### Fixed

- Removed empty variable-binding settings from 211 legacy String Manipulation nodes. In the investigated KNIME 5.4 configuration path, the presence of these empty blocks triggered model-settings reloads that cleared compiled-expression caches.
- Enclosed both complete optional online lookup paths in native components, allowing inactive offline inputs to skip the 142 original internal processing nodes. Online settings, identity checks, request pacing and failure handling were retained.

### Improved

- Clarified supplied-identifier provenance versus bundled cross-references, historical QMRF validation headings and endpoint-specific RMSE scales.
- Added CATMoS response-band classification-boundary checks and cautions for exact prediction/experimental-record matches.
- Grouped native table introductions and figures with their captions; improved missing-neighbor displays and consistent numerical presentation.
- Separated workflow package identity from scientific content-library identity in the report colophon.

The maintainer reported that execution became fast on the receiving installation. No controlled A/B benchmark or universal speedup percentage was established. Later review found content and layout refinements that are addressed in 4.2.1.

This significant intermediate event is documented here without adding another selected snapshot tag. See [development history](docs/DEVELOPMENT_HISTORY.md).

## 4.1.1 — Intermediate lean-preparation and import repair

### Included

- Lean preparation using shared typed evidence, 40 native multi-output Expression nodes, fewer joins and no seed CSV readers inside the report component.
- Seventeen annotated main metanodes with the preferred input component outside them.
- Recursive timing CSV output beside the OPERA prediction input.

### Fixed

- Import metadata inherited from 4.1.0: unknown native Expression feature versions are stored as nonnull empty strings, and the chart seed annotation contains the required fields.

Slow configuration remained and was corrected in 4.2.0. This event is recorded in narrative history rather than retained as one of the three selected snapshot tags.

See [development history](docs/DEVELOPMENT_HISTORY.md).

## 3.8.0 and 4.0.1 — Intermediate scientific and organization work

- **3.8.0:** Established the scientific content-library identity retained by the latest package, including a separate model-specific researched mechanism library and structured pathway profiles. Later versions also added stronger accepted online identity/property enrichment and query/neighbor interpretation. These capabilities must not be attributed retrospectively to the simpler 3.6.1 mechanism prose.
- **4.0.1:** Organized independent preparation branches and report sections, retained the input controls on the main canvas, and repaired XML namespace serialization from 4.0.0. Parallel preparation alone did not resolve the configuration slowdown.
- **4.1.0:** Introduced lean preparation; its import-header issue was repaired in 4.1.1. The defective intermediate package is not selected for publication history.

## 3.6.1 — Selected middle snapshot: shared native reports

- Shared canonical report sections feed native HTML/PDF output, with an A4 report template and completed report/audit indexes.
- The report component contains 31 native views: 20 Text Views, 9 Table Views and 2 Bar Charts.
- GUI input controls, command-line operation, automatic model selection, combined/separate grouping and reports beside the input are present.
- Fourteen QMRFs and basic endpoint model/descriptor/mechanism profiles are bundled. Online behavior is gated request/status provenance, not the later automatically accepted identity/property enrichment.
- No runtime script-node factory is present. This is a reporting maturity milestone, not evidence of the latest scientific coverage or native runtime performance.

See [3.6.1 release notes](release-notes/v3.6.1.md).

## 3.0.0 — Selected beginning snapshot: native HTML foundation

- First selected native-node implementation: 106 existing KNIME nodes, 116 connections and no Python, Java Snippet, JavaScript, R or External Tool node.
- Model/QMRF profiles for 14 endpoints, native neighbor diagnostics, HTML QPRFs and original-row HTML audits.
- Root-variable configuration requires input and output paths; the historical interface differs from the current GUI/CLI defaults.
- No automatic PDF generation or native report-view component is present. Online mode records candidate HTTP request/status provenance rather than verified reference enrichment.
- Constructed and statically checked in its authoring environment; native KNIME execution was not established there.

See [3.0.0 release notes](release-notes/v3.0.0.md).

The initial Git import sequence retains **3.0.0 → 3.6.1 → 4.2.1**: native HTML foundation, shared native HTML/PDF reporting, and the current optimized interpretation/coverage engine. Earlier Python-based prototypes and every intermediate package are deliberately excluded from the snapshot trio.

## Future versioning

Retain the inherited 4.x version sequence. For future changes, use patch releases for compatible corrections, minor releases for compatible capabilities or model coverage, and major releases for documented interface or behavior changes that break compatibility. Do not retroactively claim that every historical version followed a formal semantic-versioning policy.

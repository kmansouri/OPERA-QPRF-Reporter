Historical development record. This is not the current setup or acceptance status; see README.md and VALIDATION.md.

OPERA QPRF Reporter 4.3.12 — KNIME Analytics Platform 5.4

Development/test build based on 4.3.11. GitHub publication remains pending satisfactory report review.

Only the OPERA prediction CSV is required. Supplied target and neighbor SMILES enable local depictions; missing structures or experimental responses are retained as missing and do not prevent an evidence-qualified report. Existing GUI options and command-line flow variables are unchanged. Outputs remain beside the OPERA input unless an output directory is explicitly supplied.

New in this version
- Figure interpretation compares the target prediction/experiment, neighbor observations and stored predictions on the documented response scale.
- Dominant signed discrepancies and cancellation in average bias are made explicit when exact paired data support them.
- Structural commentary reports available supplied representations without inventing similarity, material identity or mechanistic contributions.
- All exported exact-pair statistics and the retained-identity sensitivity subset are clearly distinguished.
- Repeated neighbor caveats are consolidated; rank-specific identifiers, source context and numerical facts remain.
- CATMoS LD50 remains linear mg/kg. Experimental constraints are never converted to exact points.
- Domain-table column widths and chart/heading layout are refined using existing native report views. The native report capture/writer sequence is retained.

Execution cost and dependencies
No new native nodes, online requests, chemistry calculations, readers, joins, report captures or loops. The existing 99-expression compact neighbor diagnostic is unchanged. Ten scalar report expressions are added to the canonical assembly node. Existing RDKit depiction nodes are retained; no additional RDKit calculations are introduced. No Python, R, Java Snippet or custom JavaScript execution is required.

Validation limits
Review VALIDATION_SUMMARY.json for exact tests and their scope. Serialized-expression and Java-equivalent tests do not establish native KNIME import, final Chromium pagination or runtime performance. Global page numbering and native PDF contents links are not promised by this build.

Recommended acceptance check
Run the same OPERA CSV offline in separate and combined modes. Check Section 2 evidence and conclusions, Section 4 figure interpretation and depicted values, title/table break behavior, all expected model PDFs/HTMLs, and timing. Run the online option separately to verify retrieval context remains additive.

Editable content locations
- Main input/options component: unchanged on the top-level canvas.
- Domain/report text: existing native nodes 274, 314 and canonical assembly 6002/6003.
- Per-neighbor relevance: metanode 14, nodes 369–374.
- Native views/layout: metanode 16; the legacy domain Table View data node is kept but its layout view is replaced by the existing Text View's canonical table.
- Bundled descriptors and QMRFs: data/assets. The historical QMRF versions are preserved; this update does not claim to update the model artifacts.

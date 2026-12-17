# Architecture and editing map

## Workflow structure

The main canvas retains the preferred input configuration component, GUI/CLI routing, seventeen annotated metanodes and the recursive timing collector. The source remains an ordinary KNIME workflow, with native nodes and the listed community extension. Most report preparation uses shared typed evidence and native multi-output Expression nodes; the native report component retains 31 views.

The numbered metanodes separate evidence preparation, interpretation and output while keeping the relevant switch and loop scopes together:

| Group | Responsibility |
|---|---|
| 01 | Preserve and normalize original exported fields. |
| 02 | Detect models, retain query values and attach model/QMRF profiles. |
| 03 | Map original neighbor fields and ranks. |
| 04–05 | Optional online query and neighbor lookup. |
| 06 | Neighbor identity and structural context. |
| 07 | Exact-pair eligibility and descriptive error diagnostics. |
| 08 | Exported descriptors, properties and labeled BP/MP prediction context. |
| 09 | Join shared evidence. |
| 10–11 | Query values, display preparation and shared interpretation. |
| 12–14 | Integrated assessment, figures, chemical rationale and neighbor relevance. |
| 15 | Canonical sections, constraint-aware interpretation and report grouping. |
| 16 | Native report views, HTML/PDF writing and output index. |
| 17 | Original source-row audit. |

## Offline and online execution

Groups 04 and 05 contain complete online lookup components behind the existing mode gates. An inactive offline input stops the component before its internal execution jobs are dispatched. This encloses 142 original online processing nodes while keeping the original request settings, pacing, identity checks, failure paths and outer merges.

Do not move an HTTP node outside these gates when editing. Online data are reference enrichment, with explicit source and acceptance status. They do not become proof of the executed QSAR-ready structure merely because a registry or name lookup returned a record.

## Performance correction to retain

Version 4.2.0 removed empty variable-binding settings from 211 legacy String Manipulation nodes. In the inspected KNIME 5.4 configuration path, an empty binding block still triggered a model-settings reload, discarding the compiled-expression cache. The node expressions and real variable references remained intact.

Keep that distinction when editing XML: absence of an unnecessary empty binding block is intentional. Do not remove real nonempty parameter bindings. Standard node dialogs remain the normal editing interface. The current revision adds interpretation outputs within existing native Expression nodes and narrow eligibility rules, without adding report views or browser captures.

## Assets and interpretation logic

Keep the [Core workflow data directory](../workflow/OPERA_QPRF_Core/data/) under version control. Relative to the workflow root, the following files supply model profiles, field mappings and interpretation records.

- `data/assets/model_metadata.csv`: model-level prose, validation, descriptor rationale and references.
- `data/assets/model_descriptors.csv` and field maps: descriptor definitions and source-field correspondence.
- `data/assets/qmrfs/`: the fourteen source QMRFs.
- `data/INTERPRETATION_COVERAGE.csv`: a documented case inventory, not an executable condition table.
- `data/VALIDATION_SUMMARY.json`: recorded validation scope and limits.

Runtime decisions also live in the named native nodes. Changing a coverage-inventory row alone does not implement a new rule. Extend handling and its tests first, then update model documentation, coverage and release notes. Keep all bundled readers relative to **Current workflow data area**.

## Report layout and timing

The native views remain directly inside their report component so their layout IDs resolve. The completion barrier waits for all views before capture. Fixed plot axes distinguish bounded indices (0–1) from neighbor-rank counts (0–5). Long prose leads share a paragraph box with their opening text, using supported rich-text elements rather than relying on removed pagination CSS.

Keep the four timing nodes at the root: recursive Timer Info inventories its containing workflow and components/metanodes. Moving it into a nested group would narrow the inventory. Native report rendering and actual performance must still be checked on the destination installation.

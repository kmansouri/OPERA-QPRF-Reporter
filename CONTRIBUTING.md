# Contributing

Please open an issue describing the endpoint, OPERA export version, KNIME 5.4 patch level, extensions and observed behavior before a substantial change. Include a minimal shareable input or synthetic reproduction, selected options, relevant errors and expected output. Do not upload confidential structures or full workspaces just to report a defect.

## Workflow edits

Work on a branch and edit an imported copy in KNIME. Preserve the source under `workflow/OPERA_QPRF_Reporter_NoPython/`. Before committing, reset execution state and review the changed XML/CSV files in GitHub Desktop. Keep required workflow `data/` assets; do not replace them with absolute local paths or copy platform/plugin installers into the repository.

The current contract is native/community KNIME nodes without Python or other script/external-tool runtime nodes. Preserve the offline lookup gates, source precision, scientific provenance, no-empty-binding cache correction and report completion barrier. Changes to the 31 native views need corresponding layout/ID review. Read the [architecture guide](docs/ARCHITECTURE.md) before reorganizing scopes.

## Scientific and documentation changes

Provide a source for a model definition, descriptor meaning, unit or validation change. Keep exported observations distinct from modeled references, interval evidence distinct from exact points, and descriptive neighbor diagnostics distinct from independent validation. Do not convert missing information into a mechanism or accuracy claim.

Add representative and boundary checks for conditional changes. Record what was evaluated with reference logic versus executed in KNIME, and whether PDF/CEF and live HTTP behavior were actually tested. Update the coverage inventory, change log and release notes. Do not claim regulatory acceptance or production readiness from loader checks alone.

## Release preparation

Use a fresh, reset workflow export. Attach the installable `.knwf` and its checksums to the matching GitHub tag/release; keep expanded source in Git. Preserve third-party notices and review author/license metadata. Never tag a different source snapshot with an existing version. Historical import commits should be identified as imports rather than backdated original development history.

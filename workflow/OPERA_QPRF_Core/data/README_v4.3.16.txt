Historical development record. This is not the current setup or acceptance status; see README.md and VALIDATION.md.

OPERA QPRF Reporter v4.3.16 - report wording maintenance
KNIME Analytics Platform 5.4; based on v4.3.15.

Changes
- Combined Section 5 has a neutral pooled-table introduction and model-specific counts derived from the bundled descriptor tables. Existing model notes, citations and all descriptor rows remain. Separate-mode descriptor sections are unchanged.
- Native and styled report headers consistently use Model / rank; all producing/filter/view references are updated together.
- Bundled identity name/mapping fields explicitly refer to the bundled catalogue. They do not negate a separately retrieved online PubChem candidate.

Execution and performance
Input GUI/CLI variables, auto model selection, report grouping, paths beside the input CSV, numerical values, diagnostic formulas, graph connections, online gates, local depiction cache, report captures and writer order are preserved. No nodes, columns, molecular calculations, web requests or report captures are added. Counts require a small combined-only string operation. This is not a newly measured runtime benchmark.

Validation
VALIDATION_SUMMARY.json describes actual serialized-expression reference tests and graph/settings checks for this patch, including all14covered models, combined subsets, empty descriptors, native label-column consistency and Java-string-expression checks.
MAINTAINER_VALIDATION_v4.3.15.json records reviewed maintainer native baseline evidence: five online separate PDFs and eight offline combined PDFs, 625distinct pages and45figures. Those are v4.3.15reports, not newly generated v4.3.16outputs.
New native import/pagination, CLI/headless, current HTML outputs and online failure paths remain unverified. The external release package includes README.md, RELEASE_NOTES_v4.3.16.md and VALIDATION.md with invocation examples and scoped release evidence. Historical QMRF, model and source versions remain unchanged.

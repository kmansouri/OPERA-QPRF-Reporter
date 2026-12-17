Historical development record. This is not the current setup or acceptance status; see README.md and VALIDATION.md.

OPERA QPRF Reporter 4.3.7 - KNIME Analytics Platform 5.4

Import this .knwf as a separate workflow and use the existing input configuration
component, or the same command-line variables as 4.3.6. The only required input
remains an OPERA prediction CSV. Existing automatic model selection, report
grouping, optional online mode, relative workflow-data resources and default
output beside the input file are retained. The scientific/reference library
version remains 4.3.4; the reporter build shown in reports is 4.3.7.

WHAT CHANGED
1. Complete raw SMILES/InChI/identifier strings are wrapped in the PDF appendix.
   Only the terminal display copy receives line breaks, in runs of 16 characters.
   Normal prose keeps natural word wrapping. Use the linked raw source audit
   for uninterrupted copy/paste; do not treat display newlines as part of SMILES.
2. The target-and-five-neighbor figure remains in Section4. It is taller, with
   larger structures and labels, while retaining all axes, values and units.
   The same SVG is used for styled HTML and native PDF reporting.
3. Individual exact-pair residuals now form a real five-column table, including
   combined reports with several endpoints. No observed value, stored modeled
   response, interval rule, residual or accuracy statistic is recalculated.
4. Section6 closing text gives endpoint-specific conditions for all 14 currently
   QMRF-covered families; physical endpoints no longer inherit biological
   route/metabolism boilerplate. No descriptor values are invented.
5. The duplicate-record sensitivity explanation is clearer.

PERFORMANCE AND DEPENDENCIES
Eleven existing-factory native nodes are added inside the existing prefix report
component for the small residual table. No extra report captures, RDKit
calculations, file readers, loops, online requests or extension requirements
are added. Scientific preparation stays parallel. The working 4.3.6 capture
gates and writer destinations are retained. Actual runtime was not benchmarked.
The workflow remains free of Python/R/Java/JavaScript script nodes.

VALIDATION
XML/graph and independent dependency checks passed. Reference-expression checks
covered 20 residual cases, all 14 endpoint closings, 26 supplied SMILES round-trips,
and four actual-case figure fixtures plus missing numeric values. Local A4/SVG
layout fixtures were inspected. KNIME 5.4/CEF was not executed here; generated
native report pagination and wrapping must be checked in your next run.

The older QMRFs and the exact executed OPERA model version are unchanged known
provenance limitations. This presentation update is not new model validation.
See PRESENTATION_UPDATE_v4.3.7.json for scope and validation details.

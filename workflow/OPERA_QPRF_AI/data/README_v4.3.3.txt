Historical development record. This is not the current setup or acceptance status; see README.md and VALIDATION.md.

OPERA QPRF Reporter 4.3.3 for KNIME 5.4

WHAT CHANGED
Adds an offline structure-response figure for each detected, covered model.
The figure depicts the target and its first five exported nearest neighbors,
the query prediction and exported range, and available experimental and
predicted neighbor values. All values come from the supplied CSV.
CATMoS LD50 remains in mg/kg on a linear axis. Existing log-scale endpoints
retain their exported values and documented units.

REQUIRED EXTENSIONS
Keep the existing KNIME Reporting, Views, Chemistry and Expressions extensions.
Install the KNIME5.4-compatible RDKit Nodes Feature and KNIME SVG Support.
No Python environment, R installation, Java snippet or custom JavaScript is
required. Extension installation is separate from an offline workflow run.
The workflow contains native KNIME and RDKit extension nodes only.

INPUT AND MANUAL USE
Import this archive as a fresh workflow. Open Choose OPERA file and options
on the main canvas. Select your OPERA prediction CSV and choose offline mode.
Keep combined for one report per chemical or select separate for one per model.
The target column is SMILES. Neighbor columns are Model_SMILES_neighbor_1..5;
the existing unprefixed SMILES_neighbor_1..5 are accepted for CATMoS.
Existing InChIKey columns are still supported for evidence, but do not encode
a drawable graph. If SMILES are absent, the figure retains response values
and uses Structure unavailable placeholders. No online resolver is invoked
by the drawing branch. The current online option retains its prior behavior.

OUTPUTS
Native HTML and PDF are written beside the input CSV by default. All model
figures are appended to their chemical report as native vector image pages.
The styled HTML companion includes the same SVG figures in the neighbor
section. Combined reports keep all covered model figures for that chemical;
separate reports contain the relevant single-model figure.

WINDOWS BATCH EXAMPLE
Use absolute paths and run the same KNIME5.4 installation with its extensions:
"C:\KNIME\knime.exe" -nosplash -application org.knime.product.KNIME_BATCH_APPLICATION -workflowFile="C:\workflows\OPERA_QPRF_Reporter_KNIME54_v4.3.3.knwf" -reset -nosave -workflow.variable=opera_csv,"C:\data\test_txt-smi_OPERA2.9Pred_with_SMILES.csv",String -workflow.variable=internet_mode,offline,String -workflow.variable=report_layout,combined,String

OPERA may call this same KNIME batch interface after it finishes writing its
prediction CSV. This archive does not itself modify or install an OPERA GUI
or command-line integration. The root variables and output-folder behavior
remain those documented by the v4.2.1 workflow.

INTERPRETATION AND TRACEABILITY
Input SMILES are depicted as provided, not inferred to be the executed
QSAR-ready structures. Export original/QSAR-ready forms explicitly from OPERA
when that provenance is available. The capped range is not automatically a
calibrated 95% interval. Censored and interval observations remain text;
they are not converted to fabricated exact experimental points. Missing
observations remain missing. Existing predictions are never recalculated.

VALIDATION STATUS
The native KNIME5.4 Expression engine checks the supplied 40 chemical/model
cases and the edge fixtures listed in STRUCTURE_FIGURE_EXPRESSION_TESTS.json.
New node settings were checked against supplied KNIME binaries/exports, with
genuine KNIME XML loading and independent graph/cardinality inspection.
Full KNIME GUI/batch execution, RDKit drawing and final CEF/PDF capture were
not available in this environment. Test this exact archive in your KNIME5.4
installation and inspect its reports and timings before production use.

4.3.3 EXPORT FIX
The native HTML and PDF destinations are restored from the current per-report snapshot after the figure reports are collected. Both writers use fresh qprf_export_* variables. Output filenames, grouping, scientific content and figures are retained.

4.3.3 REPORT CAPTURE CONFIGURATION CORRECTIONS
Removes the obsolete active availability chart and caption that were missing from the report layout, their exclusive preparation chain, and the empty layout row. All remaining report views occur in the layout. Corrects Merge Variables additional-port declarations and completion connections. The structure-response SVG appendix, original data values, units, QMRFs, report grouping and fresh writer destinations are retained.
Import as a new workflow and execute it. Native KNIME/CEF report capture has not been executed in the build environment. If Component Output still fails, retain knime.log from that run; the blank console error does not expose the underlying cause.

4.3.3 SECTION 4 FIGURE PLACEMENT
The structure and response figure is now inserted after the nearest-neighbor discussion in Section 4, before Section 5 in native HTML and PDF, matching the styled HTML order. Native report capture uses two report components (Sections 1-4 and Sections 5-8) with the existing figure pages between them. The figure loop still handles all selected models. Page breaks keep the figure together. No scientific interpretation or source values are changed.
Import this package as a new workflow. Native KNIME/CEF rendering has not been executed in the build environment.

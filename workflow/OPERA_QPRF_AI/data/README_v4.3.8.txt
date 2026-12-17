Historical development record. This is not the current setup or acceptance status; see README.md and VALIDATION.md.

OPERA QPRF Reporter 4.3.8 - KNIME Analytics Platform 5.4

Import this as a new workflow and use the existing input component on the main
canvas or the same command-line variables as 4.3.7. The OPERA output CSV remains
the only required data input. Output defaults to the input file's directory.

REPORT IMPROVEMENTS
- The opening summary collects each model's response scale, prediction,
  exported range, target experiment, domain/confidence labels and pair counts.
- A contents guide lists the eight sections. Styled HTML has section anchors.
- Combined reports show shared chemical/run provenance, property context and
  selected common interpretation/version notes once. Every model-specific
  assessment, QMRF/statistic, descriptor row, rationale and source is retained.
- Neighbor descriptions and overview status cells agree with the existing
  target-match filter. A matching DTXSID can be noted alongside exact supplied
  SMILES correspondence. Additional identifier evidence is disclosed without
  silently changing statistical exclusions.
- Shared supplied graphs with different identifiers are qualified. A cached
  benzylsodium/reference-form note documents the specific supplied-neutral-graph
  case observed in the test reports. It does not change a structure or infer
  which graph OPERA executed. See FORM_CORRESPONDENCE_REFERENCE_v4.3.8.json.
- Residual model/rank cells include explicit units/scales. Numeric cells and
  all original error/eligibility calculations are unchanged.
- Native report audit references show an exact same-folder filename and opening
  instructions. This removes temporary KNIME print-server audit links. Styled
  HTML retains its clickable relative link.

PAGINATION AND LINKS
Physical PDF page numbers and PDF bookmarks are not added: no supported native
KNIME5.4 setting was verified for numbering the concatenated report. The PDF
contents guide lists section names without invented page numbers. Native PDF
audit references are portable text, not clickable relative PDF annotations;
open the named HTML audit beside the PDF. Keep report/audit files together.
Final page breaks and page-count reduction need a native KNIME run.

PERFORMANCE AND DEPENDENCIES
Scientific preparation stays parallel. Eleven existing-factory native nodes
provide the small cover table inside the existing prefix report capture.
There are no added report captures, file readers, joins, loops, network calls
or RDKit calculations. Existing capture sequencing and writer destination
restoration are retained. Runtime has not been benchmarked for this build.

Keep the existing KNIME5.4-compatible Reporting, Views, Expressions, Chemistry,
SVG, QuickForms, JSON/REST, RDKit and Vernalis Flow Control features installed.
Inactive online branches still need their node definitions to load. No Python,
R, Java Snippet or custom JavaScript script nodes or environments are required.
The native KNIME Expression settings remain editable in KNIME.

VALIDATION
Actual serialized expressions passed identity/form, units/link and content
checks. Independent review confirmed graph/capture/variable lineage and
unchanged scientific calculations. Cover summary fixtures used all 25 baseline
model results from five combined PDFs. Local A4 previews fit those summaries
on one page; they are not regenerated native reports. This exact 4.3.8 archive
has not been executed in KNIME/CEF here. Test separate and combined reports in
your KNIME5.4 installation and retain logs if a native node reports an error.

Reporter build: 4.3.8. Scientific/reference content library: 4.3.4.

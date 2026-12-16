Historical development record. This is not the current setup or acceptance status; see README.md and VALIDATION.md.

OPERA QPRF Reporter 4.3.10 — compact neighbor checks

Target: KNIME Analytics Platform 5.4 with the existing native/community
extensions. No Python, R, Java Snippet, custom JavaScript, external command
or LLM environment is needed by the workflow.

CHANGES
- Remove the v4.3.9 runtime salt-code extraction, alias reconciliation,
  verification/status interpretation and salt-conflict comparisons.
- Return the neighbor diagnostic block to a compact implementation. Preserve
  registered CAS/DTXSID target matching, repeated-record handling, exact-pair
  eligibility and full/sensitivity MAE, RMSE, bias and class summaries.
- Treat supplied graph or structure-identifier correspondence as qualified
  context; it does not by itself establish a same-material target match.
- Keep a short static implementation note for models with documented OPERA
  salt handling. OPERA performs that processing during prediction; this
  reporter does not independently assess its descriptor-matrix salt codes.
- Preserve the report figures, layout components, input options, offline
  gates, online enrichment, local depiction cache and writer sequence.

INPUT AND OUTPUT
Import the .knwf as a fresh workflow in KNIME 5.4. Open Input and options on
the main canvas, select the OPERA prediction CSV and choose offline/online
and combined/separate reports. Model selection remains automatic. The CSV
is the only required data input; reports default beside that CSV.

COMMAND LINE — EXISTING INTERFACE
"C:\KNIME\knime.exe" -nosplash -application org.knime.product.KNIME_BATCH_APPLICATION -workflowFile="C:\workflows\OPERA_QPRF_Reporter_KNIME54_v4.3.10.knwf" -reset -nosave -workflow.variable=opera_csv,"C:\data\example_OPERA2.9Pred.csv",String -workflow.variable=internet_mode,offline,String -workflow.variable=report_layout,combined,String

Use internet_mode,online,String for the existing PubChem enrichment and
report_layout,separate,String for one report per model. An imported workflow
directory can be supplied with -workflowDir instead of -workflowFile.

PERFORMANCE CHECK
The supplied v4.3.9 timings measured node 3:10012:13470 at 94.762 seconds
online and 88.776 seconds offline. This version removes its expanded salt
analysis and reduces the serialized processing block. This is a structural
optimization, not a measured native KNIME speedup. For a like-for-like check,
reset/run the same input offline, then compare that node's latest execution
time in the generated timings CSV. Loop/component timings overlap and must
not be summed as end-to-end elapsed time.

VALIDATION
See VALIDATION_SUMMARY.json and COMPACT_PROCESSING_UPDATE_v4.3.10.json for
the actual regression and dependency checks. The authoring environment has
no full KNIME 5.4/CEF runtime: native import, elapsed time and final PDF/HTML
pagination require a user run. The earlier version's successful native
reports are baseline evidence, not execution of this exact archive.

Reporter/scientific content library: 4.3.10.
Historical model/QMRF and base reference-catalogue versions retain their own
identifiers; the base offline catalogue remains 4.3.4.

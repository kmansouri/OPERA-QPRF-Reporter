# Run the AI reporter

Import the reporter into KNIME Analytics Platform 5.4. The prediction CSV is the only required user data file. Keep the exported identifiers and model field names intact. The workflow detects supported endpoints with populated predictions. It uses available domain, confidence, observation, neighbor and descriptor fields as evidence. Model profiles and QMRFs are bundled. [Installation](INSTALLATION.md)

## Desktop report

1. Open **Input and options** and select your OPERA prediction CSV. Choose a writable output folder or use the CSV's folder.
2. Choose the source rows and layout. **Combined** groups populated endpoints for a chemical. **Separate** creates a report for each chemical and endpoint.
3. Choose the PubChem lookup mode. **Offline** uses bundled references. **Online** enables source-qualified PubChem lookup. Select the optional AI mode independently.
4. Execute the workflow. Open the styled HTML or PDF and review the raw source-row audit when a value, bound or identifier needs checking.

| Optional AI interpretation | What happens |
| --- | --- |
| **off** (default) | Writes the standard report. |
| **prepare** | Prepares the evidence and prompt locally for inspection. Use offline PubChem for a wholly offline run. |
| **online** | Prompts for a Groq key in the KNIME desktop workbench. Confirming sends selected evidence for the ready chemicals to Groq. An accepted draft appears in Section 7 for scientific review. Cancelling the prompt or rejecting the response preserves the standard assessment. |

Leave the root `llm_mode` blank to use the form setting. The preflight CSV records the provider outcome. [Packaged AI mode and response guide](../workflow/OPERA_QPRF_AI/data/README.md)

## Batch preparation on Windows

This example uses a local clone, a KNIME 5.4 installation with the required extensions and an existing writable output folder. Adjust paths for the machine running KNIME. It prepares the AI evidence with PubChem offline.

```bat
"C:\KNIME\knime.exe" -nosplash -application org.knime.product.KNIME_BATCH_APPLICATION -workflowDir="C:\repos\OPERA-QPRF-Reporter\workflow\OPERA_QPRF_AI" -reset -nosave -workflow.variable=opera_csv,"C:\data\example_OPERA2.9Pred.csv",String -workflow.variable=output_dir,"C:\data\qprf-output",String -workflow.variable=internet_mode,offline,String -workflow.variable=llm_mode,prepare,String -workflow.variable=report_layout,combined,String
```

`row_start` and `row_end` select zero-based inclusive source rows. Output filenames use one-based source-row numbers. Optional metadata variables include `report_assessor`, `report_date`, `intended_use`, `executed_model_version`, `executed_structure_record` and `adequacy_review`. Keep the desktop workbench available when choosing provider-assisted execution.

## Output files

| Output | Filename |
| --- | --- |
| Native HTML and PDF | `<stem>_QPRF_row_<row>_<endpoint-or-combined>.html` and `.pdf` |
| Styled HTML | `<stem>_QPRF_row_<row>_<endpoint-or-combined>_styled.html` |
| Source-row audit | `<stem>_OPERA_raw_row_<row>.html` |
| Runtime diagnostics | `<stem>_QPRF_timings.csv` |
| Optional AI preparation and provider status | `<stem>_QPRF_ai_evidence.csv` and `<stem>_QPRF_ai_preflight.csv` |

For the separate document investigation, select a Core finding and the assessor-approved excerpts. The companion writes the request and validated response to new files chosen by the assessor. Its caffeine fixture includes each input for an offline replay. [Companion guide](../tools/ai/investigation/knime-companion/README.md) · [Caffeine fixture](../examples/ai-investigation/caffeine/core-export/README.md)

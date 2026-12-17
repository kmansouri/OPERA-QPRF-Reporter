# Usage

## Input contract

Supply an OPERA prediction CSV, with the exported identifier and supported model field names intact. The workflow detects supported populated models automatically. A file may contain one chemical or multiple rows and models. Nearest-neighbor, descriptor or experimental fields are optional evidence; their absence limits interpretation instead of authorizing reconstruction.

Only the prediction CSV is mandatory user data. The model/QMRF profiles and supporting assets are included in the workflow. The synthetic fixture in `examples/` demonstrates a minimal file shape with invented values; it is not an OPERA prediction or validation dataset.

## Manual operation

1. Open **Input and options**, the input component at the beginning of the main canvas.
2. Select **OPERA prediction CSV (required)**.
3. Select the PDF layout per chemical: `combined` combines detected supported models for a chemical, while `separate` creates a report per chemical/model.
4. Set optional internet lookup to `offline` or `online`.
5. Select all source chemicals or the first-chemical option as needed, then execute the workflow.

Offline uses bundled model and reference context without executing the HTTP branches. Online activates PubChem reference requests with guarded identity acceptance, ambiguity/failure status and provenance. It does not call a live LLM or replace the exported OPERA prediction with a web value.

## Review the caffeine CATMoS figure

1. Copy the [caffeine CATMoS input](../examples/core-selected-findings/caffeine_CATMoS_input.csv) to a writable folder. Select it in **Input and options**. Choose offline mode and separate reports. Run the workflow.
2. Open the `_CATMoS_styled.html` and `_CATMoS.pdf` reports. Find **Figure 2, Target and neighbor evidence**. The target and neighbor 1 each have an experimental LD50 of 280–368 mg/kg. The blue whisker on each row spans those bounds. The rows share a CAS number and the same observed range. Check the study provenance before counting them as independent observations.
3. Compare the two target intervals. The orange bar spans the exported prediction range of 150–480 mg/kg and the hollow orange marker is the 269 mg/kg prediction. Neighbor 1's stored 244.13 mg/kg prediction falls below its blue interval. Neighbor 5 has a single measured LD50 of 253 mg/kg, shown as a solid blue dot.

The whisker endpoints come directly from the experimental entry. They describe what the input reports and do not establish a statistical confidence level. A one-sided value keeps its qualifier in the text. Missing experiments have no blue mark. Ranges and bounds do not supply point observations for error calculations. A neighbor drawing depicts the supplied structure. Use the source identifiers and study records to check the chemical identity and measurement.

## Windows command line

Use an absolute path to KNIME, the workflow and the input CSV. This is the same KNIME batch interface used by the manual workflow's root variables:

```bat
"C:\KNIME\knime.exe" -nosplash -application org.knime.product.KNIME_BATCH_APPLICATION -workflowFile="C:\workflows\OPERA_QPRF_Core_KNIME54_v4.7.0-rc.1.knwf" -reset -nosave -workflow.variable=opera_csv,"C:\data\example_OPERA2.9Pred.csv",String -workflow.variable=internet_mode,offline,String -workflow.variable=report_layout,combined,String
```

For an imported or cloned expanded workflow, replace `-workflowFile=...` with:

```text
-workflowDir="C:\repos\opera-qprf-reporter\workflow\OPERA_QPRF_Core"
```

Use `internet_mode,online,String` for live enrichment or `report_layout,separate,String` for per-model reports. The mandatory data argument is `opera_csv`; the other shown flags make the intended mode explicit. The `-reset -nosave` options avoid retaining an executed workflow state during batch use. Batch execution still performs native report capture and PDF writing.

## Available root variables

| Variable | Stored type | Meaning/default |
|---|---|---|
| `opera_csv` | String | Prediction file; the initial `init` value selects the GUI route. |
| `output_dir` | String | Blank uses the input folder. |
| `endpoints` | String | Blank/initial value means automatic supported-model detection. |
| `internet_mode` | String | Default `offline`; `online` enables live lookup. |
| `report_layout` | String | Default `combined`; `separate` selects per-model files. |
| `row_start` | Integer | Zero-based inclusive first row; initial sentinel resolves to `0`. |
| `row_end` | Integer | Zero-based inclusive last row; default `-1` means all remaining rows. |
| `csv_delimiter` | String | Comma by default. |

Optional String variables `report_assessor`, `report_date`, `intended_use`, `executed_model_version`, `executed_structure_record` and `adequacy_review` supply report metadata. Blank values remain unspecified; supplying a name or statement does not itself perform a scientific assessment. The row labels printed in output filenames are one-based source-row labels, even though the advanced row filter is zero-based.

## Output files

For an input stem such as `example_OPERA2.9Pred`, outputs default beside the CSV:

| Output | Pattern |
|---|---|
| Native HTML | `<stem>_QPRF_row_<row>_<endpoint-or-combined>.html` |
| PDF | `<stem>_QPRF_row_<row>_<endpoint-or-combined>.pdf` |
| Authored-style HTML companion | `<stem>_QPRF_row_<row>_<endpoint-or-combined>_styled.html` |
| Raw source-row audit | `<stem>_OPERA_raw_row_<row>.html` |
| Selected Section 7 findings and ordered source records | `<stem>_QPRF_selected_findings.tsv` |
| Recursive native timing table | `<stem>_QPRF_timings.csv` |

Review the raw audit when precision, experimental censoring or field interpretation is in question. Displayed values use the existing two-decimal/scientific-notation policy; source text and calculation inputs are not replaced with rounded display values. Timing fields can include framework waits and overlapping work, so do not sum all node times as elapsed workflow time.

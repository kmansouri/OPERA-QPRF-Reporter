# QPRF AI document investigation companion for KNIME 5.4

Import `QPRF_AI_Document_Investigation_Pilot_KNIME54_v0.2.0.knwf` into a separate KNIME 5.4 workspace. This two-node companion uses the Java Snippet extension already used by QPRF AI. The node runs the packaged Java validator locally. The input finding comes from the reporter. The assessor selects the record-specific excerpts and page or table locators.

## Run

Set the following **String** workflow variables in Workflow Configuration. Supply absolute local file paths. For each execution choose an output filename that does not already exist.

| Variable | Select a Core finding | Prepare | Validate |
| --- | --- | --- | --- |
| `operation` | `project-core` | `prepare` | `validate` |
| `finding_tsv` | Full Core selected-findings TSV | Selected TSV or four-column finding | Same finding file |
| `core_finding_id` | Exact stable finding ID | Leave blank | Leave blank |
| `excerpts_tsv` | Leave blank | Selected, field-scoped excerpts | Same excerpt table |
| `response_tsv` | Leave blank | Leave blank | Response TSV to check |
| `output_file` | New selected TSV | New request JSON | New accepted TSV |

For the caffeine rank 4/5 investigation, select `source_row_1.LogP.largest_with_reversal` in the Core output. Pass the resulting selected TSV to both subsequent operations. The separate target-study question remains in the full export. The prepared request includes the exported question and comparison in Core's order.

Execute the workflow. Read the second node's output table for the selected finding and record count, or the request SHA-256. In batch mode, pass the required variables with `-workflow.variable=<name>,<value>,String`. A failing validation stops the node. A successful validation writes the cited values and explicit missing fields.

For an end-to-end example, the [native Core caffeine replay](../../../../examples/ai-investigation/caffeine/core-export/README.md) includes the full export, the selected evidence cells and the matching hand-authored response. It exercises all three operations offline. The [earlier fixture](../../../../examples/ai-investigation/caffeine/README.md) also exercises preparation and validation from a four-column finding.

## Maintainer build

From the repository root, point the generator at the verified dev.10 workflow and canonical Java source. Use an existing Python 3 standard-library runtime and JDK with `javac --release 17`. Package creation uses an unused destination. End users run the imported workflow with KNIME's own runtime.

```powershell
python tools/ai/investigation/knime-companion/build_companion.py --baseline workflow/OPERA_QPRF_Reporter --source tools/ai/investigation/DocumentInvestigation.java --output QPRF_AI_Document_Investigation_Pilot_KNIME54_v0.2.0.knwf
```

The package's `data/manifest.json` records the Core ancestor, tested Core release and its archive hash, AI baseline, Java source hash and hashes of the node settings, workflow and bundled JAR. The generator adds a Java package declaration so the KNIME snippet can call the same investigation API as the command-line tool.

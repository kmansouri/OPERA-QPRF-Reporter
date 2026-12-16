# QPRF AI document investigation companion for KNIME 5.4

Import `QPRF_AI_Document_Investigation_Pilot_KNIME54_v0.1.0.knwf` into a separate KNIME 5.4 workspace. This two-node companion uses the Java Snippet extension already used by QPRF AI. The node runs the packaged Java validator locally. The input finding comes from the reporter. The assessor selects the record-specific excerpts and page or table locators.

## Run

Set the following **String** workflow variables in Workflow Configuration. Supply absolute local file paths. For each execution choose an output filename that does not already exist.

| Variable | Prepare | Validate |
| --- | --- | --- |
| `operation` | `prepare` | `validate` |
| `finding_tsv` | Selected finding table | Same finding table |
| `excerpts_tsv` | Selected, field-scoped excerpts | Same excerpt table |
| `response_tsv` | Leave blank | Response TSV to check |
| `output_file` | New request JSON file | New accepted TSV file |

Execute the workflow. Read the second node's output table for the operation status and request SHA-256. In batch mode, pass the five names with `-workflow.variable=<name>,<value>,String`. A failing validation stops the node. A successful validation writes the cited values and explicit missing fields.

The repository's `examples/ai-investigation/caffeine/` contains the offline replay case. Start in prepare mode with its finding and excerpt tables. Inspect the generated JSON, then use validate mode with the corresponding fixture response. The supported values come from the cited QPRF table; primary-study methods and conditions require additional assessor-selected sources. Neither operation calls a provider.

## Maintainer build

From the repository root, point the generator at the verified dev.10 workflow and canonical Java source. Use an existing Python 3 standard-library runtime and JDK with `javac --release 17`. Package creation uses an unused destination. End users run the imported workflow with KNIME's own runtime.

```powershell
python tools/ai/investigation/knime-companion/build_companion.py --baseline workflow/OPERA_QPRF_Reporter --source tools/ai/investigation/DocumentInvestigation.java --output QPRF_AI_Document_Investigation_Pilot_KNIME54_v0.1.0.knwf
```

The package's `data/manifest.json` records the Core ancestor, AI baseline, Java source hash and hashes of the node settings, workflow and bundled JAR. The generator adds a Java package declaration so the KNIME snippet can call the same investigation API as the command-line tool.

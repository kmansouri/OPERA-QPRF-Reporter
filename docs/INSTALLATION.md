# Install the AI workflows in KNIME 5.4

| Workflow | Choose it for | KNIME archive |
| --- | --- | --- |
| AI reporter 4.7.0-dev.11 | Generate HTML and PDF reports from an OPERA prediction CSV, with optional AI interpretation in Section 7. | [Download reporter](../packages/ai/OPERA_QPRF_Reporter_KNIME54_v4.7.0-dev.11.knwf?raw=true) |
| Document investigation companion 0.2.0 | Prepare an evidence request for a selected finding and validate a saved response against supplied document excerpts. | [Download companion](../packages/ai/QPRF_AI_Document_Investigation_Pilot_KNIME54_v0.2.0.knwf?raw=true) |

Both archives are also in `packages/ai/` in a checkout of this branch. Compare the SHA-256 of your download with the [package checksums](../packages/ai/SHA256SUMS).

1. Open KNIME Analytics Platform 5.4. Import the required `.knwf` as a new workflow. Use a separate workspace and output location for a companion investigation.
2. If KNIME identifies missing nodes, install their compatible extensions and reimport the workflow. The complete reporter uses the providers listed in the [dependency inventory](DEPENDENCIES.md). The companion uses KNIME Base and Java Snippet.
3. For the reporter, open **Input and options** on the main canvas. Select an OPERA prediction CSV, choose offline PubChem and leave **Optional AI interpretation** set to **off** for a first report. The output directory defaults to the CSV's folder. [Reporter usage](USAGE.md)
4. For the companion, configure the input and output paths in the workflow variables. The caffeine example supplies a Core export, document excerpts and a hand-authored response for an offline run. [Companion instructions](../tools/ai/investigation/knime-companion/README.md) · [Caffeine replay](../examples/ai-investigation/caffeine/core-export/README.md)

To edit the reporter, import the [expanded source folder](../workflow/OPERA_QPRF_AI) as an existing KNIME workflow. Keep its complete `data/` tree so the bundled QMRFs, mappings and reference material resolve.

## Troubleshooting

- **Missing structure drawings.** Check for supported target or neighbor SMILES and the chemistry, RDKit and SVG providers in the dependency inventory.
- **HTML without PDF.** Inspect the PDF Writer error and test KNIME Reporting on the same installation.
- **Unexpected output folder.** Check the `output_dir` workflow variable and write access to the destination.
- **Provider outcome.** For AI preparation or an online review, inspect `*_QPRF_ai_preflight.csv`. The masked Groq key prompt requires the KNIME desktop workbench. [Reporter controls](../workflow/OPERA_QPRF_AI/data/README.md)

# Installation

## Platform and extensions

The workflow targets **KNIME Analytics Platform 5.4**. Download KNIME from its official distribution and install extensions through the KNIME extension installer. Use extension versions compatible with the 5.4 installation rather than copying a Windows `plugins/` directory into another platform.

The following dependencies are evidenced by node bundles in the workflow. Bundle names identify the node providers; they are not a complete environment lock file. Some functionality is installed with KNIME itself.

| Function | KNIME extension/provider | Evidenced bundle |
|---|---|---|
| Tables, grouping, joining, files, loops | KNIME core/base | `org.knime.core`, `org.knime.base` |
| String Manipulation, Rule Engine and Core Section 7 calculations | KNIME Java Snippet extension | `org.knime.jsnippets` |
| Multi-output native Expression | KNIME Expressions | `org.knime.base.expressions` |
| Text, Table and Bar Chart views | KNIME Views | `org.knime.base.views` |
| Report template and PDF writer | KNIME Reporting | `org.knime.reporting2` |
| JSON response parsing | KNIME JSON Processing | `org.knime.json` |
| HTTP requests | KNIME REST Client | `org.knime.rest` |
| Existing configuration controls | KNIME Quick Forms | `org.knime.js.quickforms` |
| Molecule Type Cast | KNIME Base Chemistry Types & Nodes | `org.knime.chem.base` |
| RDKit From Molecule | RDKit Nodes for KNIME | `org.rdkit.knime.nodes` |
| String to SVG and Renderer to Image | KNIME SVG Support | `org.knime.ext.svg` |
| Flow-control helpers | Vernalis community extension | `com.vernalis.knime.flowcontrol` |

All required node providers must be installed to import the complete workflow, including providers used only by the online branches. Offline mode prevents those branches' execution; it does not remove their node dependencies. Core uses a bundled Java Snippet for the Section 7 calculations and questions.

## Verify the Core release assets

Save the workflow, matching Core source ZIP and `SHA256SUMS` from the [Core 4.7.0 release](https://github.com/kmansouri/OPERA-QPRF-Reporter/releases/tag/v4.7.0) in one directory. From that directory, use `sha256sum -c SHA256SUMS` if available. On Windows, run the following in PowerShell and compare both hashes, case-insensitively, with the corresponding entries in `SHA256SUMS`.

```powershell
Get-FileHash -Algorithm SHA256 -LiteralPath 'OPERA_QPRF_Core_KNIME54_v4.7.0.knwf','OPERA_QPRF_Core_source_v4.7.0.zip'
```

## Import the release archive

1. Select the verified `OPERA_QPRF_Core_KNIME54_v4.7.0.knwf` archive.
2. In KNIME, use the workflow import command and choose the archive file.
3. Import as a fresh workflow with a distinct name. Do not reuse a previous partial import that skipped missing nodes.
4. If KNIME offers to install missing extensions, install the compatible providers and import again if needed.
5. Open the workflow. The input component should be visible at the beginning of the main canvas, followed by annotated metanodes.

Alternatively, import the expanded source folder at `workflow/OPERA_QPRF_Core/` as an existing workflow directory. Do not import the repository root itself as a KNIME workflow. Maintain the workflow's `data/` directory and its relative layout.

## First execution

Select the synthetic fixture or your OPERA prediction CSV, choose offline mode, and execute. Bundled readers use **Current workflow data area**. Output defaults to the input file's directory, so use a writable location.

The synthetic fixture checks interface behavior only. Complete the [manual smoke checks](VALIDATION.md) using representative real OPERA output before relying on report content. Native PDF rendering still uses KNIME's browser/reporting installation in both GUI and batch operation.

## Troubleshooting

- **Missing nodes:** inspect the missing factory/provider, install its matching extension and reimport. A plugin archive from another operating system is not an installation method.
- **Bundled CSV/QMRF not found:** restore the complete workflow `data/` tree and retain paths relative to the workflow data area.
- **HTML produced but no PDF:** inspect the report component and PDF Writer error. Confirm KNIME Reporting and its browser dependencies work with a minimal report in that installation.
- **Unexpected output folder:** clear the optional `output_dir` override to use the prediction CSV's folder; use an absolute input path in batch mode.
- **Slow Run all after manual XML edits:** keep the v4.2.x removal of empty legacy variable-binding blocks. Preserve real bindings and current flow-variable expression references. See [architecture](ARCHITECTURE.md).
- **Online failure:** inspect the report's lookup/provenance status. Failed or ambiguous retrieval must not be treated as verified target structure or experimental evidence. Offline mode remains available.

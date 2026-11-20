# OPERA QPRF Reporter v4.3.16

Automated QSAR Prediction Reporting Format (QPRF) reports from existing OPERA prediction CSV files, using editable KNIME nodes and bundled model documentation. The workflow targets **KNIME Analytics Platform 5.4** and generates PDF/HTML reports with endpoint-specific interpretation, applicability-domain and confidence explanations, neighbor evidence, local structure depictions and source audits.

This documentation is embedded in the imported workflow data area. The distributable archive is named OPERA_QPRF_Reporter_KNIME54_v4.3.16.knwf. See [release notes](RELEASE_NOTES_v4.3.16.md) and the precise [validation scope](VALIDATION.md).

This maintenance update corrects the scope of the combined descriptor-table introduction, model/rank column headings and bundled-versus-online identity labels. It retains v4.3.15's staged neighbor diagnostics and reporting architecture. Historical QMRFs retain their original model/document versions.

## Requirements and input

Use KNIME 5.4 with the existing required extensions: Expressions, Quick Forms, Views, Reporting, SVG Support, Chemistry Types, RDKit Nodes, Vernalis flow control, REST Client and JSON Processing, alongside the usual core/base nodes. Install compatible extensions before using a disconnected installation; even inactive branches need their node definitions installed. No separate Python/R installation, Java Snippet or custom JavaScript code is required. RDKit nodes draw supplied structures locally; this update adds no chemistry calculations.

The only mandatory external data input is a completed **OPERA prediction CSV** with recognized prediction columns and `MoleculeID`. One or multiple source rows are supported, and model selection is automatic for populated, recognized covered-model fields. Preserve original exported responses, ranges, experimental intervals/bounds and neighbor fields. Optional target `SMILES` and recognized model-prefixed `_SMILES_neighbor_1` through `_5` fields enable offline depictions. InChIKeys and CAS identifiers do not themselves encode drawable graphs.

Bundled QMRF-based content covers AOH, BCF, BioDeg, BP, HL, KM, KOA, Koc, LogP, MP, ReadyBiodeg, VP, WS and CATMoS. Documentation coverage is broader than the native execution evidence; see [Validation](VALIDATION.md).

## Run manually

1. Import the `.knwf` through KNIME's workflow import action and open it.
2. Open **Choose OPERA file and options** on the main canvas.
3. Select the completed CSV, offline/online mode, combined/separate reports and all/first source rows.
4. Apply the options and execute the workflow.

Keep root variable `opera_csv` at `init` or blank to use the graphical form. An explicit path selects the parameter route and bypasses that form, including when launched from the GUI.

By default, outputs are written **beside the input CSV**. `combined` produces one report per source row containing its selected models; `separate` produces a report per source row/model. Keep the PDF, HTML companions and parsed-row audits together. Repeating an input basename/group can overwrite matching outputs. Bundled resources remain relative to the current workflow data area.

## Command line and OPERA callers

These invocation examples match the serialized variable contract. **CLI/headless execution has not been verified by the supplied native GUI runs.** Use the same KNIME 5.4 installation/extensions that load the workflow successfully, and check that installation's batch help before deployment.

Windows Command Prompt, one command:

```bat
"C:\KNIME\knime.exe" -nosplash -application org.knime.product.KNIME_BATCH_APPLICATION -workflowFile="C:\workflows\OPERA_QPRF_Reporter_KNIME54_v4.3.16.knwf" -reset -nosave -workflow.variable=opera_csv,"C:\data\prediction_OPERA2.9.csv",String -workflow.variable=internet_mode,offline,String -workflow.variable=report_layout,combined,String
```

Linux terminal:

```sh
/opt/knime/knime -nosplash \
  -application org.knime.product.KNIME_BATCH_APPLICATION \
  -workflowFile="/opt/workflows/OPERA_QPRF_Reporter_KNIME54_v4.3.16.knwf" \
  -reset -nosave \
  "-workflow.variable=opera_csv,/data/prediction_OPERA2.9.csv,String" \
  "-workflow.variable=internet_mode,offline,String" \
  "-workflow.variable=report_layout,combined,String"
```

Replace paths with actual absolute paths. For an imported workflow folder containing `workflow.knime`, replace `-workflowFile=...` with `-workflowDir=...`; use only one selector. An OPERA adapter should launch an argument list after the CSV has been completely written, retain process status/logs and confirm successful report-file creation before presenting success. This package does not install or modify OPERA GUI/CLI controls.

| Root variable | CLI type | Purpose |
| --- | --- | --- |
| `opera_csv` | `String` | Required absolute CSV path for unattended execution |
| `internet_mode` | `String` | `offline` or `online`; blank defaults to offline |
| `report_layout` | `String` | `combined` or `separate`; blank defaults to combined |
| `output_dir` | `String` | Optional existing writable directory; blank uses the CSV parent |
| `endpoints` | `String` | Blank, `auto` or `all` for detected covered models; otherwise exact internal label or case-sensitive regular-expression filter |
| `row_start`, `row_end` | `int` | Zero-based inclusive selection; use `0,0` for the first row; end `-1` means through the last row |
| `csv_delimiter` | `String` | Comma by default |

For the first row only, add `-workflow.variable=row_start,0,int -workflow.variable=row_end,0,int`. Optional declaration variables are `report_assessor`, `report_date`, `intended_use`, `executed_model_version`, `executed_structure_record` and `adequacy_review`, all `String`. They do not introduce mandatory review steps or independently verify supplied declarations. Avoid embedded commas in simple CLI variable values because KNIME's argument format is comma-separated. Shell-quote arguments containing spaces or metacharacters.

## Offline and online interpretation

**Offline** reporting uses exported OPERA evidence, bundled QMRFs and interpretation tables, and local depictions of supplied SMILES. It requires no runtime internet or LLM. The workflow documents predictions; it does not rerun the OPERA QSAR models or reconstruct missing descriptor values.

**Online** activates gated PubChem queries for target/neighbor identity candidates and reference properties, including molecular weight, XLogP, polar surface area, hydrogen-bond counts, rotatable bonds and charge. Qualified property comparisons and retrieval provenance can enrich endpoint-specific interpretation. A provisional reference match does not verify the exact executed material or QSAR-ready graph. PubChem computed properties do not replace OPERA predictions, become OPERA descriptor values or constitute experimental validation. No runtime LLM, broad literature search or endpoint-study retrieval is included.

Global AD, local AD and confidence indices retain separate meanings and are interpreted together with retained neighbor evidence. They are not probabilities of correctness. Exported ranges are not automatically calibrated 95% intervals. CATMoS LD50 remains **linear mg/kg**; interval observations are not converted to invented exact points. Reports can be generated automatically without an interactive expert assessment step; intended-use adequacy remains a scientific judgment outside the generation procedure.

## Release evidence and remaining checks

The native v4.3.15 baseline was reviewed on 2026-11-19: five online separate-model PDFs plus eight offline combined PDFs, totaling **625 distinct pages and 45 structure-response figures**. The batch comprises eight input records, including repeated identities, rather than eight unique chemicals. v4.3.16 is a narrow wording/metadata patch; its new native PDF pagination and CLI/headless execution require confirmation. Current HTML comparison and online failure-path testing were not supplied. Full details are in [Validation](VALIDATION.md).

Related software: [OPERA](https://github.com/NIEHS/OPERA). The reporter does not establish regulatory acceptance or authenticate an archived OPERA execution merely from a filename/version label.

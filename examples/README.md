# Public report examples

## Core 4.7.0 caffeine reports

These reports were generated offline with the released workflow in KNIME 5.4. Each HTML report includes the input row, endpoint interpretation, and target and neighbor structures. The PDF preserves the workflow's print layout.

| Endpoint | HTML report | PDF report | Input used for caffeine |
| --- | --- | --- | --- |
| LogP | [Read HTML](https://kmansouri.github.io/OPERA-QPRF-Reporter/v4.7.0/caffeine/LogP.html) | [View PDF](reports/v4.7.0/caffeine/LogP.pdf) | [LogP and ReadyBiodeg CSV](core-result-interpretation/caffeine_LogP_ReadyBiodeg.csv) |
| ReadyBiodeg | [Read HTML](https://kmansouri.github.io/OPERA-QPRF-Reporter/v4.7.0/caffeine/ReadyBiodeg.html) | [View PDF](reports/v4.7.0/caffeine/ReadyBiodeg.pdf) | [LogP and ReadyBiodeg CSV](core-result-interpretation/caffeine_LogP_ReadyBiodeg.csv) |
| CATMoS | [Read HTML](https://kmansouri.github.io/OPERA-QPRF-Reporter/v4.7.0/caffeine/CATMoS.html) | [View PDF](reports/v4.7.0/caffeine/CATMoS.pdf) | [Row 1 of the CATMoS range fixture](core-result-interpretation/caffeine_CATMoS_observed_ranges.csv) |

To reproduce CATMoS on its own, use the [one-row caffeine CSV](core-selected-findings/caffeine_CATMoS_input.csv). It contains the same fields and values as row 1 of the three-row range fixture. The public copies keep the CSV basenames and omit the local validation directories. [Report filenames and SHA-256 checksums](reports/v4.7.0/caffeine/PROVENANCE.json) · [Run the example in KNIME](../README.md#run-the-caffeine-example-in-knime)

## Inputs for reproducing the Core checks

- [Result-interpretation fixtures](core-result-interpretation/) contain OPERA input rows for checking report covers and figures. The [Core checks guide](../tools/core_review/README.md) identifies the synthetic controls.
- [Selected-findings fixtures](core-selected-findings/) pair example inputs with expected TSV records for the source questions in Section 7.
- [Published reports](reports/v4.7.0/caffeine/) contain the complete caffeine examples and their checksums. The [report gallery](https://kmansouri.github.io/OPERA-QPRF-Reporter/) serves the HTML and PDF copies from the `gh-pages` branch.

## Historical 4.3.16 examples

The archived collection contains five **v4.3.16 offline separate-model PDFs** for one input record, 58-08-2. These are supplied native KNIME outputs from the repeat run: BP, CATMoS, LogP, MP and VP, totaling **94 pages**. They illustrate the available evidence and do not establish native execution of every covered endpoint or mode.

| 4.3.16 report | Endpoint scale | Structure-response figure |
| --- | --- | --- |
| [BP](reports/v4.3.16/offline/BP.pdf) | degrees Celsius | Page 11 |
| [CATMoS](reports/v4.3.16/offline/CATMoS.pdf) | linear LD50 mg/kg | Page 11 |
| [LogP](reports/v4.3.16/offline/LogP.pdf) | log10 P, dimensionless | Page 11 |
| [MP](reports/v4.3.16/offline/MP.pdf) | degrees Celsius | Page 11 |
| [VP](reports/v4.3.16/offline/VP.pdf) | log10(mm Hg) | Page 10 |

The [CATMoS figure](figures/CATMoS_structure_response.png) and [LogP figure](figures/LogP_structure_response.png) are direct crops rendered from page 11 of the corresponding 4.3.16 PDFs. The chemical depictions and values are not redrawn or recalculated.

### Online baseline

The [v4.3.15 online LogP PDF](reports/baseline/v4.3.15/online/LogP.pdf) is a **historical success-path baseline**, not a newly generated v4.3.16 online report. It retains its actual reporter version, retrieval timestamps, PubChem reference candidates/properties and original source URLs. It adds 20 baseline pages to this demonstration collection; the six historical PDFs total 114 pages. No v4.3.10 or historical combined-report PDFs are included.

### Convenience input and its provenance

[The one-row CSV](input/test_txt-smi_OPERA2.9Pred_with_SMILES.csv) was reconstructed earlier from the [historical parsed-row HTML audit](reports/historical/v4.3.7/separate/test_txt-smi_OPERA2.9Pred_with_SMILES_OPERA_raw_row_1.html). It contains 161 columns for one record. The CSV and included source audit are copied byte-for-byte from the earlier public example kit, with their hashes retained in [PROVENANCE.json](PROVENANCE.json).

This CSV is a convenience input for exploring the reporting workflow. It is **not** the original byte-for-byte input of the 4.3.16 PDFs, the unavailable eight-row batch input or a new OPERA calculation. The reports display an input basename beginning `test_smi_`, while attachment/audit names begin `test_txt-smi_`. That existing correspondence difference is preserved and is not asserted resolved.

### Public-copy edits for the historical PDFs

The absolute local input directory on page 2 is truly redacted, retaining exactly the displayed CSV basename. PDF document information/XML metadata are removed. Original attachments remain unchanged. Page text, figures, model values, report compilation timestamps and web links remain intact outside that directory field. Text, hyperlink and nonpath pixel comparisons at 144 dpi verify this scope on every page; [PROVENANCE.json](PROVENANCE.json) records source/public hashes and editing details.

The 4.3.16 combined descriptor introduction, v4.3.16 online execution, CLI/headless execution, 4.3.16 companion HTML comparison and online failure paths remain outside this collection's evidence. Reports retain historical QMRF/model limitations; an exported range is not automatically a calibrated 95% interval, and online computed properties are not experimental validation.

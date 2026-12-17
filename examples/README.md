# AI branch examples

- **AI reporter dev.11.** Use the [three-row CATMoS input](core-result-interpretation/caffeine_CATMoS_observed_ranges.csv) to examine experimental LD50 ranges in Figure 2. The [native KNIME receipt](../release-notes/ai/dev11-catmos-figure.json) identifies the caffeine case and two synthetic controls.
- **Investigation companion v0.2.0.** The [caffeine LogP example](ai-investigation/caffeine/core-export/README.md) uses the selected-finding export, assessor-selected source cells and a hand-authored response for a reproducible offline run.
- **Released Core 4.7.0.** The [public report gallery](https://kmansouri.github.io/OPERA-QPRF-Reporter/) contains separate HTML and PDF reports for caffeine LogP, ReadyBiodeg and CATMoS.

## Historical reporter output

The v4.3.16 collection contains five offline separate-model PDFs for caffeine (CAS 58-08-2). The native KNIME repeat run produced 94 pages across BP, CATMoS, LogP, MP and VP.

| v4.3.16 report | Endpoint scale | Structure-response figure |
| --- | --- | --- |
| [BP](reports/v4.3.16/offline/BP.pdf) | degrees Celsius | Page 11 |
| [CATMoS](reports/v4.3.16/offline/CATMoS.pdf) | linear LD50 mg/kg | Page 11 |
| [LogP](reports/v4.3.16/offline/LogP.pdf) | log10 P, dimensionless | Page 11 |
| [MP](reports/v4.3.16/offline/MP.pdf) | degrees Celsius | Page 11 |
| [VP](reports/v4.3.16/offline/VP.pdf) | log10(mm Hg) | Page 10 |

The [CATMoS figure](figures/CATMoS_structure_response.png) and [LogP figure](figures/LogP_structure_response.png) are direct crops rendered from page 11 of the corresponding current PDFs. The chemical depictions and values are not redrawn or recalculated.

## Online baseline

The [v4.3.15 online LogP PDF](reports/baseline/v4.3.15/online/LogP.pdf) is a **historical success-path baseline**, not a newly generated v4.3.16 online report. It retains its actual reporter version, retrieval timestamps, PubChem reference candidates/properties and original source URLs. It adds 20 baseline pages to this demonstration collection; all six PDFs total 114 pages. No v4.3.10 or historical combined-report PDFs are included.

## Convenience input and its provenance

[The one-row CSV](input/test_txt-smi_OPERA2.9Pred_with_SMILES.csv) was reconstructed earlier from the [historical parsed-row HTML audit](reports/historical/v4.3.7/separate/test_txt-smi_OPERA2.9Pred_with_SMILES_OPERA_raw_row_1.html). It contains 161 columns for one record. The CSV and included source audit are copied byte-for-byte from the earlier public example kit, with their hashes retained in [PROVENANCE.json](PROVENANCE.json).

This CSV is a convenience input for exploring the reporting workflow. It is **not** the original byte-for-byte input of the current PDFs, the unavailable eight-row batch input or a new OPERA calculation. The reports display an input basename beginning `test_smi_`, while attachment/audit names begin `test_txt-smi_`. That existing correspondence difference is preserved and is not asserted resolved.

## Public-copy edits

The absolute local input directory on page 2 is truly redacted, retaining exactly the displayed CSV basename. PDF document information/XML metadata are removed. Original attachments remain unchanged. Page text, figures, model values, report compilation timestamps and web links remain intact outside that directory field. Text, hyperlink and nonpath pixel comparisons at 144 dpi verify this scope on every page; [PROVENANCE.json](PROVENANCE.json) records source/public hashes and editing details.

The current combined descriptor introduction, v4.3.16 online execution, CLI/headless execution, current companion HTML comparison and online failure paths remain outside this collection's evidence. Reports retain historical QMRF/model limitations; an exported range is not automatically a calibrated 95% interval, and online computed properties are not experimental validation.

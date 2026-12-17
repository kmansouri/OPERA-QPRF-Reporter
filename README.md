# OPERA QPRF Reporter

Generate QSAR Prediction Reporting Format (QPRF) reports from existing OPERA prediction CSV files in **KNIME Analytics Platform 5.4**.

## Review Core 4.7.0-rc.1

Use the candidate files supplied for review. Verify both archives against `SHA256SUMS`, then import `OPERA_QPRF_Core_KNIME54_v4.7.0-rc.1.knwf` into KNIME 5.4. Choose **Input and options**, supply an OPERA CSV, select **offline** and choose **separate** to produce a PDF and HTML for each populated endpoint. The source ZIP includes the editable Core workflow and the caffeine CATMoS example. [Installation](docs/INSTALLATION.md) · [Caffeine example and expected figure](docs/USAGE.md#review-the-caffeine-catmos-figure)

The opening interpretation covers all 14 Core families. Figure 2 shows a blue whisker for a reported target or neighbor experimental LD50 interval and a separate orange bar for the target prediction range. Section 7 and its selected-findings TSV identify source records for follow-up. [Version history](CHANGELOG.md) · [Validation scope](docs/VALIDATION.md)

## Development workflows

Use the [Core workflow](workflow/OPERA_QPRF_Core) for key-free reporting. Its [build instructions](tools/core_review/README.md) reproduce the Core development package. The repository maintains the AI edition as a separate editable workflow.

### Optional AI workflow

The [AI workflow source](https://github.com/kmansouri/OPERA-QPRF-Reporter/tree/main/workflow/OPERA_QPRF_Reporter) contains the tested **v4.7.0-dev.10** edition. Its default mode produces the standard report. Choose `prepare` to inspect the evidence locally, or explicitly choose `online` for a provider-assisted draft with a masked key prompt. Section 7 labels an accepted draft. Cancelling the key prompt or rejecting a response preserves the standard report.

The [source-document investigation pilot](https://github.com/kmansouri/OPERA-QPRF-Reporter/blob/main/tools/ai/investigation/README.md) uses an assessor-selected finding and excerpts. The [caffeine replay](https://github.com/kmansouri/OPERA-QPRF-Reporter/blob/main/examples/ai-investigation/caffeine/README.md) runs offline. To reproduce the dev.10 archive from this checkout, run `python tools/ai/dev10_baseline.py reproduce <new-output.knwf>` in a maintainer environment. The expected digest is recorded in the [baseline provenance](https://github.com/kmansouri/OPERA-QPRF-Reporter/blob/main/release-notes/ai/dev10-baseline.json).

## Stable Core release

**Version 4.6.0** combines imported predictions, applicability-domain and confidence fields, exported neighbors, bundled QMRFs and endpoint interpretation in PDF and HTML reports. Complete deterministic reporting works offline. Optional online mode adds source-qualified PubChem identity, property and annotation evidence without an individual API key.

The workflow uses native KNIME and community-extension nodes. Routine reporting needs no separate Python or R environment, custom script nodes or runtime LLM service. It does not rerun the OPERA models.

## Get started with stable 4.6.0

1. Download `OPERA_QPRF_Reporter_KNIME54_v4.6.0.knwf` from this repository's Releases page.
2. Install KNIME 5.4 and the [required compatible extensions](docs/INSTALLATION.md).
3. Import the `.knwf` as a new workflow and open **Input and options** on its main canvas.
4. Select the completed OPERA prediction CSV, report layout and offline/online mode.
5. Execute the workflow. Reports are written beside the input CSV unless an output folder is supplied.

Defaults are **all chemicals, combined reports and offline mode**. The prediction CSV is the only required data input; QMRFs and reference tables are bundled. Assessor metadata is optional. See [Usage](docs/USAGE.md) for source-row selection, cache settings, outputs and command-line parameters.

## What is included

| Report content | Behavior |
| --- | --- |
| Predictions and experimental entries | Preserves imported endpoint scales, intervals, bounds and missing values; predictions are not recalculated. |
| Domain and confidence | Keeps global AD, local-domain and confidence fields distinct, with endpoint-specific interpretation. |
| Neighbor evidence | Separates stored modeled responses from experiments, identifies target/repeated-record matches and reports eligible local diagnostics. |
| Structures and figures | Draws supplied target/neighbor SMILES locally and presents structure-response figures on the documented endpoint scales. |
| Model rationale | Supplies versioned historical QMRFs, descriptor definitions and bundled scientific interpretation. |
| Optional PubChem evidence | Retains source wording, values, units, conditions, identifiers, references and request outcomes, with conservative qualification. |
| Provenance | Supplies parsed input-row audits, a 53-field observation export and a 13-field request export in Online mode. |

New in this release are structured observations, stronger source-origin and publication safeguards, targeted environmental-fate sections and corrections to CSV quoting, source ordering and request-heading metadata flow. EPA API retrieval/configuration has been removed. See [CHANGELOG](CHANGELOG.md).

## Coverage and validation

Bundled QMRF-based content covers **AOH, BCF, BioDeg, BP, HL, KM, KOA, Koc, LogP, MP, ReadyBiodeg, VP, WS and CATMoS**. Automatic selection follows populated, recognized prediction fields in the input; it does not invent missing endpoint results.

The 4.6.0 baseline acceptance covers 11 populated models for one chemical: AOH, BCF, BP, BioDeg, CATMoS, KM, Koc, LogP, MP, ReadyBiodeg and VP. The accepted dev.6 evidence includes a 164-page combined report, 93 observations with 53 fields, live positive responses for all three new environmental headings and separate reports for the additional models. The public 4.6.0 package is prepared from that accepted build; package equivalence and native execution are distinct checks. Read the [validation scope](docs/VALIDATION.md) for exact evidence and limits.

## Offline and online reporting

**Offline** uses the input CSV and bundled reference library, with no HTTP, source-cache I/O or runtime LLM call. Local structure drawing uses supplied SMILES.

**Online** enables eligible PubChem identity/property lookup and PUG-View annotation retrieval. Source records supplement the report; they do not replace OPERA values or establish independent validation. Missing, rejected or failed retrieval leaves the deterministic report available with the recorded outcome. Results depend on chemical/source coverage.

Online cache policies are **reuse**, **refresh** and **bypass**. The default is reuse with a 30-day maximum age. Ordinary reporting does not require EPA credentials, an LLM account or a model-service key.

Source qualification does not establish compatible experimental conditions, a causal mechanism, independent studies or absence of training overlap. AD/confidence indices are not probabilities of correctness; local neighbor errors are not target-specific validation. An exported range is not automatically a calibrated 95% prediction interval.

## Input structures and versions

Supply a target `SMILES` column and recognized neighbor SMILES fields for offline depictions. For example, `LogP_SMILES_neighbor_1` and `LogVP_SMILES_neighbor_1` are recognized aliases. InChIKeys and CAS numbers alone do not encode drawable structures. The [field maps](workflow/OPERA_QPRF_Core/data/assets/neighbor_field_map.csv) define accepted neighbor aliases.

An input-supplied structure is not automatically the QSAR-ready graph executed by OPERA. Reporter/content versions, historical QMRF versions, user-supplied execution declarations and version labels inferred from filenames remain separate provenance fields.

## Source, integration and future work

The editable Core workflow lives under [workflow/OPERA_QPRF_Core](workflow/OPERA_QPRF_Core). Release assets include the importable `.knwf`, matching source ZIP and `SHA256SUMS`. Keep the complete workflow data area when importing or editing it.

The [usage guide](docs/USAGE.md) gives the KNIME batch arguments for Core. A built-in OPERA GUI/CLI adapter and deployed reporting service are future integration work. The Core acceptance record identifies the operating system, KNIME version and execution mode used for testing.

The Core workflow runs without an LLM. The repository also maintains the optional AI edition described above.

## Attribution and contributions

This update preserves the repository's established license and attribution. Bundled documents, source-provider data and software extensions retain their respective notices and terms; retrieved records keep source/license information where available. This release does not relicense third-party material.

For an issue report, include reporter and KNIME versions, selected settings, the first failing node/error and a small shareable input. Native node settings and bundled tables remain editable in KNIME. Cite the exact reporter version and release URL in methods descriptions, separately from the OPERA model version.

Related work: [OPERA](https://github.com/NIEHS/OPERA), [OPERA model publication](https://doi.org/10.1186/s13321-018-0263-1), and [QSAR-ready publication](https://doi.org/10.1186/s13321-024-00814-3).

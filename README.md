# OPERA QPRF Reporter

Generate QSAR Prediction Reporting Format (QPRF) reports from existing OPERA prediction CSV files in **KNIME Analytics Platform 5.4**.

## AI development branch

This checkout contains the **v4.7.0-dev.11** AI workflow. CATMoS Figure 2 uses blue whiskers for reported target and neighbor experimental LD50 ranges. The separate orange bar shows the exported target prediction range. Its default mode produces the standard report. Choose `prepare` to inspect the evidence locally, or explicitly choose `online` for a provider-assisted draft with a masked key prompt. Section 7 labels an accepted draft. Cancelling the key prompt or rejecting a response preserves the standard report.

The [source-document investigation pilot](tools/ai/investigation/README.md) uses an assessor-selected finding and excerpts. The [caffeine replay](examples/ai-investigation/caffeine/README.md) runs offline. Build the current reporter with `python tools/ai/package_reporter.py <new-output.knwf>`. The [CATMoS acceptance record](release-notes/ai/dev11-catmos-figure.json) identifies the tested archive. To reproduce the historical dev.10 archive, run `python tools/ai/dev10_baseline.py reproduce <new-output.knwf>` in a maintainer environment. The expected digest is recorded in the [baseline provenance](release-notes/ai/dev10-baseline.json).

### Reproduce the CATMoS figure check

In KNIME 5.4, select the [three-row CATMoS input](examples/core-result-interpretation/caffeine_CATMoS_observed_ranges.csv), all three rows, separate reports, offline PubChem and optional AI interpretation **prepare**. Compare Figure 2 in each styled HTML and PDF. Row 1 retains the caffeine target and rank 1 experimental interval of 280–368 mg/kg. Rows 2 and 3 are synthetic controls for axis expansion, one-sided and missing values, exact observations, and intervals at all five neighbor ranks.

## Stable Core release

**Version 4.6.0** combines imported predictions, applicability-domain and confidence fields, exported neighbors, bundled QMRFs and endpoint interpretation in PDF and HTML reports. Complete deterministic reporting works offline. Optional online mode adds source-qualified PubChem identity, property and annotation evidence without an individual API key.

The workflow uses native KNIME and community-extension nodes. Routine reporting needs no separate Python or R environment, custom script nodes or runtime LLM service. It does not rerun the OPERA models.

## Get started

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

Current native acceptance covers 11 populated models for one chemical: AOH, BCF, BP, BioDeg, CATMoS, KM, Koc, LogP, MP, ReadyBiodeg and VP. The accepted dev.6 evidence includes a 164-page combined report, 93 observations with 53 fields, live positive responses for all three new environmental headings and separate reports for the additional models. The public 4.6.0 package is prepared from that accepted build; package equivalence and native execution are distinct checks. Read the [validation scope](docs/VALIDATION.md) for exact evidence and limits.

## Offline and online reporting

**Offline** uses the input CSV and bundled reference library, with no HTTP, source-cache I/O or runtime LLM call. Local structure drawing uses supplied SMILES.

**Online** enables eligible PubChem identity/property lookup and PUG-View annotation retrieval. Source records supplement the report; they do not replace OPERA values or establish independent validation. Missing, rejected or failed retrieval leaves the deterministic report available with the recorded outcome. Results depend on chemical/source coverage.

Online cache policies are **reuse**, **refresh** and **bypass**. The default is reuse with a 30-day maximum age. Ordinary reporting does not require EPA credentials, an LLM account or a model-service key.

Source qualification does not establish compatible experimental conditions, a causal mechanism, independent studies or absence of training overlap. AD/confidence indices are not probabilities of correctness; local neighbor errors are not target-specific validation. An exported range is not automatically a calibrated 95% prediction interval.

## Input structures and versions

Supply a target `SMILES` column and recognized neighbor SMILES fields for offline depictions. For example, `LogP_SMILES_neighbor_1` and `LogVP_SMILES_neighbor_1` are recognized aliases. InChIKeys and CAS numbers alone do not encode drawable structures. The [field maps](workflow/QPRF/data/assets/neighbor_field_map.csv) define accepted neighbor aliases.

An input-supplied structure is not automatically the QSAR-ready graph executed by OPERA. Reporter/content versions, historical QMRF versions, user-supplied execution declarations and version labels inferred from filenames remain separate provenance fields.

## Source, integration and future work

The editable workflow is under [`workflow/QPRF`](workflow/QPRF); release assets include the importable `.knwf`, matching source ZIP and `SHA256SUMS`. Keep the complete workflow data area when importing or editing it.

The reporter exposes a documented [KNIME batch invocation contract](docs/OPERA_INTEGRATION.md). A built-in OPERA GUI/CLI adapter and deployed reporting service are future integration work. Current native acceptance does not certify unattended CLI/headless execution or every operating system.

The [full roadmap](docs/ROADMAP.md) retains three modes: offline deterministic, online evidence, and online evidence plus optional runtime LLM synthesis. The LLM transport, response validator, synthesis cache and gateway are planned. Bundled prose authored with LLM assistance is not a live LLM call.

## Attribution and contributions

This update preserves the repository's established license and attribution. Bundled documents, source-provider data and software extensions retain their respective notices and terms; retrieved records keep source/license information where available. This release does not relicense third-party material.

For an issue report, include reporter and KNIME versions, selected settings, the first failing node/error and a small shareable input. Native node settings and bundled tables remain editable in KNIME. Cite the exact reporter version and release URL in methods descriptions, separately from the OPERA model version.

Related work: [OPERA](https://github.com/NIEHS/OPERA), [OPERA model publication](https://doi.org/10.1186/s13321-018-0263-1), and [QSAR-ready publication](https://doi.org/10.1186/s13321-024-00814-3).

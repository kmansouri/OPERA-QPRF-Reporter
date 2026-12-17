# OPERA QPRF Reporter

Generate QSAR Prediction Reporting Format (QPRF) reports from existing OPERA prediction CSV files in **KNIME Analytics Platform 5.4**.

## Core 4.7.0

Core generates key-free HTML and PDF reports for 14 QMRF-backed OPERA endpoint families. The opening interpretation connects the reported result to its domain, confidence and ranked neighbor evidence. Section 7 selects source-record questions for the assessor and exports their supporting records in a TSV. In CATMoS Figure 2, blue whiskers show reported experimental LD50 intervals for the target and neighbors. The orange target bar shows OPERA's exported prediction range. [Release notes](RELEASE_NOTES.md) · [Caffeine figure example](docs/USAGE.md#review-the-caffeine-catmos-figure)

## Get started

1. Download `OPERA_QPRF_Core_KNIME54_v4.7.0.knwf`, `OPERA_QPRF_Core_source_v4.7.0.zip` and `SHA256SUMS` from the [Core 4.7.0 release](https://github.com/kmansouri/OPERA-QPRF-Reporter/releases/tag/v4.7.0).
2. Verify the archive hashes and install the [KNIME 5.4 extensions](docs/INSTALLATION.md).
3. Import the `.knwf` as a new workflow. Open **Input and options** and select a completed OPERA prediction CSV.
4. Execute the workflow. The defaults include all input chemicals in combined reports and use offline mode. Choose **separate** for a PDF and HTML report per populated endpoint. Reports are written beside the input CSV unless you specify an output folder.

The CSV is the only required input. Core bundles the QMRFs and reference tables. See [Usage](docs/USAGE.md) for row selection, optional assessor metadata, cache settings and batch parameters.

## Optional AI development workflow

The AI reporter **4.7.0-dev.11** is maintained on the `qprf/ai` development branch. It offers local prompt preparation and optional provider-assisted draft text. The Core release runs independently of that workflow. [AI branch](https://github.com/kmansouri/OPERA-QPRF-Reporter/tree/qprf/ai) · [Dev.11 test record](https://github.com/kmansouri/OPERA-QPRF-Reporter/blob/d1ba1f6033771a8b782e229a857226cb6a86a785/release-notes/ai/dev11-catmos-figure.json)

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

## Coverage and validation

Bundled QMRF-based content covers **AOH, BCF, BioDeg, BP, HL, KM, KOA, Koc, LogP, MP, ReadyBiodeg, VP, WS and CATMoS**. Automatic selection follows populated, recognized prediction fields in the input; it does not invent missing endpoint results.

The [stable archive acceptance record](release-notes/core/4.7.0.json) identifies the tested workflow by SHA-256. The [validation guide](docs/VALIDATION.md) links the separate release-candidate and development test records.

## Offline and online reporting

**Offline** uses the input CSV and bundled reference library, with no HTTP, source-cache I/O or runtime LLM call. Local structure drawing uses supplied SMILES.

**Online** enables eligible PubChem identity/property lookup and PUG-View annotation retrieval. Source records supplement the report; they do not replace OPERA values or establish independent validation. Missing, rejected or failed retrieval leaves the deterministic report available with the recorded outcome. Results depend on chemical/source coverage.

Online cache policies are **reuse**, **refresh** and **bypass**. The default is reuse with a 30-day maximum age. Ordinary reporting does not require EPA credentials, an LLM account or a model-service key.

Source qualification does not establish compatible experimental conditions, a causal mechanism, independent studies or absence of training overlap. AD/confidence indices are not probabilities of correctness; local neighbor errors are not target-specific validation. An exported range is not automatically a calibrated 95% prediction interval.

## Input structures and versions

Supply a target `SMILES` column and recognized neighbor SMILES fields for offline depictions. For example, `LogP_SMILES_neighbor_1` and `LogVP_SMILES_neighbor_1` are recognized aliases. InChIKeys and CAS numbers alone do not encode drawable structures. The [field maps](workflow/OPERA_QPRF_Core/data/assets/neighbor_field_map.csv) define accepted neighbor aliases.

An input-supplied structure is not automatically the QSAR-ready graph executed by OPERA. Reporter/content versions, historical QMRF versions, user-supplied execution declarations and version labels inferred from filenames remain separate provenance fields.

## Source, integration and future work

The source ZIP contains the [editable Core workflow](workflow/OPERA_QPRF_Core), bundled data, example inputs, and [instructions for rebuilding the import archive](tools/core_review/README.md#package-the-core-workflow). Keep the complete workflow data area when importing or editing it.

The [usage guide](docs/USAGE.md) gives the KNIME batch arguments for Core. A built-in OPERA GUI/CLI adapter and deployed reporting service are future integration work. The Core acceptance record identifies the operating system, KNIME version and execution mode used for testing.

The Core workflow runs without an LLM. The repository also maintains the optional AI edition described above.

## Attribution and contributions

This update preserves the repository's established license and attribution. Bundled documents, source-provider data and software extensions retain their respective notices and terms; retrieved records keep source/license information where available. This release does not relicense third-party material.

For an issue report, include reporter and KNIME versions, selected settings, the first failing node/error and a small shareable input. Native node settings and bundled tables remain editable in KNIME. Cite the exact reporter version and release URL in methods descriptions, separately from the OPERA model version.

Related work: [OPERA](https://github.com/NIEHS/OPERA), [OPERA model publication](https://doi.org/10.1186/s13321-018-0263-1), and [QSAR-ready publication](https://doi.org/10.1186/s13321-024-00814-3).

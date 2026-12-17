# OPERA QPRF Reporter

**Core 4.7.0 turns a completed OPERA prediction CSV into HTML and PDF reports in KNIME Analytics Platform 5.4.** Use it to document a chemical’s predicted property, environmental fate or toxicity in QSAR Prediction Reporting Format (QPRF). Each report brings the OPERA prediction together with available experimental measurements, applicability-domain and confidence indicators, ranked neighbors and the bundled QSAR Model Reporting Format (QMRF) documents.

The CSV is the only required input. Core runs offline without an API key or LLM. By default it writes one combined report per chemical. You can also select separate reports per endpoint or enable optional PubChem lookups. [Download the Core 4.7.0 workflow](https://github.com/kmansouri/OPERA-QPRF-Reporter/releases/download/v4.7.0/OPERA_QPRF_Core_KNIME54_v4.7.0.knwf) · [View the caffeine reports](#view-the-caffeine-reports) · [Run the caffeine example](#run-the-caffeine-example-in-knime) · [Release notes](https://github.com/kmansouri/OPERA-QPRF-Reporter/releases/tag/v4.7.0)

## Which version should I use?

| Where to go | What you will find |
| --- | --- |
| [`main`](https://github.com/kmansouri/OPERA-QPRF-Reporter/tree/main) | The published Core workflow, user guide and example reports. The current release is [Core 4.7.0](https://github.com/kmansouri/OPERA-QPRF-Reporter/releases/tag/v4.7.0). |
| [`qprf/core`](https://github.com/kmansouri/OPERA-QPRF-Reporter/tree/qprf/core) | Development of the key-free Core reporter. Its editable KNIME project is `workflow/OPERA_QPRF_Core/`, the same path used on `main`. |
| [`qprf/ai`](https://github.com/kmansouri/OPERA-QPRF-Reporter/tree/qprf/ai) | Development of the optional AI reporter, `4.7.0-dev.11`. Its editable project is `workflow/OPERA_QPRF_AI/`. This branch also provides the document-investigation companion and test records. |
| [Version 4.6.0](https://github.com/kmansouri/OPERA-QPRF-Reporter/releases/tag/v4.6.0) | The pre-split reporter. The release retains the original KNIME archive, source ZIP and checksums. Its [tagged source](https://github.com/kmansouri/OPERA-QPRF-Reporter/tree/v4.6.0/workflow/OPERA_QPRF_Reporter) uses the historical project name. |

The `gh-pages` branch serves the [public example reports](https://kmansouri.github.io/OPERA-QPRF-Reporter/).

For a manuscript, cite the release you ran and record the KNIME and OPERA versions separately. If you used an AI development build, record its full commit SHA and workflow checksum. [Core citation metadata](https://github.com/kmansouri/OPERA-QPRF-Reporter/blob/v4.7.0/CITATION.cff) · [Workflow directory guide](workflow/README.md)

## View the caffeine reports

Open a complete report in your browser before running KNIME. Core 4.7.0 generated these examples offline for caffeine (CAS 58-08-2). Start on page 1 for the interpretation, then use Figure 2 to compare the target with its ranked neighbors.

| Endpoint | What to look for | HTML | PDF |
| --- | --- | --- | --- |
| LogP · octanol/water partitioning | The predicted and measured LogP both equal −0.07. Rank 4 accounts for 79.17% of the total absolute error among the four retained neighbors. | [Open LogP HTML](https://kmansouri.github.io/OPERA-QPRF-Reporter/v4.7.0/caffeine/LogP.html) | [View LogP PDF](examples/reports/v4.7.0/caffeine/LogP.pdf) |
| ReadyBiodeg · ready biodegradability | Caffeine is predicted as class 0 (not readily biodegradable). At ranks 1 and 5, the neighbors’ measured classes differ from their stored predictions. | [Open ReadyBiodeg HTML](https://kmansouri.github.io/OPERA-QPRF-Reporter/v4.7.0/caffeine/ReadyBiodeg.html) | [View ReadyBiodeg PDF](examples/reports/v4.7.0/caffeine/ReadyBiodeg.pdf) |
| CATMoS · acute oral toxicity | Figure 2 shows the experimental LD50 range of 280–368 mg/kg in blue for both caffeine and neighbor 1. The orange bar shows caffeine’s prediction range of 150–480 mg/kg. | [Open CATMoS HTML](https://kmansouri.github.io/OPERA-QPRF-Reporter/v4.7.0/caffeine/CATMoS.html) | [View CATMoS PDF](examples/reports/v4.7.0/caffeine/CATMoS.pdf) |

## What changed since 4.6.0?

4.6.0 already covered the same 14 endpoint families, drew supplied structures, summarized neighbor evidence and offered optional PubChem records with source references. Core 4.7.0 adds three ways to examine those predictions.

- **Read the result on page 1.** Each separate report opens with an endpoint-specific interpretation of the target result, available measurements, domain, confidence and relevant neighbors. Combined reports collect these interpretations at the front.
- **See which records need follow-up.** Section 7 can identify a neighbor that dominates the local error, show what happens when it is left out, or flag a class disagreement. The report asks a question tied to the source records. The new `<input-stem>_QPRF_selected_findings.tsv` exports the question, endpoint, input row, supporting ranks and available identifiers.
- **Distinguish measured and predicted LD50 ranges.** CATMoS Figure 2 uses blue whiskers for reported experimental ranges on the target and neighbors, blue dots for exact measurements, and a separate orange bar for the target prediction range.

## Run the caffeine example in KNIME

This one-row CSV already contains OPERA predictions for caffeine (CAS 58-08-2). It covers **LogP** (octanol/water partitioning) and **ReadyBiodeg** (ready biodegradability).

1. Install the required extensions in KNIME Analytics Platform 5.4. [Installation and extension list](docs/INSTALLATION.md)
2. Download the `.knwf` archive. In KNIME’s space explorer, open the **…** menu in your local space, choose **Import workflow**, and select the archive. Open the imported workflow. [Core 4.7.0 workflow](https://github.com/kmansouri/OPERA-QPRF-Reporter/releases/download/v4.7.0/OPERA_QPRF_Core_KNIME54_v4.7.0.knwf)
3. Save the example CSV in an empty, writable folder. On the GitHub file page, choose **Download raw file** and keep the original filename. [Caffeine example CSV](examples/core-result-interpretation/caffeine_LogP_ReadyBiodeg.csv)
4. On the workflow canvas, configure **Input and options**. Tick **Change** next to each setting you override. Set **OPERA prediction CSV (required)** to the saved CSV and **PDF layout per chemical** to `separate`. Leave **Optional internet lookup** at `offline` and **Source chemicals** at `all`. Apply the settings and execute the whole workflow.
5. Open `caffeine_LogP_ReadyBiodeg_QPRF_row_1_LogP_styled.html` or the matching `.pdf` beside the CSV. The same folder contains the ReadyBiodeg report and `caffeine_LogP_ReadyBiodeg_QPRF_selected_findings.tsv`.

**Check your result.** Caffeine’s predicted and experimental LogP are both **−0.07**. Neighbor 1 repeats the target identifier. Of the four other neighbors, rank 4 accounts for **79.17%** of their total absolute error. Leaving it out lowers the largest neighbor error from **0.76 to 0.11**. Section 7 flags ranks 4 and 5 for comparison of the original measurements. In the ReadyBiodeg report, the target is predicted as class 0 (not readily biodegradable), and the observed and stored classes disagree at ranks 1 and 5.

**To see the CATMoS whiskers**, repeat the same steps with the one-row CATMoS CSV. In Figure 2, caffeine and neighbor 1 each have a blue experimental range of **280–368 mg/kg**. The orange target prediction range spans **150–480 mg/kg**. [Caffeine CATMoS CSV](examples/core-selected-findings/caffeine_CATMoS_input.csv) · [Figure walkthrough](docs/USAGE.md#review-the-caffeine-catmos-figure)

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

The published Core 4.7.0 workflow passed an offline KNIME 5.4 run covering all 14 families and three additional CATMoS cases. The 17 HTML/PDF report pairs passed their checks. [Stable acceptance record](release-notes/core/4.7.0.json) · [Validation guide](docs/VALIDATION.md)

## Offline and online reporting

**Offline** uses the input CSV and bundled reference library, with no HTTP, source-cache I/O or runtime LLM call. Local structure drawing uses supplied SMILES.

**Online** enables eligible PubChem identity/property lookup and PUG-View annotation retrieval. Source records supplement the report; they do not replace OPERA values or establish independent validation. Missing, rejected or failed retrieval leaves the deterministic report available with the recorded outcome. Results depend on chemical/source coverage.

Online cache policies are **reuse**, **refresh** and **bypass**. The default is reuse with a 30-day maximum age. Ordinary reporting does not require EPA credentials, an LLM account or a model-service key.

Source qualification does not establish compatible experimental conditions, a causal mechanism, independent studies or absence of training overlap. AD/confidence indices are not probabilities of correctness; local neighbor errors are not target-specific validation. An exported range is not automatically a calibrated 95% prediction interval.

## Input structures and versions

Supply a target `SMILES` column and recognized neighbor SMILES fields for offline depictions. For example, `LogP_SMILES_neighbor_1` and `LogVP_SMILES_neighbor_1` are recognized aliases. InChIKeys and CAS numbers alone do not encode drawable structures. The [field maps](workflow/OPERA_QPRF_Core/data/assets/neighbor_field_map.csv) define accepted neighbor aliases.

An input-supplied structure is not automatically the QSAR-ready graph executed by OPERA. Reporter/content versions, historical QMRF versions, user-supplied execution declarations and version labels inferred from filenames remain separate provenance fields.

## Source, integration and future work

The Core source ZIP contains the editable workflow, bundled data, example inputs and build tools. Keep the complete workflow data area when importing or editing it. [Download source](https://github.com/kmansouri/OPERA-QPRF-Reporter/releases/download/v4.7.0/OPERA_QPRF_Core_source_v4.7.0.zip) · [SHA-256 checksums](https://github.com/kmansouri/OPERA-QPRF-Reporter/releases/download/v4.7.0/SHA256SUMS) · [Build instructions](tools/core_review/README.md#package-the-core-workflow)

The [usage guide](docs/USAGE.md) gives the KNIME batch arguments for Core. A built-in OPERA GUI/CLI adapter and deployed reporting service are future integration work. The Core acceptance record identifies the operating system, KNIME version and execution mode used for testing.

## Optional AI development workflow

The AI reporter **4.7.0-dev.11** is maintained on the `qprf/ai` development branch. It offers local prompt preparation and optional provider-assisted draft text. The Core release runs independently of that workflow. [AI branch](https://github.com/kmansouri/OPERA-QPRF-Reporter/tree/qprf/ai) · [Dev.11 workflow, companion and checksums](https://github.com/kmansouri/OPERA-QPRF-Reporter/tree/qprf/ai/packages/ai) · [Dev.11 test record](https://github.com/kmansouri/OPERA-QPRF-Reporter/blob/d1ba1f6033771a8b782e229a857226cb6a86a785/release-notes/ai/dev11-catmos-figure.json)

## Attribution and contributions

This update preserves the repository's established license and attribution. Bundled documents, source-provider data and software extensions retain their respective notices and terms; retrieved records keep source/license information where available. This release does not relicense third-party material.

For an issue report, include reporter and KNIME versions, selected settings, the first failing node/error and a small shareable input. Native node settings and bundled tables remain editable in KNIME. Cite the exact reporter version and release URL in methods descriptions, separately from the OPERA model version.

Related work: [OPERA](https://github.com/NIEHS/OPERA), [OPERA model publication](https://doi.org/10.1186/s13321-018-0263-1), and [QSAR-ready publication](https://doi.org/10.1186/s13321-024-00814-3).

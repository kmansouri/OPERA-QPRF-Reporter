# AI edition notes

## AI reporter 4.7.0-dev.11

CATMoS Figure 2 draws reported experimental LD50 ranges as blue whiskers for the target and each of its five exported neighbors. An exact observation uses a blue dot. One-sided limits retain their printed qualifier. Missing observations have no mark. The orange bar shows the target prediction range. [Download the tested AI reporter (.knwf)](https://raw.githubusercontent.com/kmansouri/OPERA-QPRF-Reporter/refs/heads/qprf/ai/packages/ai/OPERA_QPRF_Reporter_KNIME54_v4.7.0-dev.11.knwf) · [SHA-256 checksums](packages/ai/SHA256SUMS)

A KNIME 5.4 run used one original caffeine row and two synthetic controls. The caffeine target and rank 1 neighbor retained the 280–368 mg/kg range. The controls exercised all five neighbor ranks, expanded axes, one-sided limits, exact values and missing observations. The figure matched Core 4.7.0-rc.1 in the raw and styled HTML and across the rendered Figure 2 page of each of the three PDFs. AI ran in **prepare** mode with PubChem offline. [Input fixture](examples/core-result-interpretation/caffeine_CATMoS_observed_ranges.csv) · [Native test record](release-notes/ai/dev11-catmos-figure.json)

The optional desktop Groq draft follows the dev.10 implementation. Its recorded live test covered caffeine LogP. The accepted Section 7 comparison cited the largest retained-neighbor error of 0.76 before excluding rank 4 and 0.11 afterward. KNIME rejected a control that exchanged the two errors. [Dev.10 provenance and live test](release-notes/ai/dev10-baseline.json)

## Investigation companion 0.2.0

The companion uses its own workflow and version. In the native caffeine replay, it selected the Core LogP question, prepared the excerpt request and validated the hand-authored response locally. The assessor supplied the documents, excerpts and locators. Separate tests of historical LogP and pH-specific logD rejected four cross-study substitutions. [Download the companion (.knwf)](https://raw.githubusercontent.com/kmansouri/OPERA-QPRF-Reporter/refs/heads/qprf/ai/packages/ai/QPRF_AI_Document_Investigation_Pilot_KNIME54_v0.2.0.knwf) · [Replay instructions](examples/ai-investigation/caffeine/core-export/README.md) · [Companion test record](release-notes/ai/document-investigation-v0.2.0.json) · [Cross-study test record](release-notes/ai/caffeine-logp-logd-offline-20261216.json)

## Tagged releases

Core 4.7.0 is the released key-free edition. Reporter 4.6.0 is the historical release with source-qualified PubChem evidence. Each tag retains its own source, release notes and assets. The AI development packages above are distributed on the `qprf/ai` branch. [Core 4.7.0](https://github.com/kmansouri/OPERA-QPRF-Reporter/releases/tag/v4.7.0) · [Reporter 4.6.0](https://github.com/kmansouri/OPERA-QPRF-Reporter/releases/tag/v4.6.0)

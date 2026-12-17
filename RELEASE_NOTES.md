# OPERA QPRF Core 4.7.0

Core 4.7.0 adds an opening interpretation for each of the 14 QMRF-backed endpoint families. Separate reports place the selected endpoint's prediction, available experimental evidence, applicability domain, confidence and relevant neighbors on page 1. Section 7 selects follow-up questions from the records supplied for the chemical and endpoint. The selected-findings TSV preserves the question, source row, ordered ranks and available identifiers.

CATMoS Figure 2 uses capped blue whiskers for reported experimental LD50 ranges. In the caffeine example, the target and rank 1 share a CAS number and the same experimental interval of 280–368 mg/kg. Rank 1's stored prediction is 244.13 mg/kg. The target prediction of 269 mg/kg has a separate orange range of 150–480 mg/kg. Exact observations use a blue dot and one-sided limits retain their qualifiers.

| Asset | Purpose |
| --- | --- |
| `OPERA_QPRF_Core_KNIME54_v4.7.0.knwf` | Import into KNIME Analytics Platform 5.4. |
| `OPERA_QPRF_Core_source_v4.7.0.zip` | Inspect the editable workflow, build tools and example inputs, or rebuild the import archive. |
| `SHA256SUMS` | Verify the workflow and source archive digests. |

Follow the [installation instructions](docs/INSTALLATION.md) and the [caffeine figure check](docs/USAGE.md#review-the-caffeine-catmos-figure). The [4.7.0 acceptance record](release-notes/core/4.7.0.json) identifies the final archive and records its offline KNIME results. Earlier tests of the release candidate are recorded [separately](release-notes/core/4.7.0-rc.1.json).

## Previous release

Reporter 4.6.0 introduced source-qualified PubChem observations, request records and configurable caching. The versioned notes document its validation and limitations. [4.6.0 notes](release-notes/v4.6.0.md) · [4.6.0 release and assets](https://github.com/kmansouri/OPERA-QPRF-Reporter/releases/tag/v4.6.0) · [Release history](release-notes/README.md)

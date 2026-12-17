# OPERA QPRF Core 4.7.0

Core 4.7.0 adds an opening interpretation for each of the 14 QMRF-backed endpoint families. Separate reports place the selected endpoint's prediction, available experimental evidence, applicability domain, confidence and relevant neighbors on page 1. Section 7 selects follow-up questions from the records supplied for the chemical and endpoint. The selected-findings TSV preserves the question, source row, ordered ranks and available identifiers.

CATMoS Figure 2 uses capped blue whiskers for reported experimental LD50 ranges. In the caffeine example, the target and rank 1 share a CAS number and the same experimental interval of 280–368 mg/kg. Rank 1's stored prediction is 244.13 mg/kg. The target prediction of 269 mg/kg has a separate orange range of 150–480 mg/kg. Exact observations use a blue dot and one-sided limits retain their qualifiers.

| Asset | Purpose |
| --- | --- |
| `OPERA_QPRF_Core_KNIME54_v4.7.0.knwf` | Import into KNIME Analytics Platform 5.4. |
| `OPERA_QPRF_Core_source_v4.7.0.zip` | Inspect the editable workflow, build tools and example inputs, or rebuild the import archive. |
| `SHA256SUMS` | Verify the workflow and source archive digests. |

Follow the [installation instructions](docs/INSTALLATION.md) and the [caffeine figure check](docs/USAGE.md#review-the-caffeine-catmos-figure). The [4.7.0 acceptance record](release-notes/core/4.7.0.json) identifies the final archive and records its offline KNIME results. Earlier tests of the release candidate are recorded [separately](release-notes/core/4.7.0-rc.1.json).

## Historical release 4.6.0 – source-qualified PubChem evidence

This release adds structured, source-qualified evidence to the native KNIME 5.4 reporter while preserving complete offline PDF/HTML generation from existing OPERA exports.

### Changes

- Preserve observations, raw values/units, conditions, source references and qualification in a **53-field observations CSV**; export request outcomes in a **13-field CSV**.
- Add targeted PubChem environmental-fate, abiotic-degradation and biodegradation context, with explicit endpoint-comparison limits.
- Strengthen model-origin, DOI/PMID and shared-publication safeguards without claiming study independence or absence of training overlap.
- Support reuse/refresh/bypass source caching, maximum age and optional custom cache filename.
- Correct multiline CSV quoting, source-identifier/order handling and the native `pv_request_heading` formatter failure.
- Remove EPA API retrieval/setup. Normal reporting needs no EPA or LLM key.

### Validation

Accepted build **4.6.0-dev.6** completed the agreed native checks: **11 populated models**, a **164-page combined report**, **93 observations by 53 fields** and live positive results for all three new fate headings. All **65 checked summary fields** match the input. All **97 displayed source citations** resolve to **28 shared keys**. Five additional-model separate reports total 115 pages and pass content/rendering checks.

The public 4.6.0 asset is prepared from that accepted build with public metadata/version/path changes. Package-equivalence checks and `SHA256SUMS` identify the prepared distribution; they do not claim a fresh native execution of the relabeled archive.

The test neighbor structures are deliberately approximate and are not scientific validation examples. Native acceptance does not cover all 14 catalogued families, a clean install, every OS, current CLI/headless execution or an installed OPERA adapter. Minor sparse-page and categorical-table presentation issues remain. Read [the validation scope](docs/VALIDATION.md).

### Assets and next phase

- `OPERA_QPRF_Reporter_KNIME54_v4.6.0.knwf` - importable workflow.
- `OPERA_QPRF_Reporter_Source_v4.6.0.zip` - matching editable source and supporting material.
- `SHA256SUMS` - checksums for release assets.

Install the [compatible KNIME 5.4 extensions](docs/INSTALLATION.md), import the workflow and select an OPERA CSV. Defaults remain all chemicals, combined reports and offline mode. Matching output filenames can be overwritten.

Runtime LLM synthesis is **not implemented** in this release. The next phase is the immutable fact/evidence packet and optional bounded LLM interface, with validated output and a complete deterministic fallback.

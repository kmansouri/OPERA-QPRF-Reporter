# OPERA QPRF Reporter 4.6.0 - source-qualified PubChem evidence

This release adds structured, source-qualified evidence to the native KNIME 5.4 reporter while preserving complete offline PDF/HTML generation from existing OPERA exports.

## Changes

- Preserve observations, raw values/units, conditions, source references and qualification in a **53-field observations CSV**; export request outcomes in a **13-field CSV**.
- Add targeted PubChem environmental-fate, abiotic-degradation and biodegradation context, with explicit endpoint-comparison limits.
- Strengthen model-origin, DOI/PMID and shared-publication safeguards without claiming study independence or absence of training overlap.
- Support reuse/refresh/bypass source caching, maximum age and optional custom cache filename.
- Correct multiline CSV quoting, source-identifier/order handling and the native `pv_request_heading` formatter failure.
- Remove EPA API retrieval/setup. Normal reporting needs no EPA or LLM key.

## Validation

Accepted build **4.6.0-dev.6** completed the agreed native checks: **11 populated models**, a **164-page combined report**, **93 observations by 53 fields** and live positive results for all three new fate headings. All **65 checked summary fields** match the input. All **97 displayed source citations** resolve to **28 shared keys**. Five additional-model separate reports total 115 pages and pass content/rendering checks.

The public 4.6.0 asset is prepared from that accepted build with public metadata/version/path changes. Package-equivalence checks and `SHA256SUMS` identify the prepared distribution; they do not claim a fresh native execution of the relabeled archive.

The test neighbor structures are deliberately approximate and are not scientific validation examples. Native acceptance does not cover all 14 catalogued families, a clean install, every OS, current CLI/headless execution or an installed OPERA adapter. Minor sparse-page and categorical-table presentation issues remain. Read [the validation scope](docs/VALIDATION.md).

## Assets and next phase

- `OPERA_QPRF_Reporter_KNIME54_v4.6.0.knwf` - importable workflow.
- `OPERA_QPRF_Reporter_Source_v4.6.0.zip` - matching editable source and supporting material.
- `SHA256SUMS` - checksums for release assets.

Install the [compatible KNIME 5.4 extensions](docs/INSTALLATION.md), import the workflow and select an OPERA CSV. Defaults remain all chemicals, combined reports and offline mode. Matching output filenames can be overwritten.

Runtime LLM synthesis is **not implemented** in this release. The next phase is the immutable fact/evidence packet and optional bounded LLM interface, with validated output and a complete deterministic fallback. See the [full roadmap](docs/ROADMAP.md).

# OPERA QPRF Core 4.7.0-rc.1

This candidate is available for local review. It builds on the Core.7 opening interpretations for 14 QMRF-backed endpoint families. Each separate report relates the target result to the available domain, confidence and neighbor evidence on page 1. Section 7 provides data-driven source-record questions and exports them in a TSV.

CATMoS Figure 2 distinguishes experimental LD50 ranges (blue whiskers) from the target prediction range (orange). In the supplied caffeine example, both the target and rank 1 carry the same reported experimental interval of 280–368 mg/kg and the same CAS number. Rank 1's stored prediction is 244.13 mg/kg. The target prediction is 269 mg/kg with an exported range of 150–480 mg/kg.

| File | Review use |
| --- | --- |
| `OPERA_QPRF_Core_KNIME54_v4.7.0-rc.1.knwf` | Import into KNIME 5.4 and run offline. |
| `OPERA_QPRF_Core_source_v4.7.0-rc.1.zip` | Inspect the editable workflow, build tools and example inputs. |
| `SHA256SUMS` | Verify the two archive digests. |

Follow the [installation instructions](docs/INSTALLATION.md) and the [caffeine figure check](docs/USAGE.md#review-the-caffeine-catmos-figure). The [validation guide](docs/VALIDATION.md) distinguishes the Core.7 baseline from candidate-specific evidence.

## Historical release 4.6.0 – source-qualified PubChem evidence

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

Runtime LLM synthesis is **not implemented** in this release. The next phase is the immutable fact/evidence packet and optional bounded LLM interface, with validated output and a complete deterministic fallback.

# Validation evidence and smoke checks

## Core 4.7.0

The stable 4.7.0 archive passed two offline KNIME 5.4 batches in a separate application copy. They produced 17 HTML/PDF report pairs covering the 14 endpoint families and three CATMoS figure cases. The stable Figure 2 graphics matched RC.1 in all 17 styled HTML reports. The three complete CATMoS figure pages matched the reviewed PDF pages pixel for pixel. Both runs reproduced the selected-findings TSVs, and the installed KNIME inventory matched before and after. The [stable archive acceptance record](../release-notes/core/4.7.0.json) identifies the final archive, test inputs and output digests.

## Core development and release-candidate checks

The [Core.7 matrix](../release-notes/core/4.7.0-core.7-endpoint-matrix.json) recorded 25 HTML/PDF pairs across six offline KNIME 5.4 batches. The 14 families were AOH, BCF, BioDeg, BP, CATMoS, HL, KM, KOA, Koc, LogP, MP, ReadyBiodeg, VP and WS. Those checks exercised page 1 interpretations, ranked structures and missing or qualified evidence. The [Core.7 acceptance record](../release-notes/core/4.7.0-core.7.json) identifies the exact baseline archive.

The RC.1 archive passed two offline KNIME 5.4 batches in a separate application copy. Both exited with code 0. Three CATMoS rows produced three pairs of HTML/PDF reports, and a separate run produced 14 endpoint reports for the first row of a five-row export. All 14 separate PDFs displayed the full interpretation on page 1. The installed KNIME tree had the same inventory digest across 88,553 entries before and after testing.

The [RC.1 native acceptance receipt](../release-notes/core/4.7.0-rc.1.json) records fixture and output hashes, Figure 2 cap positions, and each endpoint's cover checks. In both HTML forms and the rendered PDF, the caffeine figure showed blue 280–368 mg/kg intervals for the target and rank 1, with the separate orange 150–480 mg/kg target range. Two controlled rows tested intervals extending beyond the original axis, all five neighbor positions, exact values, a one-sided limit and missing observations. The caffeine Section 7 findings matched Core.7. [Reproduce the caffeine figure](USAGE.md#review-the-caffeine-catmos-figure) using the [three-row fixture](../examples/core-result-interpretation/caffeine_CATMoS_observed_ranges.csv).

## Recorded v4.2.1 checks

The packaged [validation summary](../workflow/OPERA_QPRF_Core/data/VALIDATION_SUMMARY.json) records the evidence used during authoring:

| Check group | Recorded scope |
|---|---|
| Main regression plus actual-CSV scenarios | 173 scenarios; 177 report payloads; 5,487 native view-input comparisons. |
| Core regressions | 125 scenarios; 129 payloads; 3,999 view-input comparisons. |
| Eight-chemical actual CSV | 40 separate and eight combined report payloads; 1,488 view-input comparisons. |
| Targeted content | 90 cases for constraint, code, validity and precision handling. |
| Additional guards | Eligibility, mixed-neighbor, domain/classification/rounding and duplicate-identity cases; final exact-agreement expression comparisons. |
| Supplied KNIME loaders | 516 XML configurations and 490 native node headers accepted. |
| Structural invariants | Original logical graph preserved; 211 legacy empty-binding corrections and offline gates retained. |

These categories have different granularities and should not be added into a single claimed count of complete KNIME runs. The extra boundary set, for example, produced 16 report payloads and 496 view-input checks. See the machine-readable summary for the full breakdown.

## What these checks do and do not establish

Checks evaluated archive-derived Java/native Expression logic, modeled table and Rule Engine operations, selected actual KNIME expression/settings code and native XML/header loaders. The main suite checked scientific evidence and report inputs. The final small exact-agreement guard was bound separately to the tested archive and exercised directly.

No complete KNIME Analytics Platform GUI/batch run, native CEF/PDF render or controlled wall-clock benchmark of v4.2.1 was performed in the authoring environment. Online reference fixtures were synthetic rather than live HTTP verification. The public repository does not include or claim a fully reproducible KNIME CI harness: the authoring probes used supplied KNIME classes and development dependencies that are not redistributed here.

## Maintainer smoke checks before a public production designation

Run these checks in a clean KNIME 5.4 installation with compatible extensions. Record the platform, KNIME patch level, extension versions, input provenance, options and observed result in release notes or an issue.

1. Import the release archive as a fresh workflow and confirm there are no missing nodes or load errors.
2. Run the synthetic fixture offline in combined mode, then separate mode. It demonstrates interface behavior only; do not call its invented values prediction validation.
3. Run representative actual OPERA output with neighbors and inspect raw source fields against the corresponding report tables. Check missing-neighbor behavior with a second file.
4. Inspect HTML and every PDF page: table headers/body, indices on fixed axes, figures with captions, section identifiers and subsection pagination. True native page numbering is not implemented in KNIME 5.4.
5. Exercise a file with multiple chemical rows and check source-row separation and combined/separate output counts for supported populated models.
6. Run the same representative file through the documented batch command. Confirm output location and the raw audit/timing files.
7. Test online mode separately where network access is available; verify retrieval status, identity acceptance and provenance rather than assuming a returned record is the executed structure.
8. Time like-for-like reset/cold and warm executions if evaluating performance. Do not sum overlapping per-node timers as total elapsed time.

The earlier maintainer feedback that v4.2.0 became fast is useful operational evidence, not a controlled percentage benchmark for all datasets or later versions.

## Extending coverage

For a new interpretation, add a meaningful positive case, a negative or missing case and the decisive boundary cases. Preserve raw evidence, endpoint units, missing-versus-zero distinctions, source-row isolation and model-version provenance. Validate both combined and separate reporting where grouping can affect the new rule.

Update runtime handling first, then the inventory and documentation. Use model/QMRF review when adding a new endpoint or field-map family. A row marked covered is not a universal scientific guarantee.

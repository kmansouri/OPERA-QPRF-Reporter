# OPERA QPRF Reporter

Generate detailed **QSAR Prediction Reporting Format (QPRF)** reports from OPERA prediction CSV files in **KNIME Analytics Platform 5.4**.

The workflow assembles predictions, applicability-domain and confidence information, nearest-neighbor evidence, model documentation and endpoint-specific interpretation into PDF and HTML reports. Offline generation is automated and complete without a runtime LLM or a separate Python/R environment. Native KNIME and community extension nodes remain accessible for inspection, editing and sharing.

**Current version: v4.3.16.** This cumulative release follows public v4.2.1. Intermediate 4.3.x builds are development history; no intermediate public releases or tags are required. See the [changelog](CHANGELOG.md), [release notes](docs/RELEASE_NOTES_v4.3.16.md) and [validation scope](docs/VALIDATION.md).

## Get started

1. Download `OPERA_QPRF_Reporter_KNIME54_v4.3.16.knwf` from the repository's **Releases** page.
2. Install KNIME **5.4** and the [compatible extensions](docs/INSTALLATION.md), including Reporting, RDKit and Vernalis flow control.
3. Import the archive as a new workflow. Open **Choose OPERA file and options** on the main canvas.
4. Select a completed OPERA prediction CSV, choose offline/online and combined/separate reports, then execute.
5. Find the reports **beside the input CSV** by default.

The prediction CSV is the only mandatory external data input. QMRFs, endpoint/descriptor documentation and interpretation tables are bundled. See [Usage](docs/USAGE.md) for GUI settings and command-line examples, and [OPERA integration](docs/OPERA_INTEGRATION.md) for the caller contract. This release provides that interface; it does not install OPERA v3 GUI/CLI controls.

## Example output

![CATMoS target and nearest-neighbor structure-response figure](examples/figures/CATMoS_structure_response.png)

This is a rendering of a native v4.3.16 report page. Supplied target and neighbor SMILES are depicted locally beside the prediction, exported range and available experimental/stored modeled responses. CATMoS LD50 uses **linear mg/kg**. Experimental intervals are not invented exact points, and the exported range is not automatically a calibrated 95% interval.

The [example collection](examples/README.md) includes five current offline PDFs, a clearly labeled earlier online example, a reconstructed one-row demonstration CSV and provenance. Public example copies remove local input directories; scientific values and source basenames are preserved. The demonstration CSV is not the original byte-for-byte source of the current PDFs.

## What the reports contain

| Content | Behavior |
| --- | --- |
| Opening summaries | Predictions, units, ranges, available target experiments, AD/confidence indicators and neighbor-pair counts. |
| Substance and software provenance | Supplied identifiers, reporter/library version, inferred OPERA filename labels, historical QMRF references and optional execution declarations are distinguished. |
| Applicability and confidence | Global AD, local AD and confidence are explained independently and interpreted together with retained neighbor evidence. |
| Model documentation | Historical QMRF identity, reported performance, descriptor definitions, endpoint relevance and source/version limitations. |
| Neighbor evidence | Exact, missing, zero, negative and interval/bounded entries remain distinct; observations are separated from stored modeled responses. |
| Evidence sensitivity | Recognized target matches and identical repeated records are identified; retained-pair diagnostics qualify sparse evidence. |
| Structures and figures | Supplied SMILES are drawn locally, with target/range and neighbor observations/stored predictions on the endpoint scale in Section 4. |
| Mechanistic interpretation | Stored model/descriptor rationale is adapted to exported query and neighbor evidence, without inventing feature values or causal contributions. |
| Audit and sources | Source-qualified documentation and parsed-row audit references support inspection of original exported cell values. |

Separate mode produces a report per source row/model; combined mode groups selected models per source row. Automatic model detection uses recognized populated prediction fields. HTML/PDF share scientific content, while browser presentation and pagination can differ.

## Covered models and execution evidence

Detailed bundled QMRF-based content covers **14 families**: AOH, BCF, BioDeg, BP, HL, KM, KOA, Koc, LogP, MP, ReadyBiodeg, VP, WS and CATMoS. This is documentation coverage, distinct from native execution of every endpoint.

The current native v4.3.16 evidence consists of **two offline separate-report runs**, each containing BP, CATMoS, LogP, MP and VP for one input record: **10 PDFs, 188 pages and 10 main figures** across the two runs. Corrected labels, reported evidence and figures remained intact. The preceding v4.3.15 acceptance set includes online separate and eight-row offline combined reports, totaling **625 distinct pages and 45 figures**. Those earlier reports retain their actual version labels.

Staged native neighbor checks retain the 99-field diagnostic contract. On the supplied v4.3.16 repeat, diagnostics recorded **1.560 s**, canonical content **9.395 s**, native captures **35.019 s** and PDF writing **8.509 s**. These are selected stage durations, not full workflow wall-clock times or a controlled cross-version benchmark. The initial approximately 40-second content-stage delay did not persist; its cause remains uncertain. See [Validation](docs/VALIDATION.md).

The final v4.3.16 patch clarifies the combined descriptor introduction with model-specific counts, aligns **Model / rank** headings and separates **Bundled identity name/mapping** from optional online candidates. It preserves calculations, graph connections and report capture/writer ordering.

## Offline and online modes

**Offline:** reports use the OPERA export, bundled documentation and local supplied-SMILES depictions. No runtime LLM or internet connection is required after compatible extensions are installed. The workflow does not recompute OPERA predictions or reconstruct missing executed descriptor values. No new RDKit descriptor, fingerprint, similarity or salt-code calculations are introduced.

**Online:** gated PubChem retrieval adds source-qualified query/neighbor identity candidates, computed properties and qualified comparisons with retrieval provenance. External properties do not replace OPERA results, become OPERA descriptor values or establish experimental validation. Runtime LLM synthesis, broad literature search and endpoint-study retrieval are future work.

## Editing and reproducibility

The exact editable workflow is under [`workflow/OPERA_QPRF_Reporter`](workflow/OPERA_QPRF_Reporter). The release `.knwf` is the unchanged archive used for the reviewed runs. Source bytes match the archive; later review evidence is recorded in repository documentation rather than rewriting historical build metadata. Keep the workflow data area intact. The base offline reference catalogue remains v4.3.4; QMRF/model documents retain their historical versions.

Use the annotated metanodes and accessible root input component to edit the workflow in KNIME. No programming environment is needed for routine editing. Report generation does not require an interactive expert review step. See [Contributing](CONTRIBUTING.md), [selected development history](docs/DEVELOPMENT_HISTORY.md) and [Roadmap](docs/ROADMAP.md).

## Known limits

Native v4.3.16 combined output, the revised combined introduction, CLI/headless execution, current companion HTML review and online failure/no-hit paths remain unverified. Earlier native online/combined evidence is v4.3.15. Some continuation pages remain sparse; physical page numbers and PDF bookmarks are absent. Exact executed model/structure correspondence and missing query feature values remain evidence limitations. The current reports retain an unresolved displayed-source-basename versus report-filename difference; see example provenance.

AD/confidence indices are not probabilities of correctness, and neighbor errors are not target-specific validation. Historical documentation and automatic report assembly do not establish QAF certification or regulatory acceptance. The reporter supports scientific assessment of available evidence.

## Citation and related software

Use [CITATION.cff](CITATION.cff) and identify the actual release used. No software DOI or publication date is invented. Preserve the repository's established license and contributor attributions when applying this update; see [third-party notices](THIRD_PARTY_NOTICES.md).

- [OPERA source, models and releases](https://github.com/NIEHS/OPERA)
- [OPERA publication](https://doi.org/10.1186/s13321-018-0263-1)
- [QSAR-ready workflow publication](https://doi.org/10.1186/s13321-024-00814-3)

The QPRF Reporter manuscript, OPERA v3 integration and optional deployed MoVIZ/LLM service remain work in progress.

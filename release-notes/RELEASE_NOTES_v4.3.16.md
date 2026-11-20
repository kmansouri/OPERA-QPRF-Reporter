# OPERA QPRF Reporter v4.3.16

Automated, offline-capable QPRF reporting for OPERA prediction outputs in **KNIME Analytics Platform 5.4**.

This regular release collects the improvements developed since the last public release, **v4.2.1**. Only the current v4.3.16 workflow needs to be released. The intervening 4.3.x versions are development history, not additional public releases or required upgrade steps.

## Highlights since v4.2.1

- **Structure-response figures:** locally depict the supplied target and nearest-neighbor SMILES and place them beside the target prediction, exported range and available experimental/stored modeled neighbor responses. Figures belong to Section 4. CATMoS LD50 uses **linear mg/kg**.
- **Richer offline interpretation:** combine model-specific endpoint and descriptor rationale with exported query/neighbor evidence. Explain global AD, local AD and confidence separately and together; favorable indices do not replace missing or weak local response evidence.
- **Qualified neighbor diagnostics:** distinguish missing, exact, zero, negative and interval/bounded responses; identify exported target matches and repeated identical records; report retained-pair sensitivity and qualify zero- or one-pair evidence.
- **Clearer provenance:** distinguish the reporter/library version, inferred OPERA filename label, historical QMRF version and any supplied execution declaration. Bundled documentation does not establish an archived prediction's exact model bundle or executed QSAR-ready graph.
- **Separate and combined reporting:** opening endpoint summaries, model-labeled evidence tables, consolidated shared context and a report group per source row or source-row/model pair. Models are detected automatically from recognized populated fields. Outputs are written beside the input CSV by default.
- **Useful optional online context:** gated PubChem lookups provide source-qualified identity candidates, computed properties and target-neighbor comparisons with retrieval provenance. Retrieved properties do not replace OPERA values or constitute experimental validation. Offline reporting remains complete without an LLM or internet connection after compatible extensions are installed.
- **Editable KNIME organization:** the input component remains accessible on the main canvas, with annotated metanodes and parallel scientific preparation. Native report captures retain their serialized order for stability.
- **Faster diagnostic architecture:** staged native neighbor checks use a narrow input branch and cached identifiers instead of one large dependent Expression block. The public 99-field diagnostic contract is retained. A limited DTXSID-only active-record count correction is included. Expanded runtime salt analysis was removed during development; OPERA performs applicable salt handling during prediction.

The workflow uses native KNIME and community extension nodes. No Python/R environment, Java Snippet or custom JavaScript script nodes are required. Existing RDKit nodes draw supplied structures locally; this update adds no descriptor, fingerprint or similarity calculations.

## Final corrections in v4.3.16

- Introduce the **combined descriptor table neutrally**, with model-specific counts derived from the bundled descriptor tables. Preserve every descriptor definition, endpoint-relevance statement, source reference and separate-report introduction.
- Use **Model / rank** consistently in native and styled table headings and their column configurations.
- Label **Bundled identity name** and **Bundled identity mapping** explicitly, so an absent bundled record is not confused with a failed online PubChem lookup.

These presentation corrections preserve prediction values, diagnostic formulas, matching/exclusion rules, workflow connections, GUI/CLI variables, output destinations, network gates and report capture/writer order. No new nodes, network requests or report captures are added.

## Validation evidence

**Documentation coverage:** bundled QMRF-based content covers **14 model families**: AOH, BCF, BioDeg, BP, HL, KM, KOA, Koc, LogP, MP, ReadyBiodeg, VP, WS and CATMoS. Serialized/reference checks cover all 14. Native execution evidence is narrower.

**Native v4.3.15 baseline:** five online separate-model PDFs and eight offline combined PDFs were reviewed, covering BP, CATMoS, LogP, MP and VP. The combined batch contains eight input records, including repeated identities and alternate identifiers, with 40 endpoint assessments. This acceptance set totals **625 distinct pages and 45 structure-response figures**. Retained-neighbor statistics were independently checked; no numerical row-association or blocking rendering defect was found in the reviewed cases.

**Native v4.3.16:** the same five-model, one-record offline separate report set was reviewed in an initial run and a repeat, **94 pages per run**. Corrected identity and model/rank labels display properly; all five figures are present and readable. Text is unchanged except for intended wording/version/timestamp updates relative to the prior offline baseline. The repeat's rendered pages match the initial v4.3.16 pages after masking only the compilation-date line. Minor inherited sparse continuation pages remain.

### Recorded v4.3.16 stage durations

| Stage | Initial run | Repeat |
| --- | ---: | ---: |
| Neighbor diagnostics | 4.400 s | 1.560 s |
| Canonical content, node 6002 | 39.503 s | 9.395 s |
| Native report captures | 82.797 s | 35.019 s |
| PDF writing | 22.336 s | 8.509 s |

The repeat was isolated by subtracting cumulative timing counters. These are **selected stage durations, not full workflow wall-clock measurements or a controlled cross-version speed benchmark**. The roughly 40-second canonical-content delay did not persist. Its cause was not established, and some unchanged preparation stages remained slower than an earlier v4.3.15 repeat. No additional workflow change was justified by this timing export alone.

## Known limits

- Native v4.3.16 combined reporting, including the revised pooled descriptor introduction, still needs confirmation. Its serialized/reference checks pass; native combined baseline evidence is from v4.3.15.
- The supplied v4.3.16 runs are offline/separate. Native online success-path evidence is from v4.3.15. Timeout, no-hit, ambiguity and unavailable-service paths were not exercised by these acceptance runs.
- CLI/headless execution and end-to-end OPERA GUI/CLI integration remain unverified. The documented caller interface is provided; this package does not install new OPERA controls.
- Current companion HTMLs and the original eight-row batch CSV were not supplied for the latest review. Embedded audits and report consistency do not authenticate original CSV bytes or executed model/structure provenance.
- Some continuation pages have excess white space. True PDF page numbers and PDF bookmarks are not included.
- Historical QMRFs still require updating and correspondence with executed model artifacts. Reported ranges are not automatically calibrated 95% intervals; AD/confidence indices are not probabilities of correctness, and neighbor errors are not target-specific validation.
- Runtime LLM enrichment, broad online literature retrieval, new experimental evidence extraction, OPERA v3 integration and deployed MoVIZ/LLM services remain future work. No regulatory acceptance or QAF certification is claimed.

See the repository README and validation documentation for installation, manual use, command-line examples, OPERA caller guidance and the precise evidence scope. The supplied workflow archive is the tested v4.3.16 binary; later review evidence is recorded in release documentation without rewriting that archive's historical build metadata.

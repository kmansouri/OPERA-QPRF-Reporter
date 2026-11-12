# OPERA QPRF Reporter

A native KNIME Analytics Platform **5.4** workflow that turns an OPERA prediction CSV into detailed QSAR Prediction Reporting Format (QPRF) scientific review drafts. The latest workflow version is **4.2.1**; the underlying model interpretation library is identified separately as **3.8.0**.

The prediction CSV is the only required user data. The workflow detects supported populated models, supports multiple chemicals, and writes HTML/PDF reports beside the input file by default. It supports manual configuration and command-line batch execution. Offline runs use bundled QMRFs and model profiles. Optional online runs request PubChem reference information with identity and provenance checks.

No Python, R, JavaSnippet script, JavaScript script, external executable or runtime LLM node is required. Native String Manipulation nodes still require the corresponding KNIME extension. KNIME and its required extensions must be installed separately.

## Start here

1. Download `OPERA_QPRF_Reporter_NoPython_KNIME54_v4.2.1.knwf` from this repository's **Releases** page.
2. Install KNIME Analytics Platform 5.4 and the [required extensions](docs/INSTALLATION.md).
3. Import the archive as a fresh workflow. Open **Choose OPERA file and options** on the main canvas.
4. Select an OPERA prediction CSV. Start with **offline** mode and select combined or separate reporting.
5. Execute the workflow and review the generated reports and evidence limitations.

For a format-only example, use [the synthetic fixture](examples/synthetic_minimal_OPERA.csv). Its values are invented to demonstrate the file interface; they are not OPERA predictions or scientific validation data.

- [Installation and troubleshooting](docs/INSTALLATION.md)
- [Manual and command-line use](docs/USAGE.md)
- [Interpretation scope and limits](docs/INTERPRETATION.md)
- [Architecture and editing map](docs/ARCHITECTURE.md)
- [Validation evidence and reproducible smoke checks](docs/VALIDATION.md)
- [Change log](CHANGELOG.md) and [development history](docs/DEVELOPMENT_HISTORY.md)

## Supported model coverage

| Group | Supported profiles |
|---|---|
| Physicochemical | LogP, MP, BP, VP, WS, HL, KOA |
| Environmental fate | AOH, BCF, BioDeg, KM, Koc, ReadyBiodeg |
| Toxicity | CATMoS continuous LD50 and its associated categorical calls |

Fourteen QMRFs and endpoint-specific descriptor, validation and mechanism profiles are bundled. FUB, CACO2 and other endpoints without a bundled reviewed profile remain outside this release's documented scope. Coverage is not equivalent to every model available in OPERA.

## Reports and interpretation

The report combines substance/input provenance, exported prediction and domain evidence, historical model validation, nearest-neighbor evidence, descriptor definitions, mechanistic rationale, adequacy questions and source references. It keeps exported predictions and raw evidence separate from computed descriptive neighbor diagnostics and conditional scientific interpretation.

Version 4.2.1 adds constraint-aware experimental comparisons, BP/MP consistency flags, stronger CATMoS validity checks, consistent chart axes and native prose layout changes. It retains the v4.2.0 compiled-expression cache correction and complete offline gating of the online lookup components. The default report combines models for each chemical; separate mode writes one report per chemical/model.

## Validation status

The recorded validation comprises **173 main scenarios, 177 report payloads and 5,487 native view-input comparisons**, plus 90 targeted content cases and additional boundary/eligibility checks. Supplied KNIME loaders accepted 516 configuration XML files and 490 native node headers. See the [validation guide](docs/VALIDATION.md) for what these checks establish.

These checks used archive-derived expressions, modeled table/rule operations and selected actual KNIME expression/settings code. They were **not** complete KNIME GUI/batch runs or native PDF/CEF renders of v4.2.1. The public repository does not claim a fully automated KNIME CI test suite. Maintainers should record destination-installation smoke tests and inspect PDF pagination before designating a release as production ready.

## Scientific and platform limits

The reports are scientific review drafts. They do not infer missing structures, descriptor values, independent validation or executed model-version correspondence. Historical QMRF statistics may describe an older model than the executable that produced a CSV. A 73-entry [coverage inventory](workflow/OPERA_QPRF_Reporter_NoPython/data/INTERPRETATION_COVERAGE.csv) records implemented handling, documented limits and deferred scope; it is not a runtime rule table or an exhaustive catalogue of chemistry.

The pinned native KNIME 5.4 reporting settings do not provide automatic page numbers or running page headers/footers. Chemical/model identifiers are repeated at section boundaries. Native PDF pagination still needs inspection on the receiving installation.

## Repository contents

`workflow/OPERA_QPRF_Reporter_NoPython/` is the expanded workflow source, including its required `data/` assets. Installable `.knwf` files belong in GitHub Releases. Keep the expanded source at this stable path across version tags so XML and CSV changes can be reviewed.

The publication package removes an unused reference slide deck and converts development-machine paths in build provenance to portable labels. These packaging changes do not modify node settings or model assets. See the publication notes supplied with the release files.

## Citation, license and attribution

Review [CITATION.cff](CITATION.cff) for the workflow citation and cite the applicable OPERA/model publications and QMRFs when reporting scientific results. Repository maintainers should confirm the author list and add a repository URL or DOI only after those identifiers exist.

The maintainer chooses the repository license in the root `LICENSE` file. Upstream OPERA uses MIT, which is an option for the maintainer to consider; this statement does not assign a license to separately owned materials. Preserve the [third-party notices](THIRD_PARTY_NOTICES.md) for QMRFs, reference context and separately installed dependencies.

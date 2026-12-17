# Changelog

## v4.7.0 (Core)

Core adds endpoint-specific opening interpretations across 14 QMRF-backed families, deterministic Section 7 questions and a machine-readable selected-findings export. CATMoS Figure 2 shows blue whiskers for bounded experimental LD50 observations at the target and all five neighbor ranks. The source ZIP contains the editable workflow, build tools, test fixtures and validation receipts. [Release notes](RELEASE_NOTES.md)

## v4.7.0-rc.1 (Core release candidate)

CATMoS Figure 2 plots the reported experimental rat oral LD50 interval as a capped blue line for the target and each neighbor with two usable bounds. The target line is offset from the orange exported prediction range. A single measurement keeps its blue point. Qualified and missing values retain their source treatment in the report. Section 7 uses exact observations for point-error diagnostics.

## v4.7.0-core.7

All 14 Core endpoints have an opening interpretation. CATMoS uses its rat oral LD50 and its separate VT, NT, EPA and GHS calls. The other quantitative reports use each endpoint's documented response scale, domain evidence and retained neighbor records.

## v4.7.0-core.6

The LogP and ReadyBiodeg result summaries interpret the target result alongside selected neighbor measurements or classes and link each cited rank to its structure display. LogP reports show how omitting the largest contributor changes the maximum absolute error among retained neighbors.

## v4.7.0-core.5

Core preserves unambiguous CAS and DTXSID values from delimited OPERA neighbor fields in section 7 findings, including BioDeg. Multiple distinct identifiers remain independently unresolved in the single-value TSV fields. Core also reads both bracketed hyphen and colon forms of the CATMoS predicted LD50 range for display and range checks.

## v4.7.0-core.4

Section 7 selects CATMoS target-study questions using the model's VT, NT, EPA and GHS class definitions. Core and the optional AI workflow now have independent source directories and can be packaged separately.

## v4.7.0-core.3

When experimental and stored ReadyBiodeg classes disagree among retained neighbors, section 7 asks one question identifying the affected records. Each contributes one row to the selected-findings TSV.

## v4.7.0-core.2

Core exports the section 7 questions and their source records to a UTF-8 TSV alongside each run's reports. Each finding carries the source row, endpoint, record identifiers and the observed and stored comparison roles.

## v4.7.0-core.1

The first key-free Core development build branches from v4.6.0. Section 7 calculates retained-neighbor error summaries for eligible continuous endpoints and selects record-specific follow-up questions. The supplied OPERA predictions and scientific reference library retain their original provenance.

## v4.3.16 - Current cumulative release

This is the intended next regular release after public v4.2.1. Intermediate 4.3.x builds were development versions, not implied public releases or upgrade requirements. The actual publication date is assigned by GitHub when published.

See the [complete release notes](workflow/OPERA_QPRF_Core/data/RELEASE_NOTES_v4.3.16.md) for current behavior, final wording corrections, recorded native runs and limitations.

Highlights since v4.2.1: offline supplied-SMILES target/neighbor structure-response figures; model-specific AD/confidence, descriptor and mechanism interpretation; retained-pair diagnostics; clearer provenance and combined reporting; gated PubChem context; accessible annotated workflow organization; staged native diagnostics and improved report-capture stability.

The final patch fixes the combined descriptor introduction and counts, model/rank headings and bundled identity labels. It adds no processing nodes, chemistry calculations, web requests or report captures. The exact released archive is preserved as tested.

## Selected development milestones

The [development history](docs/DEVELOPMENT_HISTORY.md) retains three main points: **v4.2.1** as the public baseline, **v4.3.8** as an unpublished reporting milestone and **v4.3.16** as the cumulative current release. Relevant later engineering work is summarized without inventing commits, old tags, release dates or prior public releases.

Retain genuine existing repository commits and any earlier public release notes when applying this update.

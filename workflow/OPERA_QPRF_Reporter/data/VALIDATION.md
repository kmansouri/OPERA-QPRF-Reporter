# Validation and evidence scope - v4.3.16

This document separates the **maintainer's native v4.3.15 acceptance evidence** from the **v4.3.16 wording patch**. Authoring/reference checks are not native KNIME execution, and output review is not an independent validation of OPERA's QSAR models.

## Version distinction

| Item | Evidence status |
| --- | --- |
| v4.3.15 native GUI execution | Maintainer-generated PDF/timing outputs supplied and reviewed on 2026-11-19 |
| v4.3.16 patch | Wording/metadata changes based on the reviewed v4.3.15 workflow; see the bundled current build validation for exact authoring checks |
| v4.3.16 native PDF/HTML execution | Not established by the earlier v4.3.15 reports |
| CLI/headless and automatic OPERA invocation | Contract documented; execution not verified by the supplied GUI evidence |
| QMRF/model-version correspondence | Historical documentation does not by itself identify an imported prediction's executed model artifact |

No claim of a new native v4.3.16 benchmark, every-platform compatibility, clean-install certification, universal input coverage, QAF conformity or regulatory acceptance follows from these checks.

## Native v4.3.15 acceptance set

### Online separate reports

The first source row (58-08-2) produced five online PDFs: BP (20 pages), CATMoS (22), LogP (20), MP (20) and VP (20), totaling **102 pages**. Each includes a query candidate and five neighbor PubChem snapshots with retrieval provenance, qualified computed-property context and the locally depicted structure-response figure.

The exported points, ranges, experiments, AD/confidence indicators and retained-pair diagnostics agree with corresponding offline evidence after pagination/header normalization. PubChem properties are not treated as OPERA features or experimental validation, and online lookup does not alter OPERA values. All supplied lookups succeeded; this verifies the observed success path only.

### Offline combined reports

Eight source rows produced eight combined PDFs, each with five model assessments and five structure-response figures:

| Source row | Exported identifier | Pages |
| --- | --- | ---: |
| 1 | 58-08-2 | 65 |
| 2 | DTXSID2020006 | 66 |
| 3 | 108-88-3 | 65 |
| 4 | DTXSID0020232 | 65 |
| 5 | 103-90-2 | 65 |
| 6 | 108-95-2 | 66 |
| 7 | 58-08-2 | 65 |
| 8 | 108-88-3 | 66 |

This is **eight input records**, not eight distinct chemicals. Repeated identities and CAS/DTXSID representations exercise source-row preservation, while different experimental entries test against cross-row contamination. The combined set totals **523 pages, 40 endpoint assessments and 40 figures**. A duplicate row-8 PDF and duplicate combined timing upload are byte-identical copies and do not count as separate runs.

Together the two sets contain **13 unique PDFs, 625 pages and 45 main structure-response figures**.

## Scientific consistency checks

- All five endpoint assessments retain their response scale, model identity, source row, eight sections and model-specific figures. CATMoS uses linear **mg/kg** for final and neighbor LD50 responses.
- Independent recalculation agrees with displayed retained-pair counts, MAE, RMSE and signed bias at reported precision. A sole retained pair is described as a discrepancy; zero retained pairs do not acquire invented error statistics.
- Missing observations, exact zero, negative values, intervals/bounds, target matches and identical repeated records remain distinct. Experimental intervals are not replaced by midpoints or treated as exact residual pairs.
- Favorable global AD does not override limited local support or confidence, and favorable indices do not replace absent independent neighbor corroboration.
- Repeated source chemicals retain their own experimental entries. Row 7's absent experiments do not inherit row 1's values; rows 3 and 8 likewise retain their different exported observations.
- CATMoS range/category-boundary context respects interval endpoints and distinguishes the open-ended model GHS code from a formal GHS Category 5 conclusion.
- The combined descriptor rows retain their model prefixes. In the audited first four combined PDFs, all 73 rows and 146 definition/relevance blocks match the source catalogue. All five endpoint-specific mechanism blocks are present. The defect motivating v4.3.16 is the scope of the pooled-table introduction, not missing descriptor or mechanistic content.

The original eight-row CSV was unavailable. These checks use report cross-section agreement, embedded raw-cell audits and supplied comparison evidence. They do not authenticate the CSV's original bytes, execution date, model bundle or executed QSAR-ready graph.

## Visual review

All 625 pages were rasterized and represented in inspected overview/contact sheets. Word geometry was checked throughout; representative full-resolution pages covered every tested model, cover summaries, long tables, continuations, figures, PubChem prose and adequacy sections.

No out-of-page text, blank pages, clipped table columns, stacked letters, missing figures or duplicated section blocks were found. The figures are placed within Section 4. Exact-pair title/header/data cohesion and the Section 7 heading/table behavior are improved. Full-resolution inspection was representative, not a claim that every character in every table was manually proofread.

Remaining presentation limitations are sparse commentary/descriptor continuation pages, long combined reports and absent PDF bookmarks/page numbering. The three wording defects identified in this review are addressed by the current patch; its final native pagination still needs confirmation.

## Timing interpretation

Timing CSVs contain cumulative counts and durations. The online pass was isolated from the preceding offline repeat, and the combined pass from the online pass. All 570 node IDs and duration/count deltas were consistent with nonnegative increments. A duplicate timing upload does not constitute a second batch run.

| Isolated pass | Diagnostic child-node total | Native capture total | PDF writing | Expected PDF files |
| --- | ---: | ---: | ---: | ---: |
| Online first row | 0.705 s | 17.104 s | 4.145 s | 5 |
| Offline combined, eight rows | 0.903 s | 60.989 s | 13.499 s | 8 |

Native capture includes the two section groups and model figure captures: 5 figure captures online and 40 combined. Capture plus writing records 21.249 s and 74.488 s respectively; the latter averages about 9.31 s per combined PDF. These are selected stage sums, **not full elapsed execution time**. Parent/child and parallel-branch timings overlap.

The online query GET node recorded 0.858 s and neighbor GET node 37.931 s. These node durations are not counts of individual HTTP requests. The offline pass recorded zero duration increments at both GET nodes; inactive-node execution counters can still advance. No severe late-iteration stall was apparent in this set. Do not extrapolate a precise speedup to other machines, input sizes or untested modes.

## Remaining acceptance checks

1. Import v4.3.16 into the target KNIME 5.4 installation and confirm the changed labels/preface in separate and combined native outputs, including a combined group without CATMoS.
2. Run a CLI/headless smoke test with an absolute `opera_csv`, check exit status/logs and confirm expected PDF/HTML files. The input form must not become a blocking prompt.
3. Compare current native/styled HTML with PDF, and exercise online unavailable-service/no-hit behavior without changing exported evidence.
4. Extend native endpoint coverage beyond BP, CATMoS, LogP, MP and VP when representative exports are available. Keep QMRF updates and model-artifact correspondence separately versioned.

These checks do not require interactive report editing. They define the evidence still needed for additional release claims; the workflow continues to generate reports automatically.

Historical development record. This is not the current setup or acceptance status; see README.md and VALIDATION.md.

# OPERA QPRF Reporter v4.3.16

Wording maintenance update for KNIME Analytics Platform 5.4, based on v4.3.15. This is the intended next release after the last public version, **v4.2.1**. Intermediate 4.3.x development versions need not be published as separate releases or tags.

## Corrections in this patch

- **Combined descriptor-table introduction:** replace the CATMoS-only "23 descriptors" lead-in above a pooled multi-model table with a neutral introduction and counts for the models present. Preserve model-specific separate-report introductions, descriptor definitions, endpoint relevance and source references.
- **Model/rank headings:** use "Model / rank" wherever cells contain values such as "BP / 1", consistently across native and styled report paths.
- **Bundled identity labels:** distinguish stored/bundled identity mapping from the optional live PubChem candidate. The absence of an offline curated match must not appear to negate a successful online lookup.
- Refresh release and validation documentation to record the maintainer's native v4.3.15 evidence, while distinguishing that evidence from v4.3.16 authoring/reference checks.

The patch preserves prediction values, numerical formulas, matching/exclusion rules, node connections, input options, CLI variables, output destinations, reporting sequence and online gates. It adds no chemistry calculations, web requests, report captures or required software extensions. It introduces no LLM feature.

## Included improvements since public v4.2.1

- Local supplied-SMILES depictions of targets and nearest neighbors, shown alongside target prediction/range and available observed/stored neighbor responses. Figures are placed in Section 4 of both report paths. CATMoS retains a linear mg/kg response scale.
- Model-specific offline interpretation and QMRF/descriptor context, with independent and joint interpretation of global AD, local AD and confidence. Original, historical and inferred version information is explicitly distinguished.
- Exact, missing, negative, zero and interval/bounded-response handling; target/repeated-record identification; retained-pair sensitivity diagnostics that qualify sparse evidence instead of presenting self-matches as independent validation.
- Opening endpoint summaries, combined-model reports per source row, consolidated shared context, readable native tables, complete wrapped audit values and portable same-folder audit references.
- Optional source-qualified PubChem identity/property enrichment for target and neighbors. Offline operation remains complete and does not call an LLM.
- Accessible root input component, annotated metanodes and parallel scientific preparation, with serialized native capture/writer ordering retained for stability.
- Staged neighbor diagnostics introduced in v4.3.15: narrow the calculation input, cache identifiers and materialize dependent outputs across small native Expression stages. The public 99-field diagnostic contract is retained, with a limited DTXSID-only active-record correction. Expanded runtime salt analysis was removed during development; applicable salt handling remains OPERA's responsibility during prediction.

## Evidence behind this release

The maintainer-generated native **v4.3.15** acceptance set reviewed on **2026-11-19** contains:

- Five online separate-model PDFs for the first input row: BP, CATMoS, LogP, MP and VP.
- Eight offline combined PDFs, each covering five models: **40 endpoint assessments** across eight input records, including repeated chemical identities with different experimental entries.
- **625 distinct PDF pages and 45 structure-response figures**. Duplicate file uploads were counted once.

Review found no numerical/row-association regression in those cases. Retained-neighbor statistics agree with independent recalculation; missing values, exact zero, intervals, self-exclusion and repeated records remain appropriately qualified. Visual review found no clipped tables, stacked letters, missing figures or blank pages. The minor wording defects corrected here were identified during that review.

| Recorded stage duration | One-row online, five separate PDFs | Eight-row offline, eight combined PDFs |
| --- | ---: | ---: |
| Neighbor diagnostics | 0.705 s | 0.903 s |
| Native report capture | 17.104 s | 60.989 s |
| PDF writing | 4.145 s | 13.499 s |

These values isolate selected stages from cumulative timing counters. They are **not full workflow wall-clock measurements**, a controlled online/offline benchmark or timings measured for this wording patch. The online neighbor GET node recorded 37.931 s; both GET nodes recorded zero additional processing duration in the offline pass. Component and child durations can overlap and must not be summed indiscriminately.

## Validation boundaries and known limitations

- v4.3.16's new native import/rendering and timing are not established by the v4.3.15 output review. Consult the accompanying build validation for the exact static/reference patch checks.
- CLI/headless execution and end-to-end OPERA GUI/CLI integration remain unverified. Invocation examples document the existing contract; this package does not install OPERA controls.
- All supplied online lookups succeeded. Timeout, unavailable-service, no-hit and ambiguity paths were not exercised by this acceptance set.
- Current companion HTMLs and the original eight-row source CSV were not supplied for this review. Scientific consistency was checked against available comparison reports and embedded parsed-row audits, which do not prove byte-for-byte source fidelity.
- Native tests cover five model families, while bundled QMRF-based content covers fourteen. Historical model/QMRF versions require correspondence with the executed model bundle.
- Some sparse continuation pages remain. Combined reports are 65-66 pages in this acceptance set, without true page numbers or PDF bookmarks. These are editorial/navigation limitations.
- Reported ranges and AD/confidence indices do not establish target-specific accuracy or regulatory acceptance. Runtime LLM interpretation, broad online literature retrieval and new experimental evidence extraction are future work.

See [README](README.md) for import and CLI examples, and [Validation](VALIDATION.md) for reproducibility and evidence scope. Publish the current workflow asset; retrospective development notes do not imply intermediate public releases.

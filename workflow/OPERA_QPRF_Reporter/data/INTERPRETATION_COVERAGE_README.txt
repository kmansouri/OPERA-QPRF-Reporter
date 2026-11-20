INTERPRETATION COVERAGE — OPERA QPRF Reporter 4.2.1

INTERPRETATION_COVERAGE.csv and .json are documentation metadata, not runtime condition tables. Changing a row in these files does not change report interpretation. Runtime behavior is implemented in the cited KNIME nodes and model assets.

Scope: 14 bundled models: AOH, BCF, BioDeg, BP, HL, KM, KOA, Koc, LogP, MP, ReadyBiodeg, VP, WS, CATMoS. FUB, CACO2 and other missing-QMRF models remain deferred.

Status meanings:
COVERED: a specific handling path exists and has been inspected. Testing may be representative rather than exhaustive.
FIXED_IN_4.2.1: a bounded interpretation or guard added for this release. The release VALIDATION_SUMMARY.json controls the executed test status.
DOCUMENTED_LIMIT: the report preserves evidence and states a limit, or the export lacks enough information for a defensible automatic conclusion.
DEFERRED: outside the current documented model scope.

Validation uses archive-derived expressions, modeled table/rule operations, selected native expression/settings probes and representative user outputs. It does not prove all chemicals, all input syntaxes, all scientific mechanisms, every possible server failure or regulatory acceptance. Reference validation does not substitute for a native AP/PDF/HTTP run in the destination installation.

When extending the workflow: update the runtime handling first, add meaningful positive and negative fixtures, then update this inventory and the validation summary. Keep raw exports, missing-data distinctions, endpoint units and model/version provenance intact.

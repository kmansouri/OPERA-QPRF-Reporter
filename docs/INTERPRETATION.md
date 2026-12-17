# Interpretation scope and limits

## What the workflow interprets

The workflow reads documented OPERA field families and combines the exported prediction, response band, global domain flag, local applicability-domain index and confidence index. It relates them to the available observed/reference neighbor responses, source QMRF information and endpoint-specific mechanistic rationale. The axes answer different evidence questions; a high score does not override missing or contradictory evidence.

The fourteen profiles cover AOH, BCF, BioDeg, BP, HL, KM, KOA, Koc, LogP, MP, ReadyBiodeg, VP, WS and CATMoS. Model names and endpoint units must be kept distinct. In particular, negative values can be valid on logarithmic response scales and for some temperature endpoints; a blanket nonnegative-value rule is not appropriate. The KM profile explicitly retains a historical unit ambiguity rather than resolving it without evidence.

## Historical case inventory for 4.2.1

The retained 4.2.1 inventory documents 73 entries across 58 covered cases or profiles, six fixes, eight limits and one deferred case. The validation records describe the tests performed for each version. [Coverage CSV](../workflow/OPERA_QPRF_AI/data/INTERPRETATION_COVERAGE.csv) · [Validation records](VALIDATION.md)

| Status | Meaning |
|---|---|
| `COVERED` | A specific handling path exists; tests can be representative. |
| `FIXED_IN_4.2.1` | A bounded rule or guard was added; validation evidence is stated separately. |
| `DOCUMENTED_LIMIT` | An automatic conclusion is unsupported or evidence is absent. |
| `DEFERRED` | Outside this release's documented model scope. |

## Numerical and local evidence

Exact experimental entries are distinguished from strict/inclusive bounds and closed intervals. The report compares usable predictions and exported response bands with those constraints without inventing midpoints, exact residuals or calibrated coverage probabilities. Missing, nonfinite, malformed, reversed and physically invalid positive-response evidence receives guarded handling. Raw strings remain in the audit; numeric comparisons use KNIME/Java floating-point values.

Local MAE/RMSE/bias are descriptive checks of eligible exact exported neighbor pairs. Censored entries are retained but excluded from exact-pair error calculations. Nonpositive CATMoS LD50 observations/references cannot enter those statistics. Neighbor ranks can include duplicate identifiers or the target itself, so five records need not provide five independent analogs. An exact match between the target's exported experimental and final prediction fields is not independent validation.

A response band is not automatically a statistical confidence interval. Local/confidence indices are not probabilities, accuracy percentages or structural-similarity percentages. Historical validation statistics describe their documented model populations and versions, not the known error of the current target.

## CATMoS and cross-endpoint checks

In the AI reporter 4.7.0-dev.11, Figure 2 shows a blue whisker for a reported experimental LD50 interval and a blue dot for an exact observation, for the target and up to five neighbors. The target prediction range is orange. One-sided values retain their printed qualifier and missing observations have no mark. [CATMoS figure acceptance](../release-notes/ai/dev11-catmos-figure.json)

CATMoS code validity is checked independently of complete point/class concordance. Missing calls do not become zeros. Experimental intervals/bounds and the response band can imply different levels of support for point or categorical interpretations; the report preserves these distinctions and does not issue a formal hazard statement.

For applicable BP/MP reports, a finite exported BP below the corresponding MP is flagged for review of source conditions, pressure, phase, material form and endpoint coding. The rule retains both values and does not decide which is wrong. Compared values come from the same source chemical row; the check is not an invitation to merge unrelated materials or studies.

## Mechanistic interpretation and remaining limits

Descriptor definitions and model-level chemical rationale supply context. They do not establish query-specific feature values, causal contributions, pKa, stereochemistry or a proven mechanism when the executed structure and descriptor values are absent. Neighbor distances and weights cannot be reconstructed merely from ranks or identifiers.

Most bundled property QMRFs describe OPERA V1.5; CATMoS has its separate 2020 QMRF/version context. Correspondence with the later OPERA model bundle that produced a CSV still requires evidence. The output remains a scientific review draft until the intended use, assessor, executed model/structure record and adequacy assessment are supplied. FUB, CACO2 and other missing-QMRF profiles remain deferred.

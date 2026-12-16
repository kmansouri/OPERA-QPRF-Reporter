# Caffeine LogP document replay

The prepared finding identifies a reversal between the exported observations and stored predictions for neighbors 4 and 5 of caffeine. Core owns the subtraction order, retained ranks and finding selection. The pilot takes the supplied finding as input.

The selected document is the secondary OPERA report from the accepted dev.10 caffeine run. Its SHA-256, original table header, rows, and column roles are recorded in [provenance.json](provenance.json). The fixture reproduces the two selected cells. The report itself stays in the validation workspace. Only the Observation cell of each row is approved for this fixture.

| Neighbor | Exported ID | Observation from page 7 | Adjacent stored reference, excluded from selection |
| --- | --- | ---: | ---: |
| 4 | 83-67-0 / DTXSID9026132 | −0.78 | −0.02 |
| 5 | 611-59-6 / DTXSID2052281 | −0.22 | −0.33 |

Both observations are on the dimensionless log10 P scale documented on page 8. The report identifies the chemicals. Establishing the material actually assayed, measurement method and temperature requires additional evidence for each record.

`expected-response.tsv` is a hand-authored replay fixture. It cites the two observation cells and leaves six fields missing. Use it with the [offline investigation tool](../../../tools/ai/investigation/README.md). To exercise rejection, substitute the adjacent stored reference or swap the observation cells between records while keeping the declared locator. Both substitutions must fail.

The [native Core export replay](core-export/README.md) uses the four-row output from Core 4.7.0-core.2 and the matching v0.2 companion response.

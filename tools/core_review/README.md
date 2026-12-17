# Section 7 record checks

`question_rules.csv` defines the questions included in the offline report. Edit the question wording or the integer priority there. A lower priority number puts a question earlier in the report. Each template can use the fields allowed for its trigger in `questions.py`. Source identifiers fall back to the OPERA neighbor rank when the row has no usable CAS registry number.

From the Core checkout, run the following after editing the table.

```powershell
python tools/core_review/questions.py
python tools/core_review/questions.py --check
```

The builder embeds the questions in the section 7 Java Snippet. Workflow users can run the resulting KNIME package offline. To add a finding, implement it in the snippet calculation, give it a named trigger in `questions.py`, and add a row with its required fields and wording. Check cases with and without the finding, as well as cases where the finding overlaps an existing trigger.

The largest-error and ordering rules use retained neighbors with observed and stored numeric values. A reversed pair must switch order in the two series. A tie in either series cannot trigger a reversal. When the largest contributor belongs to the reversed pair, a single question asks for the original measurement and a comparison of the two records. A unique target-identity match with observations on both sides raises a separate question about shared study provenance.

For retained neighbors, evaluate the CAS and DTXSID lists separately. A padded value such as `591-76-4|` or two copies of the same value identifies one CAS. If the list contains distinct identifiers or a malformed token, keep the corresponding scalar field empty. Read the original source record by rank to examine the representative identifiers.

The ReadyBiodeg rule compares only retained neighbors whose observed and stored values are both binary classes. It lists all disagreeing ranks in a single question. Each corresponding TSV record has role `discordant_neighbor`. Other classification endpoints can define their own class labels and record checks.

To reproduce the caffeine class check in KNIME 5.4, select the [ReadyBiodeg input CSV](../../examples/core-selected-findings/caffeine_ReadyBiodeg_input.csv), choose offline mode and the ReadyBiodeg endpoint, and execute. The selected-findings TSV should match the [native output fixture](../../examples/core-selected-findings/caffeine_ReadyBiodeg.tsv).

CATMoS target questions use the separate VT, NT, EPA and GHS calls reported on the CATMoS row and the target experimental oral LD50. The rule checks whether a reported observation can extend beyond the relevant model class interval. An exact value at a closed upper limit belongs to that interval. The exported question retains the original measurement qualifier or range. The quantitative LD50 prediction and stored neighbor responses retain their original roles. See [Table 2 of the CATMoS publication](https://doi.org/10.1289/EHP8495).

To reproduce the caffeine CATMoS example, run [the single-row input](../../examples/core-selected-findings/caffeine_CATMoS_input.csv) offline with the CATMoS fields enabled. Compare the TSV with [the native example output](../../examples/core-selected-findings/caffeine_CATMoS.tsv). The [synthetic boundary](../../examples/core-selected-findings/CATMoS_synthetic_bounds.csv) and [invalid-input](../../examples/core-selected-findings/CATMoS_synthetic_invalid.csv) fixtures reuse the caffeine row and deliberately replace its values to test class limits, inequalities and missing fields. Their altered measurements and calls are test data.

To check the BioDeg identifier cases in KNIME 5.4, import Core, choose the [eight-row CSV](../../examples/core-selected-findings/BioDeg_synthetic_identifiers.csv), select BioDeg and run all eight rows offline. Row 1 retains the original caffeine neighbor fields. Rows 2 through 8 deliberately change identifiers to exercise duplicated, ambiguous, malformed and missing values. Compare the selected records for row 1 with the [native caffeine findings](../../examples/core-selected-findings/caffeine_BioDeg.tsv).

## Check the LogP and ReadyBiodeg interpretations

Run [the two-endpoint caffeine input](../../examples/core-result-interpretation/caffeine_LogP_ReadyBiodeg.csv) offline in separate layout. The Figure 2 links in the HTML should select the ranks cited on the cover. The full interpretation should be legible in the PDF. This fixture contains supplied SMILES, including a ReadyBiodeg record with the same SMILES as the target under a different CAS. The drawings show the supplied strings and carry that provenance.

Run [the controlled input](../../examples/core-result-interpretation/caffeine_controlled_ranks_and_missing.csv) in combined layout for both rows. The first row moves neighbor records between ranks and removes selected fields. The second supplies predictions with missing target and neighbor evidence. The figures, source ranks, comparisons and missing-data statements should follow each row.

## Check CATMoS and the remaining quantitative covers

Run [the seven CATMoS control rows](../../examples/core-result-interpretation/caffeine_CATMoS_class_controls.csv) for CATMoS in separate layout. Row 1 retains the caffeine inputs. Rows 2 through 7 change target values and class calls to exercise exact cutoffs, a censored observation, and invalid or missing values. Compare the opening paragraph with the exported rat oral LD50 in mg/kg and each of the four separate model calls. For row 1, the observed 280–368 mg/kg crosses the upper limit of 300 mg/kg for the exported GHS 3 category.

Each separate endpoint report places its interpretation on the first page. In a combined report the opening section includes all selected endpoints and can span several pages. The packager refreshes cover source-column names from the bundled query and neighbor field maps, including endpoint-specific prefixes and supported aliases.

## Package the Core workflow

From the unpacked Core source ZIP, open a shell in the directory containing `VERSION` and run the following with a new output path.

```powershell
python tools/core_review/questions.py --check
python tools/core_review/package_core.py ../OPERA_QPRF_Core_KNIME54_v4.7.0.knwf
```

The packager refreshes the graph counts and SHA-256 file list in the bundled manifest and writes the importable archive. Compare the resulting archive's SHA-256 with the workflow entry in the release's `SHA256SUMS`. Python is needed for packaging only.

For a native acceptance run, launch a separate KNIME 5.4 application copy with its own workspace, configuration and p2 area. Import the packaged workflow, choose offline mode and run the [caffeine CATMoS example](../../docs/USAGE.md#review-the-caffeine-catmos-figure). Inspect both the HTML and a rendered native PDF. Check the two capped blue experimental ranges, the distinct orange target prediction range, the stored points and the printed units.

For the CATMoS whisker controls, run all three rows of the [CATMoS observed-range fixture](../../examples/core-result-interpretation/caffeine_CATMoS_observed_ranges.csv) in separate layout. Row 1 retains the exported caffeine measurements. Rows 2 and 3 use synthetic observations. In row 2 the 18–38 and 800–1300 mg/kg bounds expand the shared scale, while a one-sided limit and a missing observation stay off the axis. Row 3 supplies distinct intervals at all five neighbor ranks, including a bracketed pair and an en dash.

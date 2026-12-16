Historical development record. This is not the current setup or acceptance status; see README.md and VALIDATION.md.

# OPERA QPRF Reporter v4.6.0-dev.6

This development candidate fixes the native dev.5 formatter error shown in the
supplied KNIME screenshot: String Manipulation #14520/#10 reports
`No such column: pv_request_heading`.

## Cause and correction

The new fate-section caption referenced the original request heading, but the
upstream deduplication GroupBy #7 dropped that field. KNIME resolves column
references while configuring the whole expression, even when the fate branch
would not be selected for a particular model. That blocked ordinary reports too.

The correction carries `pv_request_heading` through #7 as a String `First`
aggregation. Its existing 16 grouping keys, order setting and previous 37
aggregations remain unchanged. The original request URL and group already
identify the request; the added metadata field does not change deduplication.
No new node, connection, dependency or calculation is introduced.

The previous reference tests supplied full source rows directly to expressions.
They missed the field loss at the GroupBy boundary. The new regression checks
derive intermediate schemas from the saved node settings, reproduce the missing
column before the fix, and verify the renderer against projected post-GroupBy
rows after the fix. Source entries, citation IDs and selection order are checked
against the supplied native observation rows and fate fixtures.

## Other console messages in the screenshot

GroupBy #21 is intentionally configured as distinct-row deduplication with no
aggregation columns. Its separate 'No aggregation column defined' warning is
unchanged. The CSV overwrite warning reflects the existing Overwrite policy for
a file already at the native destination. Neither warning is suppressed by this
change. The missing-column issue is the correction in this release.

## Preserved scope and remaining checks

The EPA-free workflow, PubChem fate requests/cache, 53-field observation export,
13-field request export, source values and identifiers, OPERA calculations,
figures, QMRFs, GUI, qualification rules and grouping/selection logic are kept.
All runtime settings other than the four parallel aggregation arrays of #7
and build-version labels are unchanged. Source qualification and cited context
do not establish independent measurements, compatible conditions or a causal
mechanism. The new fate section's live JSON and native acceptance remain pending.

Saved-schema/expression and independent package checks pass. This corrected
candidate has not been run in native KNIME here; a native rerun is needed before
claiming the user-visible failure is resolved in that environment.

Download this candidate and save it locally in:
`<user-home>\Documents\work\OPERA\QPRF`.
This build session cannot write to that Windows folder directly.

Import dev.6 into KNIME and rerun the same input/settings first. Confirm #10 can
configure and finish, then retain fresh PDFs, timings and both evidence CSVs.
Use a fresh output folder or verify timestamps so old reports cannot be mistaken
for a successful new run. Then continue the dev.5 fate and mode checks using an
actual OPERA export with AOH, BioDeg or ReadyBiodeg. No EPA key is required.

The larger roadmap still includes the optional runtime LLM stage described in
PIPELINE.md. No runtime LLM or service deployment is added by this bug fix.

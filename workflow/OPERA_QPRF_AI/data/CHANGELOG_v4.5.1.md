Historical development record. This is not the current setup or acceptance status; see README.md and VALIDATION.md.

# OPERA QPRF Reporter v4.5.1

## Correction from v4.5.0

The five supplied v4.5.0 PDFs retained the previous scientific report but omitted
the new annotation content, even the no-evidence fallback. New String Manipulation
nodes inherited a missing-cell policy that can return a Missing cell before any
toEmpty or conditional fallback runs. Optional source/citation/license fields and
unmatched joins can therefore suppress whole evidence and provenance fragments.

This patch enables null handling for the guarded native expressions in the new
annotation branch. It changes 20 settings flags, without changing expressions in
that branch, workflow connections, cache controls, transport behavior, predictions,
indices, molecular calculations or the 14 bundled QMRFs.

A separate small report-attachment fallback ensures Online mode displays an
explicit unavailable-summary message if an annotation packet cannot be attached.
Offline empty output and valid annotation output retain their prior behavior.
No nodes, captures or network requests are added by this patch.

## Test this version

Import the KNWF separately, use the same input CSV and select Online + Reuse.
Existing valid property and annotation responses can be reused; missing/expired
records are retrieved normally. No cache deletion is needed for this setting fix.
This avoids repeating the old property GET solely to test formatting.

Section 6 should now contain Source-qualified target annotations, with either
source passages, a qualified missing/failed-lookup outcome, or an explicit
attachment-unavailable message. Section 8 should show available annotation
sources/request outcomes. The corrected native output still needs review.

## Validation

41 settings-driven reference cases explicitly model the native Missing-cell
precheck before evaluating the actual saved Java-backed expressions. These include
27 node cases from real aspirin annotations, absent optional fields and source
metadata, no-match/failure cases and offline output. Nineteen cases that silently
returned Missing under the old flags now evaluate; no silent Missing remains in
that fixture set. Independent XML checks confirm the bounded changes.

These are authoring/reference tests, not execution in KNIME. The previous PDF
layout cannot validate pagination of text that was absent. Native execution,
annotation content and pagination must be confirmed in the user's installation.

## Feature scope retained

The workflow remains native/community KNIME 5.4, without Python/R/script nodes
or an LLM dependency. Online retrieves target-only PubChem source annotations;
offline uses exported and bundled evidence with the new branch inactive. All 14
QMRF-covered models retain their interpretation maps. Source annotations are
supporting context, not automatic validation; CATMoS LD50 remains in mg/kg.

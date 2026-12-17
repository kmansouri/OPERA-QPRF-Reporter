Historical development record. This is not the current setup or acceptance status; see README.md and VALIDATION.md.

# OPERA QPRF Reporter v4.5.3

## Evidence selection

The supplied v4.5.2 native reports confirmed actual annotation extraction: 40
displayed entries and a consistent 17-reference shared source catalogue. Source
order nevertheless allowed context entries to crowd out the most relevant
evidence. This version orders configured direct endpoint annotations before
context for models such as VP, BP, MP, LogP and WS.

CATMoS uses a balanced order: one mechanism-of-action and one metabolism entry
first when both are available, then up to three from each category, then up to
two physicochemical-context entries. Remaining slots are filled from the
available categories. The existing per-model maximum of ten complete entries is
retained, including the editable lower map limit. Source order is retained within
categories. This is a relevance selection policy, not a study-quality ranking.
Missing categories consume no slots and do not prevent the offline interpretation.

Whole closed entry blocks and exact entry/citation identifiers are preserved.
The shared source index still includes only citations selected for display in at
least one processed model. It is explicitly labelled as common to the chemical,
so a separate report can include sources cited by other models in that run.

## More concise and qualified presentation

Repeated retrieval timestamps and cache delivery labels are shown at the request
level rather than in each annotation and source entry. Citation IDs, providers,
source record identifiers and citation text remain. Long source-terms notes are
shown as a disclosed excerpt only when a usable full-terms link is available;
without such a link the note remains complete. The raw cache is not edited.

Singleton numeric arrays are presented as their contained number. This does not
convert units, round tiny values to zero or replace the original raw source JSON.
Dimensional numeric annotations without returned units are labelled explicitly;
units are never inferred. Extrapolation wording is classified as estimation.

Selected sublimation annotations trigger a thermal comparability note: numerical
agreement does not validate a normal boiling point. Selected dissociation-constant
entries receive a reminder to distinguish ionization equilibria, chemical form and
conditions. These qualifications use source content; there is no new structure or
salt analysis, molecular computation or LLM.

## Preserved functionality

Predictions, exported ranges, AD/confidence interpretation, nearest-neighbor
figures, GUI/CLI controls, cache schemas/policies/paths, HTTP transport and the
14 bundled QMRFs are unchanged. All 25 CSV assets are unchanged. Offline mode
keeps the complete annotation branch inactive. No HTTP request or native report
capture pass is added. One familiar native String Manipulation node performs the
bounded selection before the existing ten-entry cap. CATMoS LD50 remains mg/kg.

## Test

Import the KNWF as a separate workflow and run the same CSV with Online + Reuse.
No cache deletion or Refresh is required for this local processing change. Normal
retrieval still applies when a cache record is missing or expired.

Check that Section 6 displays direct VP evidence first and that available CATMoS
mechanism/metabolism passages receive space. Check the source-specific unit and
thermal notes, the shorter shared catalogue in Section 8, and native pagination.
Retain reports, timings and the annotation-cache CSV if a discrepancy remains.

## Validation status

Saved-expression reference tests cover category balancing and caps, whole-entry
and exact citation membership, all 14 model maps, numeric display and missing
units, source qualifiers, safe escaping/links, compact provenance and offline
empty output. Structural, schema, asset, factory and archive checks bound the
change. The native v4.5.2 report review is included separately.

This v4.5.3 build has not been executed in KNIME here. The reference checks do not
establish native rendering or runtime. Native separate and combined report output
still needs confirmation in the user's KNIME installation.

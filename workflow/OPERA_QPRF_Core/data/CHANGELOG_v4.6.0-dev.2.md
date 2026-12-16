Historical development record. This is not the current setup or acceptance status; see README.md and VALIDATION.md.

# OPERA QPRF Reporter v4.6.0-dev.2

This development candidate corrects two issues observed in the supplied native
v4.6.0-dev.1 caffeine reports.

## Corrections

1. Estimated/computed basis is distinct from explicit model origin. The source
   vapor-pressure annotation '9.0X10-7 mm Hg at 25 °C /Extrapolated/' is displayed
   as estimated/computed with origin unestablished. Extrapolation or calculation
   alone does not establish a QSAR model, OPERA derivation or computational origin.
   Explicit value-level QSAR/model-origin cues retain the corresponding flags;
   OPERA-linked experimental/reference datasets remain qualified for possible
   training overlap rather than being automatically labelled predicted.
2. Publication grouping no longer determines annotation priority. A temporary
   fixed-width row ordinal is captured before the publication-count join, and a
   native ascending Sorter restores the order entering qualification. The helper
   is dropped before the unchanged 53-column public observation schema. DOI/PMID
   availability is not a study-quality rank. Distinct observations remain intact.

The Sorter is one newly used factory from the existing KNIME Base extension,
not an additional extension or scripting runtime. Its historical saved-setting
schema is verified against official KNIME source and included as provenance.

## Preserved behavior

The EPA adapter and its credentials, disabled-by-default setting, fresh-only
acquisition and absence of a persistent CTX cache are unchanged. PubChem lookup
and cache behavior, GUI, root variables, OPERA scientific calculations, QMRFs,
figures, endpoint maps, selection/cap algorithms and audit CSV filenames remain
unchanged. See CTX_SETUP.md for enabling EPA with a local named credential.

## Path warning in the supplied screenshot

The existing HTML/PDF path-variable restorers have blank configuration defaults;
they publish actual output paths during execution. This is consistent with a
transient 'Output path must not be blank' configuration warning. The five newly
generated PDFs show that their final PDF destinations resolved. The exact message
producer was not identified, so a red writer node or missing expected output
must still be investigated. No path validation is suppressed in this update.

## Validation and next run

Saved-expression, actual VP regression, negation, source-fidelity, publication
grouping/order and legacy rendering/selection checks pass, with an independent
read-only review. Native KNIME execution, native Sorter behavior and pagination
still need confirmation. No authenticated EPA call was made here.

Run the same five models with separate reports, Online + Reuse and EPA disabled.
Check the VP estimate label and CATMoS annotation ordering. Retain the PDFs,
timing CSV, <input-stem>_QPRF_observations.csv and
<input-stem>_QPRF_evidence_requests.csv. The latter two CSVs were not included in
the supplied native dev.1 output, so their current contents remain unverified.
Training overlap remains unknown without a version-matched reference dataset.

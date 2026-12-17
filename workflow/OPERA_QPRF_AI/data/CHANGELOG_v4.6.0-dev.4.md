Historical development record. This is not the current setup or acceptance status; see README.md and VALIDATION.md.

# OPERA QPRF Reporter v4.6.0-dev.4

This development candidate continues the structured-observation/provenance/EPA
properties milestone. The supplied native dev.3 caffeine run passed the CSV,
identifier, pressure-literal and PDF-preservation checks. Authenticated EPA
retrieval remains pending local credential setup and native acceptance.

## Changes

EPA request outcomes now distinguish all accepted, partly accepted and all
rejected records. The existing request-status field includes returned, accepted
and rejected counts; the public request schema remains 13 fields. A validation
incomplete outcome prevents traversal/count disagreement from being presented
as complete validation. Counts describe technical record eligibility, not
study quality, independence or verified measurements.

A new `<input-stem>_QPRF_rejected_evidence.csv` retains rejected EPA records,
identity context and a deterministic first rejection reason. Its 19-field header
is documented in REJECTED_EVIDENCE_SCHEMA_v1.json. When the individual typed
record is unavailable, its diagnostic JSON field retains the full response and
the reason explicitly identifies this fallback. Accepted observations retain
their original fields; rejected records are not model evidence. Online with EPA
disabled produces an empty diagnostic table with headers. Offline bypasses all
three evidence writers, as it bypasses all evidence acquisition and cache access.

Each authenticated GET now passes through the same native body-to-String
normalization used by the existing PubChem transport before JSON parsing and
string-based status checks. The original dynamic response column is replaced
in place. Credential bindings, routes, HTTPS validation, no-redirect settings,
error-text suppression and fresh-only EPA acquisition remain unchanged.

## Preserved behavior

The observation schema remains 53 fields and the request schema 13 fields.
Original accepted values, units, conditions and citations are preserved.
PubChem/cache behavior, GUI, root variables, OPERA calculations, QMRFs, figures,
endpoint selection/caps, source qualification and ordering remain unchanged.
All additions use existing native factories; no scripting runtime or additional
extension is introduced. The three audit writers must finish before evidence
formatting proceeds. Existing CSV quoting remains ALWAYS.

## Verification limits

Saved-setting, reference-expression, source-fidelity and independent bounded
reviews pass. This candidate has not run in native KNIME, and no real EPA key
or authenticated call was used. Reference methods and historical public EPA
recordings do not establish live service acceptance, credential execution or
native GroupBy/Joiner/Sorter behavior. EPA's repository now lists Chemical API
v1.2.0; its exact tagged source was not retrievable during this check. Obtainable
official declarations align with the adapter, but exact v1.2.0/live compatibility
is not claimed. The endpoint returns experimental-data records; this does not
establish that every record is measured or independent.

Official references checked:
- EPA authentication: https://www.epa.gov/comptox-tools/computational-toxicology-and-exposure-apis-about
- API releases: https://github.com/USEPA/ccte-api-chemical/releases
- Native body replacement: see NATIVE_REST_BODY_NORMALIZATION_PROOF.json for
  official KNIME source URLs and saved-setting semantics. This is source/settings
  evidence, not a check of the installed KNIME 5.4 binaries.

Malformed whole responses and HTTP failures remain request-level outcomes;
they do not produce invented record-level rejected observations.

The baseline native timing sample was mixed: qualification was faster, while
some capture/cache work was slower. Node timings are not whole-workflow elapsed
time. Minor existing PDF page continuations and the unconfirmed recurring
output-path warning are not corrected in this candidate. Training overlap
remains unknown without a version-matched reference dataset. Assays, neighbor
enrichment and PubMed/AOP remain subsequent milestones.

See CTX_SETUP.md and NEXT_ACCEPTANCE.md for the remaining native checks.

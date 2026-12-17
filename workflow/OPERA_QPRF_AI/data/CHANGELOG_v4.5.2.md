Historical development record. This is not the current setup or acceptance status; see README.md and VALIDATION.md.

# OPERA QPRF Reporter v4.5.2

## Correction from v4.5.1

The five supplied v4.5.1 reports display annotation availability and source-request
provenance. Reuse reads accepted cached responses without new HTTP work. However,
all five reports still show no matching annotation, with no actual source passage
or citation ID. Existing predictions, AD/confidence interpretation, neighbor
figures and earlier scientific text remain unchanged in those reports.

The annotation parser requested nested JSON objects as String values and then
tried to parse those strings as JSON again. Official KNIME JSON Path source uses
Java object.toString() for String output. With the default ordered JSON provider,
an object can become Java map notation rather than valid JSON. Scalar Record/CID
validation can succeed while the nested annotations disappear in fail-soft
conversion. Earlier fixtures incorrectly assumed JSON serialization at this
boundary; the tests now cover that distinction.

This correction keeps Section, Information and Reference objects as native Json
cells through extraction and Ungroup. Downstream JSON Path nodes consume those
cells directly. Raw values and citations use the established native String
Manipulation conversion pattern already present in the cache branch. Typed
helpers are removed before native Expression nodes. A column-contract audit also
checks that the evidence heading survives projection for endpoint matching.

Empty Number arrays and JSON null are treated as absent evidence; a genuine zero
is retained. Empty citation arrays allow source-metadata fallback. Full source
Information and Value objects remain available as raw JSON text.

## Test this version

Import this KNWF as a separate workflow. Use the same input CSV and Online + Reuse.
The request URLs, cache schema and filenames are unchanged; existing valid raw
annotation responses can be re-parsed. No cache deletion or forced refresh is
needed solely for this parser correction. Missing or expired cache entries may
still use the normal HTTP path.

In Section 6, check for actual endpoint-relevant source passages, their stated
basis/limitations and citation IDs. In Section 8, check the corresponding source
attribution and original retrieval provenance. Availability headings and accepted
request statuses alone do not establish successful evidence extraction. A
qualified no-match/failure fallback remains appropriate when a request really
contains no relevant evidence.

Review the native PDF pagination once factual passages appear. If all five models
still show only no-match text, retain the run's annotation cache CSV and KNIME log
for diagnosis rather than repeatedly refreshing the same source.

## Preserved scope and performance

The input component, GUI/CLI variables, cache controls and cache persistence logic
are unchanged. Only the annotation parser metanode changes: 27 nodes replace 22,
giving 717 native/community nodes across 33 graphs. No HTTP requests, molecular
calculations, neighbor lookups, LLM dependency or report capture passes are added.
The new parser branch remains inactive offline. The 14 QMRFs and all 25 CSV assets
are byte-identical to v4.5.1. CATMoS LD50 remains linear mg/kg.

## Validation and limits

Settings-driven reference tests include a real PubChem aspirin response with 57
evidence rows and 15 references; cached/live delivery, source-local references,
missing fields, malformed/identity-mismatched records, numerical zero, empty/null
numbers, raw JSON/citation fidelity and adversarial characters are covered.
Saved Java-backed raw conversion expressions are compiled in an authoring fixture.
Independent static type-flow checks verify primitive-only Expression inputs and
unchanged output contracts. Graph, namespace, factory, asset and archive checks
complete the bounded-change review.

These checks are not a native KNIME 5.4 execution. Official current source supports
the identified failure mode, but the exact installed 5.4 binary was not available.
The known native cache conversion pattern is reused rather than introducing an
unverified new factory. Actual annotation display and pagination still require
confirmation in the user's KNIME installation. This is a maintainer test build,
not a declaration that the new online evidence feature is release-validated.

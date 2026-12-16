Historical development record. This is not the current setup or acceptance status; see README.md and VALIDATION.md.

# OPERA QPRF Reporter v4.4.0

KNIME Analytics Platform 5.4 workflow, using native/community nodes without
Python, R, Java Snippet, JavaScript Snippet or external script nodes. The only
required input remains the OPERA prediction CSV. No LLM/API key is required.

## Corrections in this version

- The auxiliary LogP comparison parses both exported band endpoints directly
  from q_range_raw through the same native numeric parser used for reference
  XLogP. It no longer relies on separately derived legacy bound columns.
- When a reference and a band endpoint coincide at the report's two-decimal
  precision, the text explicitly identifies a displayed-boundary result. It
  does not call a genuinely near-outside unrounded value inside.
- Removes repeated positive hydrogen-bond-count text and the extra LogP-sign
  explanation. Keeps the useful both-zero-count qualification, all 14 endpoint
  limits, source links, property values and chemical-form qualifications.
- Adds Resolved online cache policy to the online identity/provenance table.
  This is the normalized parameter received by report construction. Accepted
  cached delivery with Refresh/Bypass triggers a visible reset/rerun warning.
- Uses the regular version number 4.4.0. Future optional LLM work is a subsequent
  feature increment; it does not require retaining a dev suffix indefinitely.

## Refresh, reuse and the last supplied run

A successful Refresh retrieves requested records live and marks accepted
responses Fresh PubChem retrieval with the new retrieval time. It may read the
prior cache for preservation, but does not serve that old record as the current
Refresh response. A failed attempt is reported as unavailable, while an older
accepted disk record can be retained for a later Reuse run.

The prior supplied PDFs showed Cached PubChem record with November23 dates.
They therefore do not demonstrate successful Refresh, even though Refresh was
selected in the GUI. The supplied timing export does not contain the selected
policy value. A static audit found no definite Refresh wiring defect.

The new policy row makes the report-time parameter visible beside record
delivery and original retrieval date. A parameter row alone cannot establish
which policy a previously executed lookup used. If options change, apply the
override using Change, reset the input component and downstream lookup/report
nodes, then execute. This instruction is diagnostic; it is not an assumption
about how the previous run was configured.

## Use and preserved behavior

Import this KNWF separately and use the normal Input and options component.
Offline still generates the full report from supplied/bundled evidence. Online
adds accepted reference-property context for all 14 QMRF-covered models; cached
records retain their original retrieval dates. These are calculated reference
properties, not newly retrieved experimental endpoint measurements.

The workflow graph, GUI controls, cache engine, output writers, structure
figures, model outputs, AD/confidence interpretation and all 14 QMRFs are retained.
No nodes, capture passes, HTTP requests, molecular calculations or extensions
are added. CATMoS LD50 remains in mg/kg.

## Validation

309 actual-expression/Java reference fixtures and 56 separate/combined Section6
fixtures passed. Independent graph/schema/precision/provenance checks passed.
The earlier successful GUI PDFs are the native baseline. This corrected build
has not been run natively here; no new PDF pagination, timing, complete batch
acceptance or resolution of the earlier Refresh selection discrepancy is claimed.
See VALIDATION_SUMMARY.json and MAINTAINER_VALIDATION_v4.4.0-dev.11.json.

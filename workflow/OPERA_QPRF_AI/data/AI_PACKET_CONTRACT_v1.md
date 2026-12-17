# AI evidence packet v1: development contract

Preparation is local, account-free and separate from inference. This contract
is shared by planned KNIME and OPERA entry points. Its current consumer is an
inspectable CSV export; no cloud/local LLM transport has been implemented.

## CSV and chemical envelope

One row per original `source_row` + `MoleculeID`, with `ai_packet_status`,
`ai_packet_sha256`, and `ai_packet_json`. Grouping deliberately excludes report
layout and per-endpoint PDF grouping. Original row identity prevents duplicate
MoleculeID labels from collapsing different input records.

The JSON envelope has schema `qprf.ai.packet.v1`, status `prepared` or `blocked`,
a hash and a payload. The prepared payload contains original row identity,
model records, one shared observation collection, and explicit interpretation
constraints. `preparation_only=true` does not mean that scientific review or
LLM validation has occurred. It only means packet assembly passed its bounds.

The hash covers the exact UTF-8 bytes of the serialized `payload` object before
it is inserted into the envelope. It excludes the envelope's hash field. It is
not an RFC 8785 canonical-JSON hash. Serialization has deterministic native
ordering; reformatting the JSON changes the hash. A future LLM cache must also
include prompt/schema, provider/model/revision and generation settings.

## Endpoint facts

Each model record uses `qprf.ai.endpoint.v1`, its own payload hash, facts and
references to allowed source `evidence_ids`. Facts retain the original column
name, a raw string or null, a content-based fact ID, and presence status.
Original strings, whitespace, numerical formatting, bounds and missing tokens
are preserved. Null, empty, blank and literal missing-marker strings remain
distinguishable. Existing upstream normalizations cannot be reversed by this
export. The original CSV and parsed raw-row audit remain the primary records.

Raw `q_*_raw` values and supplied neighbor figure fields are exported without
numeric recalculation. Metadata supplies the endpoint definition, unit and
transformation. Existing local diagnostic fields are explicitly listed as
derived diagnostics in the field inventory; serializing them as strings does
not make them measurements or original CSV cells. Model HTML context remains
curated context, not new chemical-specific experimental evidence.

Fact IDs use SHA-256 with length-framed source row, endpoint, field and value
parts. They are record-scoped, not globally authenticated chemical identifiers.
Their exact algorithm and serializer fixture tests accompany the development
source. Endpoint payload hashes exclude attached evidence IDs; the complete
chemical payload hash covers the attachment and shared source records.

## Qualified source records

Each shared observation preserves all 53 existing structured observation fields
in `raw_fields`, plus `evidence_id` and record-local `source_id`. These retain
measured/estimated/unclear status, model lineage, units, source wording,
references and license links, literal condition mentions, DOI/PMID candidates,
duplicate-publication qualifications, unknown independence and training overlap.
Candidates and condition mentions are not independently verified or matched
experimental conditions. Existing relevance rules determine endpoint membership.

Records are taken before the report's displayed-entry cap. Exact whole records
are deduplicated and sorted; records with different preserved metadata remain
distinct even when they share a content/source ID. No source ID, evidence ID or
record count establishes independent studies or independent corroboration.
OPERA-derived entries retain their lineage. Offline or missing source evidence
gives `[]`; preparation does not trigger an extra retrieval pass.

Source/evidence IDs are unchanged by delivery timestamp/cache changes, while the
complete packet hash includes the retained delivery metadata. Refreshing source
records can therefore invalidate a packet cache even with unchanged wording.

## Bounds and failure behavior

Endpoint envelopes are capped at 256 KiB and chemical envelopes at 1 MiB of
UTF-8 JSON. A larger record is blocked with a reason and null payload/hash;
neither raw content nor record counts are silently truncated to make it fit.
These are conservative preparation limits, not selected model context windows.
Source grouping retains full observations before the final bound check and can
use more memory than the final limit. Large-source memory behavior needs native
testing; no bounded-memory streaming claim is made for this development branch.

No API key, credential placeholder value, API response, LLM output or local-model
download belongs to this packet. Source annotations are untrusted data. Protected
predictions, units, source qualifiers and missingness must remain authoritative
when an LLM transport/response validator is added later.

## Export completion in development revision 2

The requested preparation export rejoins the main report execution path.
Prepare retains the original report rows but waits for CSV writer completion;
off takes the original-data bypass. The writer is no longer a dangling sink
inside the canonical metanode. An export I/O failure is surfaced in prepare
mode instead of a successful run being reported without the requested file.

## Field-aware presence in development revision 4

Null, empty and blank are recorded for every field. Missing-marker tokens
are interpreted only for exported q_*_raw values, figure observation/reference/
SMILES/CAS fields and selected numeric/Boolean neighbor diagnostics. Other
nonblank metadata and identifier strings are provided text. In particular,
transformation=none means no response transformation and is not missing.
Provided does not establish measurement quality, identity authentication or
scientific verification. Raw strings and fact IDs remain unchanged.

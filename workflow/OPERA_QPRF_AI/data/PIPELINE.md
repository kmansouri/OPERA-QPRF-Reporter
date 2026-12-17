# Full reporter and optional LLM roadmap

The original broader design is preserved: (1) complete deterministic reporting,
(2) optional source-qualified evidence and endpoint-specific interpretation,
(3) optional runtime LLM synthesis, with validation/cache/fallback, and
(4) final native acceptance and OPERA integration. EPA API retrieval is removed.

## Three modes

- Offline: complete deterministic report; no network or runtime LLM.
- Online evidence: accepted evidence plus deterministic cited interpretation.
- Online evidence plus optional LLM: bounded source-grounded narrative synthesis.

Current reports use bundled scientific rationale and optional PubChem evidence.
Bundled prose authored with LLM assistance is not a runtime LLM call. The live
LLM transport, response validation, synthesis cache and deployment remain planned.

Build the next evidence packet from immutable OPERA facts, target/neighbor and
material-form correspondence, documented salt/model policy, QMRF/descriptor
rationale, accepted source IDs/excerpts, deterministic findings and explicit
missing information. Keep distinct source rows and material forms distinct.
Additional assays, neighbor evidence and PubMed/AOP links can expand this packet
incrementally; a first optional LLM integration need not wait for every source.

The planned LLM request is bounded to one per original source-chemical row for
all selected endpoints and relevant existing neighbors, not one per report or
section. Return structured narrative referring to allowed fact/evidence IDs.
Validate schema, identity, endpoints, references, numeric placeholders/units,
markup and length; render citations from known records and escape accepted text.
These checks cannot prove semantic or mechanistic correctness. Every failure
retains the complete deterministic report with explicit status.

Cache synthesis by the full fact/evidence content, material/form policy, source
hashes, reporter/prompt/schema/model versions and generation parameters. Preserve
raw response provenance and deadlines; no automatic multi-call repair loops.
Merge accepted narrative into shared canonical content before a single HTML/PDF
rendering sequence. No model calls inside views or writers.

The earlier deployment proposal preferred an approved KNIME/MoVIZ gateway that
keeps provider credentials server-side. No public gateway, provider/model choice
or live deployment is claimed. Native KNIME 5.4 POST/JSON/credential configuration
must be verified before implementation. Ordinary reporting stays independently
usable without user registration or a model-service key.

Immediate acceptance remains the dev.6 missing-column correction, followed by
the new PubChem fate sections and Offline/Online separate/combined checks.
Future source additions must demonstrate useful coverage and suitable access.
OPERA launch, paths, defaults, process status, source/fact fidelity and native
regressions remain release checks. Editable DOCX is a later optional output.

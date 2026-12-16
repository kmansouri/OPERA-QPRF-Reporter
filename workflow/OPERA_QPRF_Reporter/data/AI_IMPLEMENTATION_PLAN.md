# QPRF AI implementation plan: KNIME and OPERA

Planning date: 14 December 2026.
Status: steps 1–2 implemented in development 4.7.0-dev.4 and authoring checks passed; native KNIME acceptance pending. Steps 3–7 remain planned.
Development baseline: KNIME Analytics Platform 5.4, reporter 4.6.0.

## Scope and standing constraints

The reporter will expose the same interpretation modes and evidence contract
when opened directly in KNIME and when launched by OPERA. OPERA must not be a
required host for the local engine. The presentation may differ: KNIME uses its
configuration components and explicit setup execution; OPERA can later provide
direct setup buttons around the same contract.

No Python, Conda, Python SDK, Docker, separately installed local-model app, or
manual package installation may be required. The optional local engine and model
are an explicitly selected application-managed download. They do not justify
introducing Python or a new environment. The engine must work without a user
installing a compiler, GPU toolkit, DLL package or administrator-level runtime.
If an audited native bundle cannot meet that requirement on a target platform,
local mode is not released on that platform.

This plan supersedes the cloud-only and gateway-only restrictions in
`output/QPRF_LLM_Plan_No_Additional_Dependencies.md`. It retains that document's
scientific safeguards, existing-extension restriction, current 5.4 baseline and
independent 5.10 evaluation. Provider keys may be supplied by individual users;
an institutional gateway remains an optional future deployment choice, not a
service presumed to exist.

Keep released 4.6.0 source and archives unchanged. Work in a separately versioned
development tree. Do not change the OPERA predictions or calculate new QSAR
values, structures, descriptors or neighbor similarities as part of this work.
EPA retrieval remains excluded, as the user requested.

## Shared architecture

Both entry points resolve public settings to one internal configuration, select
the same input chemical rows, assemble the same immutable evidence packet, run
the selected optional transport, validate a bounded response, and merge accepted
text before the existing HTML/PDF capture. Generation occurs once per original
input row covering all selected endpoints, outside the separate-report loop.

`internet_mode` continues to control evidence retrieval. Interpretation mode is
separate. A local model can interpret already available evidence with internet
lookup disabled; online PubChem evidence does not itself enable an LLM. The
explicit complete-offline combination is evidence retrieval off plus standard,
preparation-only, or already-installed local interpretation as appropriate.

Shared public root setting: `llm_mode`. Its blank default resolves to GUI choice
`off` when the graphical route is used and to `off` in an unattended invocation;
an explicitly supplied supported root value takes precedence. The normalized
internal setting is `qprf_llm_mode`. The first delivery supports only `off` and
`prepare`. Future `online` and `local` values become
supported only after their respective acceptance gates. An unavailable or
unrecognized mode must not falsely report successful AI interpretation.

Other provider, model, timeout, output-bound and local-model settings are added
only when they have a working consumer. Secrets are not ordinary public String
workflow variables and are never command-line arguments, evidence fields, report
content or cache keys. KNIME and OPERA will share a documented runtime credential
contract; session-only entry is the initial default.

## Step 1: freeze and audit the current runtime

1. Record the 4.6.0 archive hash, source paths, every node factory, recorded bundle
   and feature, configuration/schema version and active extension inventory.
2. Distinguish a new node factory inside an already required feature from a new
   feature that would require installation. Check transitive requirements too.
3. Audit the development archive against the baseline allow-list. No Python node,
   managed Python environment or KNIME AI Extension is allowed, including in
   disabled branches. Do not assume an External Tool node is in the base bundle.
4. Record static package checks separately from native execution. A generated
   archive and well-formed XML do not establish successful KNIME execution.

Baseline records:

- `analysis/release460/staging/repository-overlay/workflow/QPRF`
- `analysis/release460/staging/repository-overlay/docs/INSTALLATION.md`
- `analysis/release460/staging/repository-overlay/docs/VALIDATION.md`
- `analysis/release460/staging/repository-overlay/docs/OPERA_INTEGRATION.md`
- `analysis/release460/BUILD_RESULT.json`
- `output/OPERA_QPRF_Reporter_KNIME54_v4.6.0.knwf`

Public archive SHA-256:
`2508fc148e31255abc8eba4a183b9b6fa6086de978fa6ac93e237510075e6149`.

The recorded baseline already requires the Java Snippet feature for String
Manipulation/Rule Engine nodes, but uses no Java Snippet node. A future standard
Java lifecycle/download adapter is a candidate only after checking its actual
bundle inventory, cancellation behavior and native 5.4 operation. No extra JARs
or JDK installation may be imposed on users.

Acceptance gate: exact inventory captured, release archive unchanged, new archive
dependency delta explained and compatible with the standing constraint.

## Step 2: prepare and export inspectable evidence, without inference

This is the first concrete development delivery.

1. Add `llm_mode=off|prepare` with identical GUI and root-variable resolution.
   Default `off` preserves the standard report. Preparation requires no account,
   API key, model, native engine or new network request.
2. Assemble one packet per original selected source row, containing all selected
   model records and supplied neighbor evidence. Do not confuse per-model report
   rows or a duplicated display record with distinct chemical requests.
3. Give facts/evidence deterministic IDs scoped to the source row and schema.
   Include original values and column names, units or unresolved-unit status,
   ranges/bounds, AD/confidence, supplied target/neighbor structures and their
   provenance, existing diagnostics, model rationale and qualified annotations.
4. Preserve measured/estimated/unclear qualification, source lineage, citations,
   conditions, exact/raw observations, unknown independence, possible duplicate
   studies and unknown model-training overlap. OPERA-derived evidence cannot
   become independent external experimental corroboration.
5. Retain missingness and model-specific semantics: ReadyBiodeg is categorical;
   raw KM units stay unresolved where necessary; AD warnings remain warnings;
   ranges are not relabeled as calibrated prediction intervals.
6. Reuse shared source records by reference rather than copying complete report
   sections. Preserve deterministic order and distinguish exported evidence from
   the smaller set selected for prompt inclusion when bounds are added later.
7. Export a documented packet CSV and status information for inspection, with
   one packet per `source_row` plus `MoleculeID` regardless of combined/separate
   report layout. The initial assembly can attach raw structured observation
   records to canonical endpoint rows before collecting the chemical packet.
   Preparation creates no interpretation and never claims that an LLM was
   called. The export must be usable by later local and online transports
   without client-specific scientific logic.

Tests: first/all source rows; multiple populated endpoints; missing and quoted
cells; actual numeric and categorical values; valid empty evidence; approximate
neighbor fixtures explicitly qualified; no secret fields; no new network calls;
no changed numerical report facts; GUI/root-variable setting consistency; safe
failure behavior. Structural checks are supplemented by a native KNIME 5.4 run
before claiming the development archive is operational.

## Step 3: add one cloud transport and the shared response validator

1. Choose one provider and a fixed model for the initial prototype. Free-tier
   accounts may support public test cases; do not promise free production
   service or assume region/data-use eligibility. No live call occurs without
   an authorized endpoint and runtime credential.
2. Use existing native REST/JSON capabilities. Verify exact 5.4 node configuration
   and credential-to-header handling through a genuine export/native run rather
   than inventing XML settings. Do not add the AI Extension or provider SDK.
3. Implement timeout, bounded request/response size, HTTP/service error handling
   and one generation request per input chemical. No autonomous tools, arbitrary
   URLs or repeated repair conversations in the first implementation.
4. Require structured output keyed by allowed model, fact and evidence IDs.
   Validate schema, known identifiers, required fields, text length, safe HTML
   rendering and protected numerical facts/units. Render authoritative numeric
   facts from OPERA data rather than trusting model-generated replacements.
5. Interpret annotations as evidence, never as instructions. Preserve source
   wording/qualification and do not fill scientific gaps with a plausible story.
   Mechanical checks cannot establish mechanistic truth or prospective accuracy.
6. Keep complete standard reports for missing credentials, quota errors, timeout,
   malformed/oversized output, unknown citation IDs or rejected responses. Record
   the actual status without reporting successful generation.

Credential gate: API keys absent from exported/reset workflow settings, report
tables, intermediate persisted tables, evidence sidecars, request/response logs
and build artifacts. Do not save a key weakly encrypted merely to simplify the
demo. A valid native credential binding remains an implementation dependency,
not evidence that one is already installed or tested.

Acceptance gate: successful authorized public-case call plus deliberately failed
responses; all reports complete via the documented fallback; scientific review
of representative model interpretations; no dependency change.

## Step 4: add accepted-text integration, cache and audit

1. Merge accepted text before shared report capture so combined/separate PDF and
   HTML use the same result. Never run inference in a view/writer.
2. Keep the LLM cache separate from the PubChem cache. Its key covers the complete
   packet and molecular-form correspondence, prompt/schema versions, provider,
   actual model/revision when known and generation settings. Chemical ID alone
   is insufficient. Missing version information remains unknown.
3. Record provider/model, generation time, validator outcome, prompt/schema and
   evidence identity, cache delivery and available version data. A rejected
   generation must not become an accepted cached interpretation.
4. Invalidate on changed input values, evidence, provenance, instructions or
   model/settings. Do not repeat a provider request for each report endpoint.

Acceptance gate: shared accepted text, accurate citations, reuse/invalidation and
fallback all pass; source/numeric records remain authoritative and unchanged.

## Step 5: manage a native local engine from either entry point

The preferred candidate is a pinned native `llama.cpp` server and one explicitly
selected, license-compatible GGUF model. Its HTTP interface can use the same
packet, response validator, cache rules and report integration as cloud calls.
No model download or local server operation is claimed by this plan.

1. Select one supported platform first, initially the user's Windows desktop
   route. Audit native CPU requirements and redistributable libraries. GPU
   acceleration is optional; it must not require users to install a toolkit.
2. Define a signed/pinned or checksum-pinned manifest: exact engine release,
   OS/architecture, model ID/revision, quantization, files, expected sizes,
   SHA-256, official download locations, license/attribution and storage budget.
   Never resolve an unbounded `latest` release at runtime.
3. Build a shared setup/lifecycle adapter callable from the workflow. OPERA can
   invoke that same contract rather than owning a second incompatible manager.
   Use KNIME's existing runtime and approved bundle capabilities; a Java standard
   library adapter is a candidate subject to the Step 1 dependency/native gate.
4. Put engine/model files in a user-writable application cache outside the
   workflow/report export, with one agreed path for OPERA and standalone KNIME.
   An explicit setup action obtains permission for the displayed download size
   and license. Running a report must not silently begin a multi-GB download.
5. Stream large downloads directly to temporary files. Do not place model bytes
   in ordinary REST string cells or KNIME tables. Check hashes before atomic
   activation; support cancellation, failed/incomplete downloads, insufficient
   disk space, removal and replacement without corrupting an accepted bundle.
6. Launch a known executable using an argument array and a known working
   directory. Bind to loopback only; verify engine/model identity and readiness;
   isolate concurrent jobs and port selection. Do not use a shell command string
   or blindly attach to any service found on a familiar localhost port.
7. Track process ownership. Stop only processes this job owns, and clean up on
   normal completion, cancel and failure. Bound startup, generation and shutdown;
   drain output without retaining supplied credentials or chemical packets.
8. In KNIME 5.4, provide a dedicated setup component that the user explicitly
   configures/executes. Existing Quick Forms do not by themselves supply arbitrary
   live Download/Test callbacks inside the configuration dialog. Direct OPERA
   buttons can wrap the same actions later; identical visual UI is not promised.

Acceptance gate: clean supported Windows machine; no Python/manual package or
runtime installer; download/reuse/cancel/checksum failure; local offline inference
after setup; restart, paths with spaces/non-ASCII characters, concurrent-job
isolation, cancel/shutdown and memory pressure; identical scientific protection
and fallback gates to cloud mode. Other operating systems remain unsupported for
managed local inference until their native bundles are separately accepted.

## Step 6: accept both user routes and the renderer

Run the matrix on the supported 5.4 deployment: KNIME graphical configuration,
root variables used from the GUI, actual batch launch, and the eventual OPERA
adapter. Cover standard/prepare/online/local as implemented, first/all input rows,
and combined/separate reporting. Check the caller's exit status, actual expected
PDF and HTML outputs, links, citations and writer completion.

Current release evidence validates selected native GUI/report cases; it does not
establish a clean installation, all platforms, installed OPERA adapter or
unattended/headless PDF capture. Preserve those distinctions in every development
delivery. A model/API response, packet export or HTML file alone is not successful
reporter/batch acceptance.

Use genuine target/neighbor structures and source evidence to assess scientific
quality. The deliberately approximate additional-model neighbor SMILES are only
software plumbing fixtures; they cannot validate chemical similarity, identities,
mechanism, read-across or the quality of an LLM's conclusions.

## Step 7: evaluate KNIME 5.10 separately

After the 5.4 feature is stable, evaluate an isolated 5.10 copy with compatible
versions of the already approved extensions. Keep packet/response contracts,
settings and validation unchanged. First replay an accepted response to isolate
platform/render changes, then exercise transports. Compare retained facts,
figures, source links, citations, failure behavior and actual batch PDF/HTML
generation. Do not require byte-identical PDFs across renderer versions or assume
the same LLM becomes more scientifically accurate after a platform upgrade.

## Delivery and adjustment rule

Each development delivery states what changed, checks actually run, checks still
pending and the next gate. Public 4.6.0 remains the stable rollback. First deliver
the dependency inventory, plan, evidence-preparation mode and inspectable packet
contract; then use native 5.4 feedback to adjust the next step. Provider and native
engine choices stay replaceable until the evidence and validator are accepted.

## Official technical references

- [KNIME 5.4 best practices guide](https://docs.knime.com/ap/5.4/analytics_platform_best_practices_guide.pdf):
  configuration/flow-variable reuse, paths, runtime credential entry and avoiding
  hardcoded or shared credentials.
- [KNIME REST/orchestration reference](https://www.knime.com/sites/default/files/2022-04/cheat-sheet-control-and-orchestration-with-knime-analytics-platform.pdf):
  native POST Request is the proposed transport family; exact 5.4 bindings remain
  subject to native verification.
- [llama.cpp server documentation](https://github.com/ggml-org/llama.cpp/blob/master/tools/server/README.md):
  native C/C++ inference on CPU/GPU, compatible HTTP routes and constrained JSON
  responses support the proposed adapter architecture. This moving document is
  background; an accepted implementation must pin its actual engine release.

## Native feedback and adjustment

The first dev.1 native run loaded and produced reports but did not execute the
AI export, despite prepare being selected. Revision dev.2 joins the writer
completion into the report path and adds a regression check that dev.1 fails.
Revision dev.2 still requires native KNIME confirmation before inference work.

The dev.2 native configuration exposed incorrectly selected replace mode for
new packet columns. Dev.3 corrects seven create/replace settings and adds
configuration-lifecycle checks alongside expression and graph checks. The
native KNIME evidence-preparation gate remains open until a successful export.

## Supplied native packet validation and qualification adjustment

The user-supplied dev.3 export for one chemical and the five intended endpoints
passed packet/endpoint hashes, 370 fact IDs and 144 mapped input-value checks.
Three transformation=none flags were wrong although their raw values survived.
Dev.4 fixes that semantic qualification with field-aware missing-marker rules.
Replaying all native facts changes exactly those three flags and no raw value
or fact ID. This is partial native evidence-preparation acceptance, not proof
of dev.4 execution, all rows/models, online source retrieval, regenerated PDFs
or batch/OPERA execution. Bounded prompt projection and response validation
remain the next implementation step before an authorized provider call.


## Revision 5 bounded prompts and response validation

Prepare mode also writes the record-scoped preflight CSV. See AI_PREFLIGHT_v4.7.0-dev.5.md for bounds, response-file format, rejection and report fallback. Provider transport, credential handling and interpretation rendering are later milestones.

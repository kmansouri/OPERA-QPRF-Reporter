Historical development record. This is not the current setup or acceptance status; see README.md and VALIDATION.md.

# OPERA QPRF Reporter v4.4.0-dev.4

Development test build based on **published v4.3.16**. Keep that release as the stable baseline. This build is for incremental native KNIME 5.4 evaluation; it has not been published or established as a new stable release.

## Shared online retrieval

- Query and neighbor roles across models now use a shared retrieval path. The former neighbor network branch adapts the shared outcomes to its existing role-specific schema.
- Live requests are deduplicated by the **exact full normalized request URL**, with a versioned persistent cache schema. Different identifier URLs are not merged on the basis of CID, parent structure or presumed salt/material equivalence.
- Original request aliases and source-row/model/neighbor associations are restored after shared retrieval. Existing identity/JSON acceptance checks still process returned or cached payloads.

## Persistent accepted-response cache

- The default cache is `<input-stem>_QPRF_pubchem_cache_v1.csv`, beside the OPERA input CSV, with a default **30-day maximum reuse age**.
- Cache provenance distinguishes fresh delivery from cache reuse and retains the original retrieval date and source URL. A new report date does not make an old record newly retrieved.
- New persistence is restricted to accepted single-record live responses. Failed, missing or ambiguous outcomes do not become newly cached successful evidence.
- Add three optional root variables: `online_cache_policy` (String, `reuse`), `online_cache_file` (String, blank for the automatic path) and `online_cache_max_age_days` (Integer, `30`). The preferred input component remains unchanged.
- `reuse` fetches misses/expired/unusable records; `refresh` requests eligible URLs again and merges accepted updates; `bypass` retrieves without cache read/write. Cache and network I/O remain inside the online gate.
- Native Try/Catch scopes are designed to use an empty cache after read failure and retain lookup rows if persistence fails. Their import/configuration/execution behavior still requires KNIME 5.4 verification.

## Compact online report context

- Place accepted target molecular weight, computed XLogP, TPSA, hydrogen-bond counts, rotatable bonds/charge and delivery provenance in the existing identity table.
- Consolidate each neighbor rank's selected reference-property packet and target-reference differences in the existing neighbor evidence table. Keep all original raw neighbor rows and source-qualified audit context.
- Prefer accepted full-key correspondence when selecting a rank packet; retain qualified registry candidates/failure outcomes as appropriate. A reference mismatch does not receive an interpreted property comparison.
- Use **Retrieved reference structure context** so cached evidence is not called a new live lookup. Reference-property differences remain distinct from OPERA features, similarity distances, experimental residuals and validation evidence.
- Reuse the current native views and report captures; final native pagination still needs review.

## Preserved behavior and scope

Offline reporting continues to use the exported evidence and bundled documentation. The compact-report reference suite preserves offline generated HTML across all **14 bundled model families**. Original numerical and chemistry stages are not modified by shared retrieval. No new descriptor, fingerprint, similarity, salt-code or other chemistry calculation is introduced. The runtime workflow remains based on KNIME/community nodes without Python/R, Java Snippet or custom JavaScript script nodes.

This increment does **not** add an LLM, broad literature retrieval, new endpoint experimental studies, OPERA v3 controls or a deployed service. It does not update the QMRFs. Those later roadmap stages remain separate work.

## Validation status

Authoring checks include serialized shared topology, standard-node reference semantics and cache/report contract checks. The compact report suite compiles 12 actual String Manipulation expressions with Java stubs and passes 32 cases, including 14-model offline output parity, missing/failed/mismatched records and formatting cases. These tests do not execute KNIME or CEF and do not establish native performance or finished PDF layout.

**No native KNIME 5.4 execution has been performed for this development build.** No current KNIME runtime or compatible plugin installation was available. Newly referenced standard Try/Catch factories use default serialized settings, so native import, configuration, scope and failure behavior are explicit test boundaries. The development archive must be tested before a release decision.

Follow [TESTING.md](TESTING.md): import/offline baseline; first online `reuse`; repeat with a full eligible cache; refresh/expiry; bypass; malformed/unwritable cache and network failure; combined/multiple-row output; then CLI. Retain native PDF/HTML, screenshots/errors and timing evidence. Published v4.3.16's reports do not count as native testing of this new cache architecture.

## Known limitations

- Cache content is a plain-text CSV of request URLs, accepted raw source properties and retrieval metadata. It contains no API secrets, but identifiers/project activity can still be sensitive.
- Custom cache files are not safe for concurrent writers; use distinct files or sequential jobs.
- The default cache is per input stem. A renamed/moved input selects another automatic file; cross-input sharing needs an explicit custom path.
- Cached data remain source-qualified reference evidence, not independent validation of OPERA predictions or verification of the exact executed material/structure.
- Failure handling, native import, final PDF/HTML presentation, full elapsed performance and CLI execution remain to be established in the target installation.

## Native filter configuration correction

The supported-URL filter (node32 inside Cached HTTP retrieval) now includes matches to the nonempty regular expression `.+`. KNIME rejects the previous empty comparison pattern, preventing the online branch from configuring. This maintenance change leaves all graph connections, cache policies, prediction calculations, report content and input options unchanged.

## Live-response type boundary

GET can produce a JSON cell based on response content type. The cache CSV produces String cells. A native String Manipulation node now replaces the live `pc_response_body` with a declared String before the live/empty merge and cache selector. Existing JSON parsing, identity acceptance, report content, cache policies and the earlier nonempty-URL filter correction are retained. Native JSON-cell binding for this converter still requires KNIME 5.4 confirmation.

## Report presentation refinement

- Accepted PubChem references print a short canonical CID record URL. A separate exact-property-request link retains the complete original API URL; machine-readable source attributes are unchanged. Failed lookups retain their attempted API hyperlink and do not receive a CID record link.
- The neighbor overview keeps the existing observation/target-match status and displays MW, XLogP and TPSA with their differences in a shorter form. Full HBD/HBA, flexibility, charge, match qualification, original retrieval date and exact source links remain in the detailed neighbor packets/audit. Failed lookups have compact status/HTTP text. Missing comparisons remain unavailable.
- The shared caption defines Δproperty = neighbor reference - target reference and the property units. Detailed difference prose states the same direction.
- No workflow graph, input component, cache policy/schema/path, HTTP setting, identity acceptance, numerical diagnostic, structure figure or native capture changed. The prior filter and response-type corrections remain included.

This candidate changes presentation only. It does not add new scientific evidence or model coverage. No native dev.4 PDF rendering or timing is claimed.

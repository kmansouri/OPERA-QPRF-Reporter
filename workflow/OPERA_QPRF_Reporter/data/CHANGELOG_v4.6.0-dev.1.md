Historical development record. This is not the current setup or acceptance status; see README.md and VALIDATION.md.

# OPERA QPRF Reporter v4.6.0-dev.1

Development candidate for KNIME Analytics Platform 5.4. This milestone adds
structured target observations, conservative provenance checks and an optional
EPA CTX experimental-property adapter. Assay adapters, neighbor enrichment,
PubMed and AOP-Wiki retrieval remain later work.

## Added behavior

- A 26-field observation schema preserves original source text separately from
  provider-normalized values and units. Conditions are retained as source
  mentions or separately labelled EPA fields, never silently reconciled.
- Explicit DOI/PMID candidates identify shared publications across records.
  Matching publication identifiers do not establish duplicate experiments;
  distinct observations remain available and no independent-study count is made.
- Source wording is classified conservatively. OPERA-linked experimental/reference
  data are distinguished from explicitly model-derived evidence. Generic QSAR
  provider descriptions or prediction-paper titles do not prove a value predicted.
- Training-data overlap remains unknown without a version-matched reference.
  Missing metadata, method, identity or conditions never establish independence.
- Optional EPA lookup uses exact full InChIKey search, DTXSID detail confirmation,
  then the experimental-data route. Invalid identity, HTTP/authentication failure,
  malformed data, no records and disabled acquisition remain distinct outcomes.
- Full parsed experimental record fields, original literals and qualifiers are
  retained. This is not a byte-identical HTTP payload archive. The EPA route's
  membership alone does not establish measured or independent evidence.
- Online runs write <input-stem>_QPRF_observations.csv and
  <input-stem>_QPRF_evidence_requests.csv in the selected report output directory.
  They cover acquired records before the PDF's bounded model-specific selection.

The original 27 PubChem evidence columns are retained with 26 appended observation
columns. Existing endpoint selection/caps, OPERA predictions, exported ranges,
AD/confidence, nearest-neighbor calculations, figures and scientific libraries are
preserved. All 14 QMRFs, 25 pre-existing CSV assets and the existing GUI are byte
identical. The legacy basis/condition CSVs are not advertised as runtime controls:
the new rules are compiled into native settings and covered by saved-expression
fixtures. No Python/R/JavaSnippet runtime, LLM or new molecular calculation is added.

## EPA setup

EPA is disabled by default. Existing PubChem and offline use need no EPA key.
To enable the adapter locally:

1. Obtain your personal EPA CTX API key if needed. EPA's official instructions:
   https://www.epa.gov/comptox-tools/computational-toxicology-and-exposure-apis-about
2. In KNIME Explorer, right-click the imported workflow, open Workflow Credentials,
   and add the name EPA_CTX_API_KEY. Leave username blank and place the key in the
   password field. Do not put the key in a CSV, ordinary String variable, URL,
   report metadata or chat message.
3. Set the STRING workflow variable qprf_ctx_enabled to true and select Online.
   The native REST node binds x-api-key directly to the named credential password.
4. Run one chemical first. Inspect EPA request outcomes and source identity before
   using any returned property as evidence for the intended purpose.

Current base: https://comptox.epa.gov/ctx-api. The initial adapter requests the
experimental-data route only, not predicted-property records. Section 6 evidence
remains endpoint-specific; Section 8 retains the shared source catalogue for the
chemical. Unrelated returned properties remain in the structured audit CSV
without being reassigned to another endpoint.

EPA acquisition is fresh-only in this candidate. There is no persistent CTX cache;
PubChem Reuse/Refresh/Bypass behavior and files are unchanged. Online + Reuse does
not cache CTX requests. Offline bypasses all evidence HTTP and CSV writes.

## Validation and next run

Saved native Java expressions, native-Expression reference fixtures, official
historical EPA recordings, identity/failure cases, legacy selection/escaping,
schema carry-through, graph integrity, credential settings and preservation
checks passed. Historical examples are test inputs only and are not seeded into
the runtime. No live API key or authenticated EPA request was used here.

This candidate has NOT run in native KNIME 5.4. Credential resolution, actual
JSONPath provider behavior, authenticated service responses, report pagination,
CSV writing and performance still require a local native run. Local browser PDF
preview was unavailable. Reference fixtures do not establish native execution.

First run with EPA disabled using the same five models and Online + Reuse. Check
the two new CSVs and the existing scientific report values. Then configure the
credential and enable EPA for a single chemical. Retain the PDFs, timing CSV and
both evidence CSVs. Test Offline and combined output before extending acceptance.

Historical development record. This is not the current setup or acceptance status; see README.md and VALIDATION.md.

# QPRF Reporter v4.6.0-dev.3 — native output validation

Reviewed: 9 December 2026.

**Result: the targeted dev.3 corrections pass in the supplied native run.**
Scope is one chemical (caffeine, PubChem CID 2519), five separate reports,
Online mode, cached PubChem evidence, and EPA disabled. This is validation of
the supplied outputs; the reviewer did not execute KNIME or an authenticated EPA
request.

| Check | Native result |
| --- | --- |
| Build identification | All five PDFs identify 4.6.0-dev.3. |
| Observation CSV | Strict CSV parsing passes: 86 data records, exactly 53 fields each. Header names and physical order are unchanged. |
| Source preservation | All 2,322 original source cells (86 × 27) and record order match the previous quote-recovered native export exactly. |
| Intended corrections | Exactly 17 cells changed, confined to records 32, 37 and 50. Every other public cell matches the prior native export exactly. |
| Source representations | Original source text, numeric tokens, units, full source-string collections and raw JSON remain consistent. |
| Evidence qualification | The extrapolated VP annotation remains estimated/computed with origin unestablished. No new measurement, model-origin or independence claim is introduced. |
| Publication grouping | 11 records have accepted explicit identifiers, representing nine source-work keys. The three records sharing the JASMS publication remain distinct records. These counts are not independent-study counts. |
| Request CSV | Strict parsing passes: four data records × 13 fields. Every decoded value matches the preceding request export; quoting is corrected. |
| PDFs | BP 22 pages; MP 22; VP 23; LogP 22; CATMoS 24. Scientific text and annotation order are preserved. Full-text changes are limited to build/time metadata and intended DOI work labels. |
| Figures and layout | All ten scientific figure pages are pixel-identical to dev.2. Visual inspection found no new clipping or overlap. All 330 URI link annotations have valid structure and bounds; external destination reachability was not tested. |

## Corrected native records

Record numbers below exclude the CSV header.

| Record | Native result |
| --- | --- |
| 32 — Vapor Pressure | DOI `10.1016/j.jct.2008.07.002` is accepted. The pressure fragment retains `9.0X10-7 mm Hg` in full. |
| 37 — LogP | DOI `10.1021/jm801441s` and PMID `19256501` are accepted. |
| 50 — Caco2 Permeability | DOI `10.1021/ci049884m` is accepted without the publisher URL routing query. The observation remains assigned to its original endpoint. |

The new native observations CSV can be used in place of the earlier quote-only
recovery for this run. The original attachments and the earlier recovery have
not been modified. Four JSON whitespace differences in the authoring reference
replay are absent from the actual native comparison: those native cells are
exactly unchanged.

## Retrieval and performance limits

The request log records three PubChem cache deliveries: Experimental Properties,
Mechanism of Action, and Metabolism/Metabolites. Their original 24 November 2026
retrieval timestamps are retained. Stored HTTP 200 metadata does not establish
a new network request. EPA remains `ctx_disabled`; authentication, live EPA
identity resolution and property retrieval are not yet validated.

Timing CSV parsing passes: 822 records × nine fields. The four earlier expression
stalls did not recur: current reported work is 1,091/36/23/19 ms. Direct qualifier
node work fell from 1,191 to 357 ms; the two new identifier helpers took 3 ms
each, and observation/request writers took 7/4 ms. Other work increased:
Sections 1–4 capture nodes report 46.1 versus 14.4 seconds, and Sections 5–8
capture nodes 29.3 versus 6.3 seconds. Five PDF writes report 5.5 versus 4.8
seconds. Cache persistence and an Information JSONPath step were also slower.
These are reported node times, with nesting and repeated executions; they must
not be summed or treated as total workflow wall time. A uniform speed improvement
is not established by this run.

Minor existing paragraph/reference page continuations remain. The exact source
of the recurring output-path warning remains unconfirmed; successful files show
that their final destinations resolved, while the timing CSV has no error-state
information. Training overlap remains unknown; source identifiers are not proof
of independent experimental evidence. Offline and combined-report acceptance
checks remain outstanding. Assays, neighbor enrichment and PubMed/AOP remain
later milestones.

## Next integration check

Keep the current workflow version. Configure the local named workflow credential
`EPA_CTX_API_KEY` with the key in its password field, set the **String** workflow
variable `qprf_ctx_enabled` to `true`, and retain Online mode. Use the bundled
`data/CTX_SETUP.md` instructions. Run one chemical and retain both evidence CSVs,
the PDFs and timings. Check live EPA status and chemical identity before treating
returned properties as evidence. Keep the API key local. After that passes,
complete the Offline and combined-report checks before broader acceptance.

## Reviewed attachments

- PDFs: BP (internal validation evidence; not redistributed), MP (internal validation evidence; not redistributed), VP (internal validation evidence; not redistributed), LogP (internal validation evidence; not redistributed), CATMoS (internal validation evidence; not redistributed).
- Observations CSV (internal validation evidence; not redistributed).
- Request CSV (internal validation evidence; not redistributed).
- Timings CSV (internal validation evidence; not redistributed).

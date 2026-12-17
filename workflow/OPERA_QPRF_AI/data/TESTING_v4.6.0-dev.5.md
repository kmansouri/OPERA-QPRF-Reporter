Historical development record. This is not the current setup or acceptance status; see README.md and VALIDATION.md.

# Native checks for v4.6.0-dev.5

No EPA key or credential setup is needed. Use a fresh output directory for each
scenario (the existing String workflow variable `output_dir` can select it).
Old files from earlier versions are left intact and must not be mistaken for
fresh outputs. Keep the same source chemical and real exported OPERA predictions.

1. **Existing five-model regression:** use the same caffeine input, Online + Reuse,
   separate BP/MP/VP/LogP/CATMoS reports. With the unchanged source cache, expect
   86 observation records × 53 fields and three PubChem request rows × 13 fields.
   The old disabled-EPA row/message and rejected-record export should be absent.
   Check VP qualification, the corrected DOI/PMID fields, the complete pressure
   fragment and CATMoS source order. Build labels should identify 4.6.0-dev.5.
2. **Fate coverage:** use a genuine OPERA export containing AOH, BioDeg or
   ReadyBiodeg (do not invent prediction columns). For one resolved CID, AOH
   selects four groups; BioDeg/ReadyBiodeg select five. A combination with CATMoS
   can select up to all seven. Check the actual new-section responses/statuses,
   unchanged raw source values/citations, full CSV record widths, appropriate
   context-only labels and reserved fate entries within the ten-entry cap.
   Missing annotations or a qualified HTTP failure must not be reported as proof
   of no studies. New network requests occur only when needed by model selection
   and cache policy.
3. **Combined Online:** repeat in combined mode. Expect the same full evidence
   audit content, one combined report per selected source row, model-specific
   evidence in Section 6 and the shared chemical source catalogue in Section 8.
4. **Offline separate and combined:** confirm predictions/reports finish without
   evidence HTTP/cache work, EPA messages or newly written evidence CSVs. Existing
   Online CSVs may remain if a folder is reused; check a fresh folder or timestamps.

Retain the PDFs, timings and both evidence CSVs from Online runs for review.
Native execution and live new-section retrieval remain unverified until these
outputs are supplied. These checks do not imply the underlying studies were
independently read or measurement quality was established.

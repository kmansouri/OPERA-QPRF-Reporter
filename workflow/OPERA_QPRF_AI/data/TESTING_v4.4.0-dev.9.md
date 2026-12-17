Historical development record. This is not the current setup or acceptance status; see README.md and VALIDATION.md.

# First checks for v4.4.0-dev.9

1. Import separately and repeat the same successful dev.8 cached-online case.
   Existing inputs/defaults remain. Keep policy reuse and the current cache.
2. Inspect section4 in LogP,CATMoS andVP. Each neighbor title now starts the same
   paragraph as Exported identity, with the same notices, identifiers and values.
   No title should remain as an isolated heading block.
3. Inspect the CATMoS domain table around the previous pages4–5. The table is
   requested to stay together when it fits a page. Check LogP and other reports
   for acceptable whitespace and new page counts; native reflow is unverified.
4. Check combined reports as a separate case: a domain table taller than a page
   must still paginate without clipping. No extra view capture is introduced.
5. For exact SMILES/InChI copying, use the source-audit HTML referenced in
   section8. Native audit-table wrapping is deliberately unchanged until the
   exact display-only formatter setting is supplied.
6. Follow CACHE_TEST_MATRIX.md for offline,refresh,reuse-after-refresh,bypass,
   expiry and custom-path tests. Save each timing output before the next case
   overwrites it. Do not equate GET execution count with HTTP request count or
   sum parent/child node durations to estimate wall time.

Native dev.8 proves the restored input nodes execute and the five report values
are preserved. It does not prove these new page-break changes or untested cache
modes. Current checks are reference/static only.

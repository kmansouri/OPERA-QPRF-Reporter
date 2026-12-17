# Focused cache checks for the next reporter build

The prediction CSV remains the only mandatory workflow input. These checks use
the same small input and optional disposable copies of its cache. Native KNIME
execution is still required; the reference checks do not establish those runs.

Use a dedicated test folder containing a copy of the known prediction CSV and
its existing `<input-stem>_QPRF_pubchem_cache_v1.csv`. Run one workflow at a time.
Reset the input component and downstream nodes between cases. Tick **Change**
beside advanced fields when overriding them. Save each case's timings before
the next run overwrites its outputs.

| Priority | Case | Settings and setup | Expected evidence |
|---|---|---|---|
| 1 | Reuse baseline | Online; reuse;30days; blank GUI/root filename; existing fresh cache. | Cached source labels and original retrieval dates retained; no live rows needed when every requested URL is eligible. Native GET timing can be0ms even if its execution count is1. |
| 1 | Offline exclusion | Offline, keeping the same cache and parameters. | Lookup and cache branches inactive; no PubChem reference properties are supplied from cache; base QPRF and exported structures still produced. Cache file contents and modification time unchanged. |
| 1 | Refresh | Online; refresh; existing cache. | Requested records use live retrieval. Accepted records receive new source retrieval dates and replace corresponding cache entries; unrelated prior records remain. Switch policy back to reuse afterward. Refresh may read the old cache for merging; it must not serve it as a hit. |
| 1 | Reuse after refresh | Same input; online; reuse;30days. | Newly stored dates are retained and records are labelled cached; no unnecessary live retrieval. |
| 1 | Bypass | Online; bypass; keep a known existing cache. | Live retrieval occurs; original cache bytes and modification time remain unchanged. Bypass neither reads nor writes cache. Report labels show fresh accepted responses, rather than cached responses. |
| 1 | Expire without waiting | Online; reuse; age0; a cache whose source dates are earlier than this run. | Previously retrieved records normally require live retrieval and accepted replacements get new dates. No30-day wait is needed. Restore30days afterward. |
| 1 | GUI path override | Set root online_cache_file to pathA; choose a different nonblank GUI pathB in an existing folder. | Input output variable online_cache_file equalsB; onlyB is used for cache storage. A new emptyB will require retrieval. |
| 1 | Root fallback | Blank GUI field; root online_cache_file remainsA. | Input output variable online_cache_file equalsA; root custom-path behavior is preserved. |
| 1 | Automatic path | Clear GUI field and root online_cache_file. | Blank output variable selects the automatically named cache beside the prediction CSV. |
| 2 | Cache-write failure | In a disposable test, use a custom path inside a parent directory that does not exist. | Optional cache write fails through its Catch branch, while the main reports and accepted live information continue. Do not use an important existing file for this test. |
| 2 | Expired/refresh HTTP failure | Developer-only small case: online with refresh or expired records, but network unavailable. | The report continues with explicit unavailable external context; it does not silently present old cache records as newly retrieved. Prior accepted records remain logically preserved on disk if the write itself succeeds. |
| 2 | Corrupt cache | Developer-only disposable cache with malformed schema or ISO date. | Read Try/Catch falls back conservatively, permitting live retrieval. A malformed ISO record can invalidate the whole read batch; valid siblings are not guaranteed independent rescue. |
| 2 | Cached response rejected | Developer-only copy with a malformed/nonmatching JSON payload. | Existing JSON/identity checks reject it. Automatic second HTTP retrieval is not implemented: refresh, bypass or cache deletion is the recovery action. |

## Evidence to retain

- The input component's selected values and exported online_cache_file,
  online_cache_policy and Integer online_cache_max_age_days.
- Timings plus source labels, HTTP outcomes and the actual source retrieval
  dates in the reports/cache. Do not equate a GET node's execution count with
  the number of HTTP requests.
- Cache file contents before/after each case. For reuse, compare source dates
  and logical records rather than requiring unchanged file modification time:
  the current persistence branch may rewrite an otherwise unchanged CSV.
- For offline and bypass, both content and modification time should remain
  unchanged, because no cache read/write branch should be active.

Age is measured from the source retrieval timestamp, not cache file age.
Negative CLI/root ages clamp to0. The implementation tolerates source timestamps
up to5minutes ahead for clock skew; consequently0days is not an unconditional
refresh for same-instant/future-skew records. Select **refresh** when an explicit
forced retrieval is required.

No cache runtime change is required for the formatting patch. This matrix
records the existing behavior; successful native runs still need to be supplied.

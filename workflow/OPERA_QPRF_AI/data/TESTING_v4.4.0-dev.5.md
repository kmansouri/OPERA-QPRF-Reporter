Historical development record. This is not the current setup or acceptance status; see README.md and VALIDATION.md.

# First checks for v4.4.0-dev.5

1. Import separately from the tested dev.4 workflow.
2. Open Choose OPERA file and options before a full run. Confirm the original controls and the three Advanced online fields appear. In particular, check that the optional custom filename field accepts blank. Its saved schema is not yet verified in native KNIME.
3. Keep reuse/30days/blank custom filename and select the same original OPERA prediction CSV. Keep the existing cache beside that CSV. Choose online and the same separate/combined/row settings as the comparison run.
4. Run and inspect the units/Δ legend above the neighbor table and the neighbor-heading page breaks. Confirm cached labels and original retrieval dates remain; GET should be skipped when all requested cache records remain usable.
5. In the same imported workflow, reset and run again unchanged. Compare Expression6002 and selected capture/writer timings without summing parent/child durations. This tests warm behavior without a fresh workflow import.
6. To test controls, use a shareable one-row input: refresh forces new retrieval and updates accepted entries; switch back to reuse afterward. Bypass should leave an existing cache unchanged. A nonblank custom filename should redirect only cache storage. Offline mode should leave cache/network inactive.

Age presets are0,1,7,14,30,60,90,180,365days. CLI/root variables retain arbitrary Integer values. Fields are visibly labeled Advanced online rather than conditionally hidden. Leave custom filename blank unless needed; enter an absolute filename without quote characters and use an existing parent folder.

The custom filename text field's default-value setting is inferred. If import/configuration fails, preserve the first node error and log. Reference tests are not a substitute for that native check.


# Test OPERA QPRF Reporter v4.4.0-dev.5

This is a **development test build** based on published v4.3.16. Import it as a separate workflow and retain v4.3.16 as the stable release. This build implements the first online-development increment: shared retrieval, a persistent response cache and compact reference-property presentation. It does not add an LLM, endpoint-study retrieval or chemistry calculations.

## What is checked, and what still needs KNIME

Serialized/reference checks exercise shared query/neighbor request preparation and restoration, cache policy/schema logic and compact report expressions. The compact-report check compiled 12 actual String Manipulation expressions with Java stubs and passed 32 cases, including offline output parity across all 14 bundled model families. These checks are authoring tests, not KNIME execution, native PDF capture or a speed benchmark.

**Native KNIME 5.4 import and execution remain unverified.** No current KNIME runtime/plugins were available for that check. New standard Try/Catch data-node factories use default serialized settings; their load, scope and failure behavior require native confirmation. Begin with the import/offline check below. If nodes fail to load or configure, preserve the first error and full KNIME log rather than deleting or bypassing them.

## Configuration

The preferred **Choose OPERA file and options** component is unchanged. Continue using it for the input CSV, offline/online choice, row selection and report grouping. The following advanced **optional root workflow variables** control the cache; they are not added as mandatory form questions.

| Variable | Workflow type | Default | Meaning |
| --- | --- | --- | --- |
| `online_cache_policy` | String | `reuse` | `reuse`, `refresh` or `bypass`; blank/unrecognized values normalize to `reuse` |
| `online_cache_file` | String | blank | Blank selects the automatic cache beside the input CSV; use an absolute path for a custom cache |
| `online_cache_max_age_days` | Integer | `30` | Maximum age for reuse, measured from the cached original retrieval date; negative values are treated as zero |

With the graphical form, keep the existing `opera_csv` sentinel (`init` or blank). Set the optional cache variables through the workflow's variables dialog, then use the form normally. For unattended execution, supply the actual `opera_csv` path and the documented CLI types `String` and `int`.

For input `prediction_OPERA2.9.csv`, the automatic cache filename is:

```text
prediction_OPERA2.9_QPRF_pubchem_cache_v1.csv
```

The cache is separate from the bundled workflow data area. Renaming or moving the input selects another automatic cache. A custom filename can deliberately reuse a cache across inputs, provided jobs run sequentially.

| Policy | Reads prior cache | Requests | Writes accepted results |
| --- | --- | --- | --- |
| `reuse` | When an existing file is readable | Only missing, expired or unusable entries | Yes |
| `refresh` | Reads structurally valid prior rows for merging | All currently eligible exact request URLs | Yes; accepted refreshed rows replace their previous entries |
| `bypass` | No | All currently eligible exact request URLs | No |

Offline selection gates both network retrieval and cache I/O regardless of these variables. The cache is not a way to add previously retrieved online information to an offline report: offline reporting retains its existing exported/bundled evidence path.

## Request and provenance rules

- The shared retrieval path covers query and neighbor roles across models. It deduplicates the **exact full normalized request URL**, with a versioned cache schema. It does not merge different CAS/InChIKey URLs because they return the same CID, or infer parent/salt/material equivalence.
- Every original source-row/model/neighbor role is restored after shared retrieval. Distinct observations and original audit rows remain present.
- Cached payloads go through the existing JSON and identity acceptance checks. New persistence is limited to accepted single-record live responses; failed, missing or ambiguous responses are not newly cached as successful evidence.
- Reused records keep their **original retrieval date** and are labeled as cache delivery. A new report date does not make them newly retrieved. The source URL and correspondence qualifications remain available.
- Refresh forces a current request. A failed refresh does not turn the older payload into a successful live result. The merged cache can retain earlier records for later policy checks; the current report uses the actual lookup outcome.
- Compact property values and differences describe PubChem reference records. They do not become OPERA descriptors, experimental observations, similarity scores or prediction residuals.

## Suggested test sequence

Use a shareable test input with known target/neighbor SMILES and several covered endpoints. A uniquely named copy avoids disturbing a production cache. Retain each run's reports and timing export before a subsequent run overwrites matching filenames. Reset and rerun the same imported test workflow when comparing repeat timings.

### 1. Import and offline baseline

1. Import this development archive into KNIME 5.4 with the existing required extensions.
2. Confirm the root input component remains easy to open and its familiar options remain available.
3. Select the same CSV and **offline/separate** settings used with v4.3.16; run the workflow.
4. Compare prediction values, ranges, AD/confidence interpretation, retained-pair counts/errors, figures, sections and output locations with the stable release. Allow the reporter version and compilation date to differ.
5. Confirm no PubChem request is issued and the cache is neither created nor modified. Existing cache timestamps/hashes can be recorded before and after. TimerInfo bookkeeping durations or execution counts alone are not HTTP-request evidence.

Expected: complete offline reports, unchanged scientific evidence and no new cache/network dependence. Offline HTML parity has reference-test evidence; native execution, pagination and timing still require this run.

### 2. First online run with `reuse`

1. Select **online**, set `online_cache_policy=reuse`, leave `online_cache_file` blank and retain the default 30-day age.
2. Ensure the automatic test cache does not already exist, or choose a new test input stem.
3. Execute. Inspect the shared retrieval path and actual request outcomes.
4. Confirm the cache is written beside the CSV when accepted responses are available. Check that the query's compact reference properties appear in the identity table and each neighbor rank has one selected compact reference packet.
5. Check report delivery labels, original retrieval dates, correspondence notes, source URLs and the matched-neighbor audit.

Expected: at most one live retrieval per distinct eligible full URL in this run, shared across roles/models. Different identifier URLs may legitimately require separate requests. OPERA prediction values and experimental evidence remain unchanged.

### 3. Repeat online with `reuse`

Use the **same input, cache and settings** and rerun the same imported workflow. Fresh accepted cached records should be labeled as cache delivery, retain their original dates and supply the same reference values. If every requested URL was accepted and stored on the first run, the live-request batch should be empty and GET should be skipped. Failed/no-hit/ambiguous URLs were not newly cached as successes and can legitimately be retried.

Compare actual request activity and elapsed/stage timings. Do not infer a speedup from a cache metanode's zero/blank timer or add overlapping parent/child timings. Confirm all expected reports still complete and that query/neighbor/model associations remain correct.

### 4. Refresh and age limit

Set `online_cache_policy=refresh` and rerun online. Expect live requests for eligible URLs even when the cache is fresh. Newly accepted values/dates should be labeled as fresh delivery and replace the corresponding cache entries; unrelated valid cached entries should survive merging.

To exercise expiry separately, return to `reuse` and temporarily set `online_cache_max_age_days=0` with a cache that predates the next run. Those entries should require retrieval. Restore `30` afterward. A report compilation timestamp must not reset the age of a reused record.

### 5. Bypass

Record the test cache's hash and modification time, select `online_cache_policy=bypass`, and run online. Expect live retrieval for eligible URLs and **no cache read/write**. The existing cache should remain unchanged. This policy is useful for comparing uncached behavior without deleting a cache.

### 6. Failure handling

Use test copies and preserve any existing cache before these checks:

- **Unreadable/malformed cache:** point `online_cache_file` to a malformed or wrong-schema test CSV. The design falls back to an empty cache and attempts retrieval. Verify native Try/Catch behavior rather than assuming a configuration or reader error is caught.
- **Network unavailable:** keep online selected, use `refresh` or `bypass`, and run in a test environment without internet. The report should retain the original OPERA/bundled evidence and describe lookup unavailability, without invented properties or successful retrieval claims.
- **Cache write failure:** select a test destination that cannot be written, such as a missing parent directory. The design aims to return the original lookup rows and continue reporting; verify the native Catch scope and retain the first failing error if it blocks.
- **No-hit/ambiguous/mismatched record:** use a suitable shareable input if available. Confirm missing/qualified context is explicit, no failed result is newly persisted as accepted evidence and a reference mismatch does not acquire an interpreted property comparison.

These are development acceptance checks. Native failure/configuration behavior has not yet been established by the reference tests.

### 7. Combined and multiple-row reporting

Run online combined reports, then a small repeated/multiple-row input. Confirm one report per requested group, correct source-row/model association, clean Section 4 figures and the neutral combined Section 5 introduction. Check that repeated request URLs reuse retrieval without pooling predictions, experiments, diagnostics or material identities. Inspect PDF and both HTML report paths, including table wrapping and online provenance.

### 8. Command-line smoke test

Use the KNIME 5.4 installation that imports the workflow successfully. Replace the paths below with actual absolute paths; this is an invocation example, not an executed native test:

```bat
"C:\KNIME\knime.exe" -nosplash -application org.knime.product.KNIME_BATCH_APPLICATION -workflowFile="C:\workflows\OPERA_QPRF_Reporter_KNIME54_v4.4.0-dev.5.knwf" -reset -nosave -workflow.variable=opera_csv,"C:\data\prediction_OPERA2.9.csv",String -workflow.variable=internet_mode,online,String -workflow.variable=report_layout,separate,String -workflow.variable=online_cache_policy,reuse,String -workflow.variable=online_cache_max_age_days,30,int
```

For a custom cache add `-workflow.variable=online_cache_file,"C:\data\test_pubchem_cache.csv",String`. To test the same caller offline, change only `internet_mode` to `offline`. Check exit status/logs and actual writer completion, expected PDF/HTML files and the relevant cache policy. A partially written HTML is not proof of successful PDF capture.

## What to return for evaluation

Retain the test input or its reproducible identifier, selected settings, KNIME/extension versions, PDF and native/styled HTML outputs, cache CSV, timing exports and full KNIME log if a failure occurs. A screenshot of the first failing node can supplement the exact error. State whether a run was first/repeat, online/offline, separate/combined and which policy was selected. Remove confidential chemical identifiers and personal directories before posting public examples.

## Cache and performance limitations

The cache is a **plain-text CSV containing request URLs, accepted raw PubChem response bodies and original retrieval metadata**. It is not encrypted and does not hold API secrets. Chemical identifiers or project activity can still be confidential; treat the cache accordingly. Do not place credentials in it.

Writes are not atomic across simultaneous processes using the same custom filename. Use separate cache files or run such jobs sequentially. Do not share a cache among concurrent GUI/batch jobs and assume conflict-safe merging. File/schema/date errors and write failures need native testing.

No new descriptor, fingerprint, similarity, salt-code or other chemistry calculation is added, and no runtime LLM is called. Compact arithmetic differences compare external properties only. Offline network/cache isolation and output preservation are core acceptance criteria; no new native speedup or final pagination claim is made before the supplied development workflow is executed in KNIME.

## Additional type-boundary check

On a first online run, inspect node33 immediately after GET in Cached HTTP retrieval. It should execute for live JSON responses and output `pc_response_body` with String type. If this native conversion cannot configure with the installed JSON cell type, retain the exact first node33 error. Then confirm A27 and the accepted-response persistence component execute; repeat online to verify cache reuse. This binding has not been executed in the authoring environment.

## Recommended repeat-cache check for this presentation build

1. Keep the cache CSV created by dev.3 beside the original OPERA input CSV. Do not rename the input or delete the cache for this test.
2. Import dev.4 separately. Select the same original OPERA prediction CSV (not the cache CSV), the same model/row/group settings and online mode. The unchanged default cache policy is reuse, with a 30-day age.
3. Execute the workflow. With all 34 previously accepted URLs still fresh, the live GET branch should be skipped and report delivery labels should change to cached records, retaining the original retrieval dates. This is the intended result to validate, not a native test already performed here.
4. Check the short record URLs, exact API hyperlink destinations, compact neighbor cells and explicit difference direction in PDF and HTML. Keep the resulting reports and timing export for review. Final native pagination still requires this run.

The three cache controls remain advanced root workflow variables. This presentation maintenance build does not add cache controls to the graphical input component.

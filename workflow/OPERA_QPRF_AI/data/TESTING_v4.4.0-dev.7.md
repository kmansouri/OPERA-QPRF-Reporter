Historical development record. This is not the current setup or acceptance status; see README.md and VALIDATION.md.

# First checks for v4.4.0-dev.7

1. Import as a separate workflow. Check that there is no String Input node16
   and no missing regex/error_message warning from the input component.
2. Open Input and options. The original options plus cache policy and age remain;
   there is no custom-path textbox in this recovery build.
3. Keep root online_cache_file blank and policy reuse / age30. Execute the input
   component. Its exported variables should include online_cache_file as blank,
   online_cache_policy as String and online_cache_max_age_days as Integer.
4. Run the previously tested input online with its existing cache; check reuse,
   original retrieval dates and matching PDF/HTML outputs. Then run offline;
   cache/network must remain inactive.
5. If needed, change root online_cache_file to an absolute CSV filename in an
   existing folder, reset the input component and rerun. The same String must
   be exported and used by the unchanged cache engine. Clear it to return to
   the automatic filename. CLI parameters are unchanged.

The report_path warning is not changed by this patch. It previously appears
during configuration before report-loop variables exist. If it becomes the
first execution failure after Input and options succeeds, retain that exact
first error; do not infer that a new writer defect was already established.

All checks reported in VALIDATION_SUMMARY.json are static and do not establish
native execution or speed measurements for this build.

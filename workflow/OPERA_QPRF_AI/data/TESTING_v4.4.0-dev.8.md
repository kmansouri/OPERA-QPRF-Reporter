Historical development record. This is not the current setup or acceptance status; see README.md and VALIDATION.md.

# First checks for v4.4.0-dev.8

1. Import separately. Open Input and options and confirm the restored field is
   labelled Advanced online / custom cache filename (optional). There should
   be no missing regex, error_message or editor-setting warning.
2. Keep the filename blank and root online_cache_file blank. Execute the input
   component. It should export online_cache_file as a blank String, policy as
   String and maximum age as Integer; temporary gui_cache_file stays internal.
3. Repeat the known cached-online input with reuse/30 days. Check reports and
   original cache dates; there should be no reason for extra HTTP retrieval.
4. If testing a custom filename, select a nonblank absolute CSV path with an
   existing parent folder. It should override a different root path. Be aware
   that a new,empty cache causes retrieval in online reuse mode.
5. Clear the GUI filename while retaining a root custom path: the root path
   should be exported unchanged. Clear both to restore automatic placement.
6. Offline mode continues to make cache/network inactive regardless of these
   settings. CLI bypasses this GUI component; its parameters are unchanged.

The source node was exported as EXECUTED from KNIME 5.4, which verifies its saved
schema. This assembled reporter has not been executed here. Prior dev.7 reports
establish one-chemical/five-model cached-online success, not all-mode coverage.

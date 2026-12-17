Historical development record. This is not the current setup or acceptance status; see README.md and VALIDATION.md.

# v4.4.0-dev.8

- Restored the optional custom cache filename field using the complete model
  settings from the user-supplied KNIME 5.4 String Input export.
- Preserved native regex/error-message/editor keys and types exactly. Changed
  only label, description, parameter name, variable name and required=false.
- Removed source execution state and cached port/filestore references.
- Added a native Rule Engine Variable resolver: nonblank GUI path overrides
  root online_cache_file; blank GUI path retains the root setting or automatic
  filename. Internal gui_cache_file is not exported from the component.
- Retained policy/age controls, root variables, CLI routing and the scientific
  and reporting pipeline. Updated current instructions and version labels.

Verified source schema and static integration; native reporter execution is
still required. PDF pagination and raw-SMILES presentation are unchanged.

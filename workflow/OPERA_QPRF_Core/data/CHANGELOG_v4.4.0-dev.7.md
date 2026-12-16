Historical development record. This is not the current setup or acceptance status; see README.md and VALIDATION.md.

# v4.4.0-dev.7

- Removed the optional custom filename String Input whose incomplete saved
  settings blocked the input component in dev.5/dev.6.
- Connected age conversion directly to Component Output using existing ports.
- Imported the existing root online_cache_file String into the component,
  retaining blank automatic placement and custom root/CLI paths.
- Retained the functioning policy and age GUI controls without changing their
  settings or defaults. Custom filename editing remains in workflow variables
  until a complete native text-field schema is available.
- Updated the current instructions and displayed build version.

No chemistry, interpretation, online request/cache logic, reporting views or
writer settings changed. No new factory, extension or runtime script is added.
Static checks passed; native KNIME execution remains to be confirmed.

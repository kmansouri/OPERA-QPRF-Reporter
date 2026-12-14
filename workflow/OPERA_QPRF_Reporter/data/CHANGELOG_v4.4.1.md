Historical development record. This is not the current setup or acceptance status; see README.md and VALIDATION.md.

# v4.4.1

- Separate effective cache policy, age and filename from public root CLI defaults.
- Publish the selected GUI values through the input component whitelist.
- Add typed native CLI aliases while retaining the existing command-line API.
- Route cache reads, writes, age decisions and report provenance through the
  same effective settings.
- Preserve input controls, cache algorithms, scientific content and QMRFs.
- Record the user-confirmed GUI/report discrepancy and the native-check limit.

The shared names are a confirmed static collision; the exact previous runtime
overwrite mechanism is inferred, not traced. This correction requires a fresh
GUI run before the issue can be declared resolved.

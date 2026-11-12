# v3.0.0 — Native-node HTML reporting foundation

**Historical beginning snapshot. Use v4.2.1 for current work.**

This retained snapshot predates GitHub publication. Its import commit and tag do not reconstruct original development commits or assert an original release date.

## Why retain this version

This is the first selected implementation built entirely from existing KNIME nodes: **106 native nodes and 116 connections**, with no Python Script, Java Snippet, JavaScript, R or External Tool node. It represents the native-node reporting foundation rather than an earlier Python-based prototype.

It bundles model/QMRF documentation for 14 endpoints, reads OPERA prediction fields, reshapes neighbor evidence, computes descriptive local diagnostics with native nodes, and generates detailed **HTML QPRFs and original-row HTML audit files**.

## Historical interface and limits

- Configuration uses root workflow variables. Both `opera_csv` and an existing writable `output_dir` are required.
- `endpoints` defaults to `LogP`; use the historical endpoint selection controls for additional models. Do not assume the current automatic GUI defaults apply.
- `row_start` and `row_end` are zero-based inclusive limits; `row_end=-1` selects through the end.
- Automatic PDF generation is **not included**. There is no modern input configuration component or native report-view layout.
- Online mode records a gated HTTP request and its provenance/status. It does not automatically verify chemical identities or incorporate accepted structures/property context.
- Later mechanistic libraries, shared native HTML/PDF reports, organized metanodes, cache fixes, stronger evidence guards and the 73-entry inventory are absent.

The original package was constructed and statically checked; native KNIME import/execution was not performed in its authoring environment. This historical snapshot is retained to show the architectural beginning, not as a recommended production release.

## Publication asset

Attach the native workflow `.knwf` extracted from the original v3.0.0 distribution ZIP. Do not publish the old outer ZIP's development tools or optional launchers as if they were required workflow runtime files.

Import the historical archive into a separate KNIME workflow. Consult its root variable settings rather than applying current-version GUI instructions. Keep the release labeled historical/superseded and do not mark it as the latest recommended release.

See development history (`docs/DEVELOPMENT_HISTORY.md` in the current repository) for original container/workflow checksums and the distinction between snapshot-import commits and recovered Git history.

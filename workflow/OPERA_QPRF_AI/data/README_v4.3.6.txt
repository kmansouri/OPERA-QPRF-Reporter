Historical development record. This is not the current setup or acceptance status; see README.md and VALIDATION.md.

OPERA QPRF Reporter 4.3.6: native report-capture scheduling workaround

Observed error: TableViewInitialDataImpl dataTypes serialization raised a ConcurrentModificationException while generating the native report.

This version orders only the native browser/report captures: Sections 1-4, all existing model figure pages, then Sections 5-8. It uses two copies of the existing fixed A4 Portrait SVG Report Template Creator. Each later template waits for the preceding capture or collected figure reports. The prefix and suffix Component Output nodes also wait for their complete component content.

Scientific preparation remains parallel. No data input, component variable filter, scientific expression, table view, figure, writer path, outer/inner loop, root input setting or online gate is changed. No new chemistry calculations, file readers, joins, loops or network calls are added. The two template creators use the same already installed factory as the original workflow. Existing v4.3.4/v4.3.5 content corrections are retained.

TESTING THIS VERSION
1. Close the old workflow/report/Table View tabs and restart KNIME once to clear existing view activity.
2. Import this package as a new workflow and select the same OPERA input.
3. Run without opening report/Table View previews until execution completes.

This is a targeted mitigation of concurrent workflow-level report capture, not a verified vendor fix. The supplied wrapper stack does not establish which internal collection or thread caused the exception. A race inside one component or with another active view may remain. Full KNIME/CEF runtime execution is unavailable in the build environment. If the exception persists, retain the complete knime.log, including the underlying Caused by ConcurrentModificationException frames, for diagnosis.

Reporter version: 4.3.6. Scientific/reference content library: 4.3.4. Section 4 figure placement, all 14 QMRF-covered model families and offline mode remain supported.

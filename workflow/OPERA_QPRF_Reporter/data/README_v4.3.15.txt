Historical development record. This is not the current setup or acceptance status; see README.md and VALIDATION.md.

OPERA QPRF Reporter4.3.15 — staged neighbor diagnostics and targeted pagination
Target: KNIME Analytics Platform5.4. Baseline4.3.14.

Input/options, command-line variables and output locations remain the same. Import this version as a fresh workflow, select the usual OPERA CSV and run the same offline separate-model example first.

Performance change
The old native Expression node13470 recorded91.13seconds in the supplied timing run. It is replaced at the same stage ID by a clearly annotated metanode with14existing-native-node steps. A47-field narrow branch excludes structure images and unrelated report content. Identifier extraction is cached and the HTML audit released before later calculations. Seven Expression nodes materialize dependency stages rather than keeping99dependent outputs in one monolithic node. The resulting99diagnostic fields are reattached to their source row using a unique temporary ordinal key, preserving associations even with repeated chemical/model/source labels. Temporary fields are removed. KNIME Joiner can regenerate internal RowKeys; report identifiers and filenames use preserved source columns.

Output contract and limited bug correction
All99outputnames and types are retained. Matching, exact-pair, duplicate, retained-membership, scaled RMSE and classification rules remain the same. A rank containing DTXSIDinformation alone is now counted as an active record, preventing a negative unknown-identity count. No new structure, descriptor, similarity or salt calculations are performed.

Pagination and wording
The residual table title uses the existing native TableView269 title setting. Only that view is kept together; the preceding explanatory prose can flow normally. The successful Section7layout is retained. The figure heading is part of its first paragraph rather than a standalone heading. The target/reference mismatch wording now refers to what that difference alone establishes, keeping it distinct from exported AD evidence.

Preserved report architecture
Existing native TableView66, chart arrangement, view order, PDF/HTML writers, capture sequence, online gates, depiction cache and GUI/CLI controls remain. The4.3.12fullHTML-table capture/two-column chart changes are not reintroduced. Only already-used KNIMEfactories are required. The workflow contains no Python/R/JavaSnippet/customJavaScript execution.

Validation and limits
See VALIDATION_SUMMARY.json for independent old/new diagnostic comparisons, source-contract, edge-case, graph/port and native-fragment checks. These are serialized/reference tests. No nativeKNIMEimport, nativeCPUbenchmark or finalChromiumpagination is claimed.

Timing acceptance check
- Run the same CSV with the same model coverage and mode; retain the generated timingCSV and overall elapsed time.
- Node13470is now a metanode. Its aggregate may show0orn/a; that does not mean the work costs nothing. Inspect children whoseNodeIDcontains3:10012:13470:.
- Use ExecutionTime sinceStart with executioncounts when evaluating multiple loop reports. Component and child durations overlap.
- A first and repeat run can help distinguish repeatable processing cost from initialization effects; do not compare different modes/modelcounts as an exact regression benchmark.
- Check all expected report files, original values, retained counts/MAE/RMSE/bias and classifier concordance, especially DTXSID-only or repeated input identifiers.
- Review LogPheading/commentary placement, CATMoSresidualtable/whitespace and Section7starts in separate and combined output.

This development version remains pending satisfactory native reports and timings before GitHub publication.

Historical development record. This is not the current setup or acceptance status; see README.md and VALIDATION.md.

# Native checks for v4.4.0-dev.10

1. Import separately and repeat the successful dev.9 cached-online input with
   unchanged options/cache. Save timings and outputs for comparison.
2. Inspect LogP/CATMoS page4 onward. The integrated interpretation should be able
   to fill preceding space independently. The native domain table title should
   appear once immediately above its header. A table can still move if it does
   not fit the remaining page; do not expect a guaranteed page count.
3. Confirm no missing/duplicated domain heading and no isolated title, table
   header, blank page or clipped row. Compare the five endpoint values and
   source/identity notices with dev.9.
4. Inspect the coverage/sensitivity passage around the former LogP p11–12 split.
   The title now shares its opening paragraph. Neighbor1–5 titles should retain
   the successful dev.9 layout.
5. Check a combined multi-model report, where the consolidated domain table may
   be taller than a page. All rows must remain available after pagination.
6. Existing cache-mode tests are unchanged in CACHE_TEST_MATRIX.md. These are
   separate native cases, not established by the formatting reference checks.

The assembled workflow has not run natively here. Source HTML and regression
fixtures verify content and settings, not final KNIME/Chromium print pagination.

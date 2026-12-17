Historical development record. This is not the current setup or acceptance status; see README.md and VALIDATION.md.

# First checks for v4.4.0-dev.6

1. Import separately from v4.4.0-dev.5.
2. Open Input and options. Verify that **Advanced online / custom cache filename
   (optional)** renders, rather than a generic Label. Keep it blank initially.
3. Tick Change to modify policy or age. Unticked fields keep their defaults;
   grey controls are normal for parameters whose override is unchecked.
4. Apply/OK and execute the input component first. Preserve the first error if
   native loading reports another required String Input setting. Full saved
   serialization is not available here; a tiny export of node16 after native
   Configure/OK would resolve that dependency if necessary.
5. With the ordinary blank custom filename, run the same input online using
   reuse and inspect cache reuse and PDF/HTML generation. An unchanged reset
   rerun is the appropriate timing comparison.
6. Check offline with the same settings. Cache/network nodes should stay
   inactive. Existing report content and layout should match dev.5 apart from
   build labels. No new processing has been introduced.

The root annotation, exact missing key, graph, exports and actual Java regex
were checked locally. Native GUI loading/execution was not performed here.

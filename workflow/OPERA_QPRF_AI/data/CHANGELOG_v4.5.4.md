Historical development record. This is not the current setup or acceptance status; see README.md and VALIDATION.md.

# OPERA QPRF Reporter v4.5.4

## Presentation fixes

This update addresses the minor presentation issues observed in the supplied
native v4.5.3 reports. It groups evidence text with its attribution, keeps short
source-catalogue entries together where they fit, and attaches the model label
to its following comparison note. The native report-capture styles and canonical
HTML use matching scoped rules. Content taller than a page must still be allowed
to continue rather than being clipped.

Paired source Markdown emphasis is normalized for display. Source excerpts stop
at word boundaries; if the first token cannot fit within the existing bound,
the display explicitly omits the excerpt and directs the reader to the source.
The raw source text and cache are retained. The entry-cap notice describes the
current model's policy without irrelevant CATMoS wording in a VP report.

## Preserved behavior

The v4.5.3 endpoint-first selection and CATMoS category balance remain in place.
Predictions, ranges, AD/confidence, scientific interpretation, numeric values,
source IDs, citation membership, raw source records, cache policies, GUI/CLI,
transport, model maps, all 14 QMRFs and all 25 CSV assets are preserved. No native
node, graph connection, network request, report capture, molecular calculation,
LLM or runtime dependency is added.

## Validation and limits

Saved-expression Java fixtures exercise source formatting, excerpt boundaries,
escaping, links, attribution, license handling and the category/cap/membership
regressions. Expression and static markup checks cover model-note grouping and
the actual saved native-capture styles and canonical HTML rules. Before/after
HTML fixtures are retained in the authoring workspace. The local Chromium
launcher has no browser binary, so no current Chromium page-break result is
claimed. Any alternative renderer preview is illustrative only. The structural
audit verifies the bounded settings changes and asset/schema preservation.
These are authoring checks, not native KNIME node execution.

The supplied v4.5.3 PDFs establish native operation for one chemical and five
separate Online + Reuse reports. This v4.5.4 workflow has not been executed in
KNIME here. Native pagination and timings still require the next local run.

## Next run

1. Import this KNWF as a separate KNIME Analytics Platform 5.4 workflow.
2. Run the same OPERA CSV and five models with Online + Reuse. Retain the cache;
   neither Refresh nor cache deletion is needed for a presentation change.
3. Check CATMoS evidence at page boundaries, the VP model/comparison note, source
   catalogue continuations, Markdown display, excerpt endings and cap notice.
4. Retain the five PDFs and timing CSV for comparison. HTML is helpful if any
   native capture still differs from the preview.
5. After this run is verified, test combined and offline output and another
   chemical before extending acceptance to all 14 supported models.

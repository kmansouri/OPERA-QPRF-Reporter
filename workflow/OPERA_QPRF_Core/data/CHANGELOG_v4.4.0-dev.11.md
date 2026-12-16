Historical development record. This is not the current setup or acceptance status; see README.md and VALIDATION.md.

# OPERA QPRF Reporter v4.4.0-dev.11

This KNIME Analytics Platform 5.4 development build adds endpoint-specific
interpretation of accepted PubChem reference properties in Section 6. It covers
all 14 models with bundled QMRFs: AOH, BCF, BioDeg, BP, HL, KM, KOA, Koc, LogP, MP, ReadyBiodeg, VP, WS, CATMoS.

## Changes

- Adds endpoint-specific physical/biological context, limitations and sources.
- Adapts the text to usable returned properties. Missing, nonfinite and
  physically invalid values do not supply evidence to the new context block.
- For LogP, explains reference XLogP position relative to the exported OPERA
  band as an auxiliary model comparison, without presenting it as experimental
  validation or interval calibration.
- Corrects failed-lookups labeled Fresh PubChem retrieval and omits HTTP when
  no status code was received. Accepted live/cached records retain their labels,
  original source dates and exact links.
- Retains offline content and the existing input/options, cache engine,
  structure depictions, scientific values, report layout and output writers.

No nodes, capture passes, web requests, molecular calculations or extensions
are added. The graph remains 27 workflow graphs, 553 native/community nodes
and 714 connections. The workflow contains no Python, R, Java Snippet,
JavaScript Snippet or external script nodes. No LLM/API key is required.

## Use

Import the KNWF as a separate workflow. Use the same OPERA CSV and normal GUI
options as dev.10. With online/reuse and an eligible cache, the new Section 6
context can use the retained accepted records without a new live fetch.
Offline remains the automatic report mode based on supplied/bundled evidence.

Source properties are external reference context: PubChem XLogP is computed,
not an experimental endpoint. Existing material-form/identity qualifications
and OPERA salt handling remain. CATMoS LD50 is in mg/kg.

## Editing the interpretation library

The runtime fields are online_endpoint_context, online_endpoint_limits and
online_endpoint_sources_html in data/assets/model_metadata.csv. The same fields
are mirrored in mechanism_library.csv for curation. Runtime reads model_metadata;
after curated edits, keep both files synchronized. Reset the metadata reader and
downstream nodes after editing. Native Expression6001 builds the gated text;
String Manipulation362 inserts it into shared Section6 content.

## Validation status

228 actual-expression reference/Java fixtures and 56 separate/combined
Section6 fixtures passed. Independent schema/graph/content checks passed.
These checks do not claim a new native KNIME run, final PDF pagination or
measured runtime. The earlier GUI reports are the working baseline. The local
batch experiment produced useful cache/failure observations but encountered
socket restrictions and a native Chromium crash; full batch validation remains
deferred. See VALIDATION_SUMMARY.json and MAINTAINER_VALIDATION_v4.4.0-dev.10.json.

This is the first endpoint-context increment, not experimental-data retrieval
or LLM enrichment. Those remain subsequent development steps.

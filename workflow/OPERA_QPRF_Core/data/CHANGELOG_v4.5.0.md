Historical development record. This is not the current setup or acceptance status; see README.md and VALIDATION.md.

# OPERA QPRF Reporter v4.5.0

Native/community KNIME Analytics Platform 5.4 workflow. No Python, R, Java Snippet,
JavaScript Snippet, external scripting runtime or LLM API key is required.

## New online evidence

Online mode now retrieves PubChem PUG-View source annotations for accepted target
reference records, alongside the existing computed-property lookup. Requests are
shared by unique target CID and section across selected models. No new neighbor
search, descriptor calculation or salt reconstruction is added.

All 14 QMRF-covered models have editable selection, relevance and interpretation
limits in the bundled annotation model map. Source passages are kept distinct
from interpretation. Original values, conditions, qualifiers, citations and source
attribution are retained; numeric values are not automatically converted or used
to declare experimental validation. An Experimental Properties heading alone is
not evidence that a value was measured.

Section 6 adds bounded matching source annotations and model-specific limitations.
Section 8 adds a shared target source catalogue once per report, including combined
reports. Explicit missing/failed lookup outcomes are retained. The former figures,
AD/confidence interpretation, model outputs and all 14 QMRFs are preserved.
CATMoS LD50 remains in mg/kg.

## Running

Import this KNWF as a separate workflow and use the existing Input and options
component. Its controls and public command-line arguments are unchanged.

- Offline keeps annotation HTTP and persistent-cache operations inactive and adds
  no annotation text. The existing complete offline report remains available.
- Online + Reuse serves eligible stored annotations and retrieves missing/expired
  requests. Refresh retrieves selected sections live. Bypass avoids cache I/O.
- The cache age control applies to both property and annotation caches.
- The new default annotation cache is beside the input CSV, named
  <input-stem>_QPRF_pubchem_annotations_v1.csv. When a custom property cache filename
  is supplied, the annotation cache uses that filename plus .annotations.csv.

Annotations have a separate schema/cache so they cannot be mistaken for computed
property responses. New annotation GET requests use a 15-second request/read
timeout and 5-second connection timeout; the older property transport is retained.

The first native test should use one chemical, Online and Refresh. Inspect the
new Section 6 evidence and Section 8 source catalogue, then use Reuse normally.
Offline, separate and combined formats should retain their normal behavior.

## Scope and validation

This increment adds PubChem annotations only. EPA/NICE assay adapters, PubMed/AOP
integration, new QMRFs and optional LLM synthesis remain subsequent work.

Native settings, saved expressions, real/synthetic JSON fixtures, cache contracts,
HTML escaping, record identity, offline gating and report integration are checked
outside KNIME. The previous v4.4.1 GUI Refresh run is the native baseline. This
build has not been executed in KNIME here; native PDF pagination, service success
and runtime must be confirmed in the user's installation. See VALIDATION_SUMMARY.

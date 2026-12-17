# Citing and reproducing a report

## Core 4.7.0

Cite **Kamel Mansouri, OPERA QPRF Core, version 4.7.0** and the tagged release. The release includes an importable KNIME workflow, a matching source ZIP and `SHA256SUMS`. The published workflow SHA-256 is `20db5b609983461d458dfcf83d5cd7e1200bff8668f2c0890c6dcd8583070338`. [Versioned citation metadata](https://github.com/kmansouri/OPERA-QPRF-Reporter/blob/v4.7.0/CITATION.cff) · [Core 4.7.0 release and assets](https://github.com/kmansouri/OPERA-QPRF-Reporter/releases/tag/v4.7.0)

In the methods or supplement, record the KNIME version, input OPERA CSV and source row, endpoint and run settings, including offline or online mode. Identify the OPERA executable and model version separately when known. The Core version identifies the software that prepared the report. [Core validation record](https://github.com/kmansouri/OPERA-QPRF-Reporter/blob/v4.7.0/release-notes/core/4.7.0.json)

## Earlier releases and AI development

For work performed with **Reporter 4.6.0**, use that release's workflow, source and checksums. The tagged root `VERSION` and `CITATION.cff` still display 4.3.16. Cite the 4.6.0 release directly. Its workflow manifest identifies the package as 4.6.0, and its tag preserves the earlier directory name, `workflow/OPERA_QPRF_Reporter`. [Reporter 4.6.0 release](https://github.com/kmansouri/OPERA-QPRF-Reporter/releases/tag/v4.6.0) · [Tagged 4.6.0 source](https://github.com/kmansouri/OPERA-QPRF-Reporter/tree/v4.6.0/workflow/OPERA_QPRF_Reporter)

For work performed with the **AI development reporter**, identify the development version, exact commit and workflow checksum. If the run called a model, also record the provider and model identifier. A branch URL can move as work progresses. Link to the specific commit for reproducibility. [AI development branch](https://github.com/kmansouri/OPERA-QPRF-Reporter/tree/qprf/ai)

## Historical snapshot packaging (3.0.0, 3.6.1 and 4.2.1)

These source snapshots are prepared from archived workflows; original archives remain unchanged. Non-runtime reference slides are omitted where present, and authoring-machine paths in historical build metadata become portable provenance labels. All node settings and model assets are byte-identical to their original snapshot. Functional versions are unchanged.

| Version | Original archive SHA-256 | Publication archive SHA-256 |
| --- | --- | --- |
| 3.0.0 | `060444d7dd33eea94aa4d0338a1cca9e2bf6ec025f43a2ba37f35cfeca20a518` | `060444d7dd33eea94aa4d0338a1cca9e2bf6ec025f43a2ba37f35cfeca20a518` |
| 3.6.1 | `b2b961ac816706f63f9da8438d9144862d61703c3647e36b66f12dd9346a9fbc` | `ee6f166fb03ca150b03eb47dc55584e0b2a9b27a6fd7862e5d79efa55c60eb33` |
| 4.2.1 | `6c8890c51d02aa072bc2211178b2636f9b5212c06c5d5f4325babd882ccc59be` | `854ec9400b4cc06e08080525824aae007637df5eddb82416198df8af9b4c62ff` |

Workflow-local publication metadata records applicable cleanup. Release checksums refer to the publication copy, not the pre-publication original. Validation claims retain their original scope; packaging cleanup is verified by byte identity, not a new full KNIME execution.

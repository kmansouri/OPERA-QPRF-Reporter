# Editable KNIME workflows

This checkout contains one reporter. [OPERA_QPRF_Core](OPERA_QPRF_Core/) is the editable Core project on both `main` and `qprf/core`. Keep its nodes, settings and bundled `data/` together. To run the published version in KNIME, import the workflow archive from the [Core 4.7.0 release](https://github.com/kmansouri/OPERA-QPRF-Reporter/releases/tag/v4.7.0).

| If you are looking for | Where it lives |
| --- | --- |
| The Core source used for a published analysis | [Tagged Core 4.7.0 project](https://github.com/kmansouri/OPERA-QPRF-Reporter/tree/v4.7.0/workflow/OPERA_QPRF_Core) |
| The AI development reporter and its companion | [`OPERA_QPRF_AI` source](https://github.com/kmansouri/OPERA-QPRF-Reporter/tree/qprf/ai/workflow/OPERA_QPRF_AI) and [AI branch instructions](https://github.com/kmansouri/OPERA-QPRF-Reporter/tree/qprf/ai) |
| The original 4.6.0 reporter | [Tagged 4.6.0 project](https://github.com/kmansouri/OPERA-QPRF-Reporter/tree/v4.6.0/workflow/OPERA_QPRF_Reporter) |

## Why does the old name appear in a tagged checkout?

At `v4.6.0`, `OPERA_QPRF_Reporter` was the released workflow. At `v4.7.0`, the tagged repository also contained the AI development snapshot `4.7.0-dev.10` under that same name, inherited from a merge. The released 4.7.0 Core archive was built from `OPERA_QPRF_Core`. The tag preserves that history for readers comparing versions.

The named 4.6.0 source ZIP uses `workflow/QPRF/` as its outer folder. Its 1,062 workflow files match the 4.6.0 tag and importable archive. For 4.7.0, the named Core source ZIP contains only the Core project and supporting material.

# AI workflow architecture and editing map

The AI reporter is an expanded KNIME workflow. The root canvas contains **Input and options**, GUI and batch routing, 18 numbered metanodes and the timing collector. [Editable reporter](../workflow/OPERA_QPRF_AI)

| Metanodes | Responsibility |
| --- | --- |
| 01–03 | Normalize the original export, identify models and preserve source neighbor records and ranks. |
| 04–05 | Look up optional PubChem reference information and adapt neighbor references. |
| 06–09 | Combine identity, structural context, eligible exact-pair diagnostics, descriptors and properties. |
| 10–14 | Prepare display values, shared interpretation, figures, chemical rationale and per-neighbor relevance. |
| 15 | Assemble canonical report sections. Two Java Snippets validate per-chemical AI responses and render accepted reviews in Section 7. |
| 16–17 | Write native reports, output files and the original source-row audit. |
| 18 | Cache local structure depictions for supplied SMILES. |

The two online controls are independent. PubChem lookup uses `internet_mode`. Optional AI interpretation uses `llm_mode`. In `prepare` mode the assessor can inspect the evidence and prompt locally. [AI controls and response checks](../workflow/OPERA_QPRF_AI/data/README.md)

## Bundled evidence

Keep the reporter's entire `data/` tree when importing or editing. The [model assets](../workflow/OPERA_QPRF_AI/data/assets) include the QMRFs, model descriptions, descriptor definitions and neighbor field maps. Bundled readers resolve relative to **Current workflow data area**. Runtime interpretation rules live in the workflow nodes. [Interpretation scope](INTERPRETATION.md) · [AI validation records](VALIDATION.md)

## Investigation companion

The two-node companion projects a finding from Core's selected-findings export, prepares an excerpt-backed request or validates a supplied response. The Java CLI and the JAR packaged in the KNIME workflow use the same source. The companion reads Core's ranks, identifiers and comparisons from the selected rows. [Investigation source and contract](../tools/ai/investigation/README.md) · [KNIME companion](../tools/ai/investigation/knime-companion/README.md)

The older editing map records the 4.2.1 node layout, the 211 empty binding blocks removed in 4.2.0 and the performance evidence for that change. [Historical editing map](https://github.com/kmansouri/OPERA-QPRF-Reporter/blob/22eacefd47226eb97f51e4732e77825f54644ad1/docs/ARCHITECTURE.md)

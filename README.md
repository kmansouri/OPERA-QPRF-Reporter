# OPERA QPRF Reporter · AI development edition

**The AI reporter 4.7.0-dev.11** generates PDF and HTML QSAR Prediction Reporting Format (QPRF) reports from an existing OPERA prediction CSV in KNIME Analytics Platform 5.4. Standard reporting works offline. An assessor can also inspect the evidence locally or request a Groq-assisted draft for Section 7. For the released, key-free Core edition, use [Core 4.7.0](https://github.com/kmansouri/OPERA-QPRF-Reporter/releases/tag/v4.7.0). The earlier [Reporter 4.6.0](https://github.com/kmansouri/OPERA-QPRF-Reporter/releases/tag/v4.6.0) is available for reproducing historical reports.

## Download and import

| KNIME 5.4 package | Use it for |
| --- | --- |
| [Download the AI reporter 4.7.0-dev.11 (.knwf)](https://raw.githubusercontent.com/kmansouri/OPERA-QPRF-Reporter/refs/heads/qprf/ai/packages/ai/OPERA_QPRF_Reporter_KNIME54_v4.7.0-dev.11.knwf) | Generate a report, prepare the evidence locally or request an optional draft. |
| [Download the investigation companion 0.2.0 (.knwf)](https://raw.githubusercontent.com/kmansouri/OPERA-QPRF-Reporter/refs/heads/qprf/ai/packages/ai/QPRF_AI_Document_Investigation_Pilot_KNIME54_v0.2.0.knwf) | Examine one selected finding against document excerpts supplied by an assessor. Import this separate workflow into its own workspace. |

Both downloads are importable workflow archives. To verify a download, compute its SHA-256 and compare it with the entry for that filename. In PowerShell, run `Get-FileHash -Algorithm SHA256 -LiteralPath .\OPERA_QPRF_Reporter_KNIME54_v4.7.0-dev.11.knwf` for the reporter. [Checksums for both packages](packages/ai/SHA256SUMS)

1. Install the compatible node extensions in KNIME Analytics Platform 5.4. [Installation guide](docs/INSTALLATION.md)
2. Import the reporter `.knwf` as a new workflow. Open **Input and options** on the main canvas and select the completed OPERA CSV. The workflow includes the QMRFs and reference tables.
3. Select the source rows, report layout and output folder. For the first run, leave PubChem offline and **Optional AI interpretation** set to **off**. Execute the workflow and open the HTML or PDF in the output folder. By default the reporter processes all chemicals, combines each chemical’s endpoints and writes beside the input CSV. [Reporter guide](workflow/OPERA_QPRF_AI/data/README.md)

## Optional interpretation

| Optional AI interpretation | What happens when you execute |
| --- | --- |
| **off** (default) | KNIME writes the standard report from the imported data and report rules. |
| **prepare** | KNIME writes the local evidence and prompt for inspection. Use this setting to review what would be sent. |
| **online** | In KNIME Desktop, the masked **QPRF \| Groq API key** prompt appears when the first selected chemical is ready. Confirming sends the selected evidence to GroqCloud. Cancelling continues standard reporting. |

PubChem uses its own **internet mode** setting. In AI **online** mode, the reporter checks returned references and protected values before inserting accepted text in Section 7. Review the draft against the evidence. The `*_QPRF_ai_preflight.csv` output records the outcome, including rejection or cancellation. [Reporter guide](workflow/OPERA_QPRF_AI/data/README.md)

## Investigate a finding with supplied documents

The companion reads one selected finding, the assessor’s quoted excerpts and their page or table locators. It prepares a request locally, then validates a saved response against the selected records and fields. The caffeine example starts with the Core selected-findings export and follows neighbor ranks 4 and 5. Its supplied response is hand-authored, so all steps can run offline. For the historical LogP and pH-specific logD examples, source research and excerpt selection took place outside KNIME. The assessor reviews the scientific interpretation. [Companion instructions](tools/ai/investigation/knime-companion/README.md) · [Replay the caffeine example](examples/ai-investigation/caffeine/core-export/README.md)

## What was tested

| Version | Native KNIME evidence |
| --- | --- |
| AI reporter 4.7.0-dev.11 | Three CATMoS reports ran with PubChem offline and AI set to **prepare**. The observed LD50 ranges and separate target prediction range matched the accepted Core reference in both HTML versions and pixel for pixel on each PDF figure page. [Fixture](examples/core-result-interpretation/caffeine_CATMoS_observed_ranges.csv) · [Test record](release-notes/ai/dev11-catmos-figure.json) |
| AI reporter 4.7.0-dev.10 | A live Groq response for caffeine LogP passed validation and appeared in Section 7. A control that swapped the before- and after-exclusion errors was rejected. [Test record](release-notes/ai/dev10-baseline.json) |
| Investigation companion 0.2.0 | Offline replays tested accepted excerpts, missing fields and rejected substitutions, including historical LogP and a separate pH-specific logD study. [Core finding replay](release-notes/ai/document-investigation-v0.2.0.json) · [Cross-study checks](release-notes/ai/caffeine-logp-logd-offline-20261216.json) |

## Source and builds

Edit the reporter in [workflow/OPERA_QPRF_AI](workflow/OPERA_QPRF_AI). Keep the complete workflow directory, including `data/`. From the repository root, build an importable copy with Python 3.9 or later into a fresh output location.

```sh
python tools/ai/package_reporter.py build/OPERA_QPRF_Reporter_KNIME54_v4.7.0-dev.11.knwf
```

Compare the resulting SHA-256 with the [package checksums](packages/ai/SHA256SUMS). The [maintainer build guide](tools/ai/README.md) gives the commands and expected hashes for dev.11, the companion and historical dev.10. The [edition notes](RELEASE_NOTES.md) identify the tested builds and input cases.

## Citation and attribution

Cite Kamel Mansouri, the reporter edition and exact version used, alongside the OPERA model and its documentation. The reporter version identifies the reporting software. Record the OPERA prediction version separately when known. [Citation metadata](CITATION.cff) · [OPERA](https://github.com/NIEHS/OPERA) · [OPERA model publication](https://doi.org/10.1186/s13321-018-0263-1) · [QSAR-ready publication](https://doi.org/10.1186/s13321-024-00814-3)

The repository license applies to the project. Bundled documents, provider data and software extensions retain their respective terms and attribution. [License](LICENSE) · [Third-party notices](THIRD_PARTY_NOTICES.md)

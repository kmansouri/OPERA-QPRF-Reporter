# AI package builds

The `qprf/ai` branch supplies two KNIME 5.4 imports in [packages/ai](../../packages/ai). The dev.11 reporter uses the editable source in [workflow/OPERA_QPRF_AI](../../workflow/OPERA_QPRF_AI). The v0.2.0 document investigation companion uses the [Java validator and workflow generator](investigation/knime-companion/README.md). The historical dev.10 reporter can be rebuilt from Git.

## Reproduce the packages

Run these commands at the root of a full `qprf/ai` clone. Use Python 3 with the standard library, Git and a JDK 17 with `javac` on PATH. The byte-for-byte check used Python 3.12.14 and javac 17.0.20.1. Choose a new output directory outside the checkout.

```sh
mkdir ../qprf-ai-build
python tools/ai/package_reporter.py ../qprf-ai-build/OPERA_QPRF_Reporter_KNIME54_v4.7.0-dev.11.knwf
python tools/ai/investigation/knime-companion/build_companion.py --source tools/ai/investigation/DocumentInvestigation.java --output ../qprf-ai-build/QPRF_AI_Document_Investigation_Pilot_KNIME54_v0.2.0.knwf
python tools/ai/dev10_baseline.py reproduce ../qprf-ai-build/OPERA_QPRF_Reporter_KNIME54_v4.7.0-dev.10.knwf
```

Each command prints its archive's SHA-256. Compare it with the corresponding acceptance record.

| Package | Expected SHA-256 | Acceptance record |
| --- | --- | --- |
| Reporter 4.7.0-dev.11 | `9cd0f52a647ef6d6e3adf43e7adfab9a2b773ade04f06ff0c6b245c5dd09b8b6` | [CATMoS Figure 2](../../release-notes/ai/dev11-catmos-figure.json) |
| Investigation companion v0.2.0 | `967ac2e9c021fa2ebee499d9a2850457ea197b0dbec0e8559f2305021e945614` | [Native investigation tests](../../release-notes/ai/document-investigation-v0.2.0.json) |
| Historical reporter 4.7.0-dev.10 | `c665d85792b6dcf0aab14a1dca75a10e226de3cb7c69a04052f3678ab1622bd3` | [Baseline provenance and ZIP recipe](../../release-notes/ai/dev10-baseline.json) |

The reporter packager checks its source inventory and refreshes the editable workflow's manifest if file contents have changed. The dev.11 ZIP keeps the accepted member prefix `OPERA_QPRF_Reporter_v4.7.0-dev.11/`.

The companion and historical reporter read dev.10 templates from commit `4e8f2689d290723a8c06c130e0379b808c009515`. The historical reporter builder verifies the archive hash and every member against that commit. To check an existing copy, use the same command with `verify` in place of `reproduce`.

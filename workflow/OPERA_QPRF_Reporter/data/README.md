# OPERA QPRF Reporter 4.6.0

Import the complete workflow into KNIME Analytics Platform 5.4. Configure
**Input and options**, choose an OPERA prediction CSV and execute. Blank output
directory uses the input CSV parent. Existing matching output files can be overwritten.

Offline reporting is complete. Online mode adds optional source-qualified
PubChem context and exact-URL caching with reuse, refresh and bypass policies.
Normal PubChem reporting requires no individual API key. EPA runtime retrieval
and a runtime LLM are not included. Cache files are local and should not be committed.

See [validation](VALIDATION.md), [native acceptance](NATIVE_ACCEPTANCE_v4.6.0.json)
and the [full implementation pipeline](PIPELINE.md). The release repository also
provides installation, usage, command-line and roadmap documents.

The accepted native build is dev.6. Public 4.6.0 changes its version labels,
managed folder names and public metadata while retaining processing settings
and scientific assets. See [runtime equivalence](RELEASE_RUNTIME_EQUIVALENCE.json).
Historical development records retain their original scope; they are not current
configuration or pending-acceptance instructions. Keep all workflow data assets.

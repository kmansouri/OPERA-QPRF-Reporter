# Contributing

Contributions can be made through the KNIME graphical interface. A Python, R or other scripting environment is not required to edit the workflow.

## Report a problem

Open a repository issue with the reporter version, KNIME version, operating system, extension versions, input/report configuration and the affected model. Include a minimal shareable OPERA CSV, the generated report and the relevant error or `knime.log` excerpt when available. Remove personal directories and confidential input data before posting.

Say whether the issue affects the GUI, command line, offline mode, online mode, separate reports or combined reports. A small example is more useful than a screenshot without the underlying error.

## Edit the workflow

Develop and test Core on `qprf/core`. Target contributor pull requests there. Tested milestones can stay on that branch until Core is ready for release and promotion to `main`. Changes to the experimental AI reporter or its companion belong on `qprf/ai`. When a feature developed there can run deterministically without a model or API key, port that specific change to Core and verify it against Core inputs and expected outputs. [Core development](https://github.com/kmansouri/OPERA-QPRF-Reporter/tree/qprf/core) · [AI development](https://github.com/kmansouri/OPERA-QPRF-Reporter/tree/qprf/ai)

1. Import a copy of the workflow for the edition you are editing into KNIME 5.4 with the documented extensions.
2. Make changes in the annotated section responsible for the behavior. Keep the root input component accessible.
3. Check the imported prediction values, units, interval handling and neighbor evidence against the source cells. Confirm output placement and report grouping.
4. Inspect both PDF and HTML output. Keep matching scientific content and structure-response figures in Section 4.
5. For changes to report capture, verify that the prefix, figure and suffix captures still complete in the required order and that writers receive current destination variables.
6. Reset execution data before exporting the workflow for distribution. Preserve required `data/assets` and reference documents. Compare the exported source/settings with the intended changes.
7. Update the change history, affected documentation and validation scope. Submit the change with a concrete example and describe which native runs were performed.

Preserve case-sensitive SMILES, missing/censored observations and the separation between experiments and stored modeled responses. Do not describe generic descriptor rationale as a calculated contribution to a particular prediction. Record model documentation updates by source and version.

Keep the compact v4.3.10 identifier/neighbor checks inexpensive. CAS/DTXSID target correspondence and repeated-record exclusions must remain qualified; graph or full-InChIKey correspondence alone does not verify the same experimental material. Do not reintroduce runtime salt-code extraction or reconciliation: OPERA handles its internal salt inputs during prediction, and this reporter supplies a short source-linked implementation note. Benchmark any new processing against representative offline runs before broadening the reporting path.

## Update reference material

QMRF and model catalogue updates should identify the exact endpoint and source version and explain whether historical values were superseded or retained. A new QMRF does not alone verify the executable/model bundle behind an existing CSV. Keep source attribution and version provenance with the reference data.

## Release changes

Use a new version for a modified distributable. Document the native examples tested and retain a checksum for the `.knwf`. Avoid committing machine-specific execution logs, temporary output or local credentials. The released `.knwf` and the editable source must describe the same workflow.

For a manuscript, cite the release tag and record the SHA-256 of the workflow used. For an AI development run, record the development version and exact commit. [Version and citation guidance](docs/PUBLICATION_NOTES.md)

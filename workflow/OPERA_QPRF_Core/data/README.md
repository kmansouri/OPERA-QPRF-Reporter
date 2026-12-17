# OPERA QPRF Core 4.7.0-rc.1

Import the complete workflow into KNIME Analytics Platform 5.4. Configure
**Input and options**, choose an OPERA prediction CSV and execute. Blank output
directory uses the input CSV parent. Existing matching output files can be overwritten.

Offline reporting is complete. Online mode adds optional source-qualified
PubChem context and exact-URL caching with reuse, refresh and bypass policies.
Normal PubChem reporting requires no individual API key. EPA runtime retrieval
and a runtime LLM are not included. Cache files are local and should not be committed.

Section 7 adds a key-free review of the retained experimental and stored response pairs for eligible continuous endpoints. The review reports the largest error, its share, and an omission sensitivity comparison when the data support it. Follow-up questions identify which source records an assessor should check. The workflow embeds its question templates.

For ReadyBiodeg, the reporter compares each retained neighbor's observed class with its stored prediction. A class of 0 means not readily biodegradable and a class of 1 means readily biodegradable. When the two classes differ, section 7 names the affected records and asks the assessor to check the original study, test method and pass criterion. The question and its source records are also exported.

For CATMoS, section 7 checks a reported target oral LD50 observation against the predicted very toxic (VT), nontoxic (NT), EPA or GHS class when the source supplies both. If the observation extends outside the predicted class, the question names the class and asks which original study supports the observation. Class limits are specific to the CATMoS model and are given in [Mansouri et al., Table 2](https://doi.org/10.1289/EHP8495).

In CATMoS Figure 2, a blue dot shows a single experimental rat oral LD50. Blue horizontal whiskers mark the reported lower and upper experimental LD50 (mg/kg) for the target or a neighbor. On the target row the orange bar shows OPERA's exported prediction range. A hollow orange dot shows the target prediction or a neighbor's stored prediction. An observed range contributes no midpoint to the exact-value error calculations. One-sided observations retain their qualifiers in the text and missing observations have no experimental mark.

Each report run writes `<input-stem>_QPRF_selected_findings.tsv` alongside the reports. Read it as a UTF-8 tab-separated table. Each record used by a section 7 question has its own row. The [column definitions](SELECTED_FINDINGS_SCHEMA_v1.json) describe each field. Use `finding_id` to select a question and `record_order` to read its records in comparison order. The header is present when the selected rows contain no findings.

OPERA can supply several representative CAS numbers or DTXSIDs for one neighbor. Core resolves each identifier type independently. Padding and repeated copies of the same valid value resolve to one identifier. If a field has competing or malformed values, its selected-findings cell stays blank and the neighbor keeps its source rank.

For each of the 14 report families, the opening interpretation links each cited neighbor rank to its row in Figure 2. CATMoS reads the exported LD50 in mg/kg and interprets the four exported VT, NT, EPA and GHS calls using their own class limits. BioDeg reports half-life on the log10(days) scale. ReadyBiodeg reports a screening class. The interpretation uses the target values, applicability domain, confidence and paired neighbor observations from that endpoint. A drawing from a supplied SMILES depicts the input representation. It does not verify the identity of the material or the form used by the model. Source-qualified lookups are described separately.

The underlying reporter, scientific library and public-data lookup come from v4.6.0. Its [native acceptance record](NATIVE_ACCEPTANCE_v4.6.0.json) documents that baseline. The Core [build manifest](build_manifest.json) records the source revision, graph counts and file checksums for this package.

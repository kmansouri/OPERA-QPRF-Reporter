# Replay the Core caffeine LogP finding

The four-row [Core export](selected_findings.tsv) comes from a native KNIME 5.4 run of Core 4.7.0-core.2 on the caffeine LogP fixture. Two records belong to the rank 4/5 comparison. The target and rank 1 belong to a separate study-identity question. The [release receipt](../../../../release-notes/ai/document-investigation-v0.2.0.json) identifies the input CSV, Core release, export schema and file hashes.

Use the [KNIME companion](../../../../tools/ai/investigation/knime-companion/README.md) with fresh output filenames.

1. Run `project-core` on `selected_findings.tsv` with `core_finding_id` set to `source_row_1.LogP.largest_with_reversal`. Save the projection as `finding.tsv`.
2. Run `prepare` with that projection and the [selected page 7 observation cells](../excerpts.tsv). The request digest is `d8906ebf8d825b23374b7c94f2fb6a52bf9e29ff3dbf3dea96bb1f0a45944fa4`.
3. Run `validate` with the same two inputs and [the hand-authored response](expected-response.tsv). Expect eight rows. The rank 4 and rank 5 reported values are -0.78 and -0.22. Material, method and temperature are missing for each.

The [source provenance](../provenance.json) identifies the secondary report used for this replay. For a negative control, substitute rank 5's observation in rank 4's answer and quote, or substitute rank 4's stored reference (-0.02) in its answer while retaining its original observation citation. Validation should reject each response before creating an accepted file.

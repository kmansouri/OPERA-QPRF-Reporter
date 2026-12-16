# Offline source-document investigation

This Java 17 pilot prepares an inspectable request for a single Core finding and validates a saved extraction. It runs alongside KNIME and reads two UTF-8 TSV files chosen by the assessor. All evidence comes from the excerpt text in those files. Preparation and validation run locally.

The [KNIME 5.4 companion](knime-companion/README.md) runs the same preparation and validation code from workflow variables. The [caffeine fixture](../../../examples/ai-investigation/caffeine/README.md) includes the selected source cells, their provenance and a hand-authored response.

## Prepare a request

In `finding.tsv`, use the following header with literal tabs. Add one row for each source record in the finding. Use the same finding ID and finding text on every row. Record IDs must distinguish the original source row, endpoint and neighbor rank when relevant.

```tsv
finding_id	record_id	record_label	finding_text
```

In `excerpts.tsv`, add only the passages or table cells selected for this investigation. Keep each excerpt on one line. A header-only file is a valid empty selection.

```tsv
record_id	document_id	locator	field_scope	excerpt
```

Assign a stable document ID and retain the original source, edition and hash alongside the fixture. A locator should identify a page and, for tables, the table, row and column. Select the observation cell when a neighboring column gives a prediction. The scope is a comma-separated list drawn from `material`, `measurement_method`, `temperature` and `reported_value`. One passage can support multiple fields. Separate record-specific excerpts when a table covers multiple materials.

```sh
java DocumentInvestigation.java prepare finding.tsv excerpts.tsv request.json
```

Open the generated JSON to inspect the full prompt and selected excerpts. It includes a SHA-256 over the exact UTF-8 request payload. The tool accepts up to eight records, 48 excerpts, 2,400 characters per excerpt and 48 KiB per prepared request. Exceeding a bound fails the request. The provider receives data only through a separate, assessor-authorized transmission.

## Validate a saved extraction

A response is UTF-8 TSV with this header and one row for every requested record and field.

```tsv
request_sha256	record_id	field	status	value	document_id	locator	quote
```

Use the digest from `request.json`. A `supported` answer binds its value and quote to the selected document, locator, field and source record. Preserve the complete value, including meaningful signs, bounds and units. A `missing` answer has four empty cells after the status. No field may be duplicated or omitted.

```sh
java DocumentInvestigation.java validate finding.tsv excerpts.tsv response.tsv accepted.tsv
```

The validator rebuilds the request and checks its digest. It requires a verbatim quotation from the selected excerpt and a verbatim value inside the quotation. It checks token boundaries to prevent shortening a decimal or dropping a sign or comparison operator. Validation writes all accepted rows in record and field order and returns a nonzero exit code for a rejected response. Output paths must be new. The assessor still reviews whether the passage scientifically supports the interpretation, any copied units and qualifiers, and any field marked missing. Record, locator and field bindings are only as reliable as the supplied selection.

## Run the contract checks

From this directory with a JDK 17 or later, use an existing disposable directory for test files.

```sh
javac --release 17 -encoding UTF-8 -d path/to/test-directory DocumentInvestigation.java DocumentInvestigationTest.java
java -cp path/to/test-directory DocumentInvestigationTest path/to/test-directory
```

The synthetic checks cover excerpt and record mismatches, swapped field scope, a wrong locator, invented values and quotes, truncated or unsigned values, duplicate and missing rows, stale request identity, and an empty selection.

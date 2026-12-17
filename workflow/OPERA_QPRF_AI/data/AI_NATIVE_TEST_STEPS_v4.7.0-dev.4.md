# QPRF 4.7.0-dev.4: first native test

This is an evidence-preparation development build, not a new stable release.
It makes no LLM calls and downloads no model. Use your existing KNIME 5.4
installation and the extensions already used for 4.6.0. Keep 4.6.0 available.

## First check: offline preparation

1. Import the development `.knwf` as a separate workflow.
2. Open **Input and options**. Select your prediction CSV, **first** chemical,
   **offline**, and your normal report layout. Set **Optional AI / evidence
   preparation** to **prepare** and enable its **Change** box. Leave the public root `llm_mode` blank when
   using this dialog; an explicitly set root value overrides the dialog.
3. Execute. Besides the existing report outputs, look beside the input CSV (or
   in your configured output directory) for `<stem>_QPRF_ai_evidence.csv`.
4. The new CSV should contain one data row for the selected original chemical,
   with these five columns: `source_row`, `MoleculeID`, `ai_packet_status`,
   `ai_packet_sha256`, `ai_packet_json`. JSON is inside a quoted CSV cell; open
   with a CSV-aware application. It may contain quoted commas and escaped
   newlines. Do not split lines/commas manually.
5. Expect `prepared` for an in-bounds packet; a lowercase 64-character SHA-256;
   `schema=qprf.ai.packet.v1`; and `preparation_only=true`. All selected endpoint
   records belong to this single packet. Offline shared observations should be
   an empty array. No API key, model or Python installation is involved.

If a node fails, retain the first failing node's name/path and complete error
message. A missing API key is not a valid reason for this build to fail.

The next development step waits for this native import/execution check. Java
expression and XML/graph checks run during authoring do not establish native
KNIME or headless acceptance.

## Follow-up regression checks

- Set preparation to **off**, use a fresh output directory or check timestamps,
  and rerun: standard reports should complete without a new AI evidence CSV.
  An old CSV is deliberately not deleted by switching preparation off.
- Compare **combined** and **separate**: each input source row should still have
  one chemical packet, independent of how many PDF files are produced. Raw
  facts, sorted source records and the packet hash should remain the same for
  identical input/evidence. PDF byte identity is not required.
- Then test **online + prepare**: existing PubChem lookup/cache settings still
  govern retrieval. The packet adds endpoint-relevant observations with all 53
  raw source fields, even when the report selects fewer displayed entries.
  Source entries are not independent-study counts. Retrieval timestamps/cache
  metadata remain in the payload, so its hash can change after a refresh.
- Test **all** input rows: duplicate MoleculeID labels must remain separate by
  original `source_row`. A blocked/oversized packet has no partial payload;
  report execution waits for the requested sidecar writer to finish. A writer failure is visible rather than silently skipped.

## Root variables and eventual OPERA invocation

The development build adds a String root variable `llm_mode`:

| Value | Behavior |
| --- | --- |
| Blank | GUI choice when using the form; otherwise `off` |
| `off` | Standard reporting, no AI evidence export |
| `prepare` | Export local evidence packets; no inference |
| Any other value | Explicit unsupported-mode error |

For the existing caller argument list, append
`-workflow.variable=llm_mode,prepare,String`.
Use the development archive as the workflow file. This documents the caller
contract; batch/headless and end-to-end OPERA execution have not been accepted.
Do not put API keys into this variable or command-line arguments. Provider
credentials are not implemented or required in dev.1.

The deterministic renderer and scientific content library are retained from
4.6.0, including their existing report footer labels. The new preparation layer
is identified as 4.7.0-dev.4 in its packet and development metadata.

Approximate testing-only neighbor SMILES may be used to check software paths.
They cannot establish valid neighbor identity, chemical read-across, mechanistic
agreement or scientific quality of a future LLM interpretation.

## Revision 3 configuration repair

Revision 2 stopped at node 47002 with No such column: ai_endpoint_json.
Revision 3 creates all five new packet columns rather than attempting to replace
absent columns. It also replaces the existing joined source array and normalizes
the existing mode variable. Import this archive separately and reset/execute
with prepare selected and Change enabled. No API key or Python is required.
The earlier report_path warning is downstream of the blocked report table;
report renderer settings have not been changed. Native rerun is still needed.

## Qualification check for revision 4

The supplied dev.3 export successfully contained the intended five models,
370 valid fact IDs, matching payload hashes and 144 exact mapped input values.
Dev.4 corrects presence classification for transformation=none in BP, MP and
CATMoS. Their transformation facts must now say provided with raw_value none;
VP experimental NaN and CATMoS neighbor NA markers must still be missing_marker.
No LLM calls are enabled. Dev.4 itself still needs native KNIME confirmation.

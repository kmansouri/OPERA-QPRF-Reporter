# Bounded prompts and local response validation

## Run in KNIME 5.4

Select an OPERA prediction CSV and enable **prepare** in Input and options, or set the public root variable `llm_mode` to `prepare`. The workflow writes one row per selected source chemical to both the existing evidence CSV and `<input stem>_QPRF_ai_preflight.csv`. Standard HTML and PDF reports follow the usual writer path. In off mode the workflow bypasses both AI writers. Changing modes leaves earlier output files in place.

The preflight CSV carries `source_row`, `MoleculeID`, `ai_packet_sha256` and `ai_preflight_json`. Parse it with a CSV reader, then parse the JSON cell. A ready record contains a provider-neutral messages object, SHA-256 of its exact compact UTF-8 JSON, UTF-8 byte length, selection counts and the response result. The prompt hash includes the source packet hash and the actual instructions. All selection occurs once per source row before report layout.

## Prompt selection

The complete serialized prompt is limited to 49,152 UTF-8 bytes. The required portion includes every endpoint, the chemical reference, identity, input structure, endpoint type and scope, raw predictions and ranges, experimental values, domain and confidence fields, categorical outputs, units, transformation, reference identifiers and interpretation constraints. Missingness and fact IDs are carried with raw values. If the required portion exceeds the budget, the status is `blocked` and the output contains no partial prompt. The byte cap is independent of any particular provider tokenizer.

Selection orders models by endpoint and first attempts one complete rank-one neighbor group per model. It then interleaves the endpoints' sorted source IDs, considers up to 64 distinct groups and admits up to eight that fit with all retained metadata variants, raw fields, qualifications and endpoint memberships. Remaining space is available for complete neighbor groups in rank order, round-robin across models. Each selected group includes the supplied identity, structure, observed and predicted values, and existing inclusion flags. Every value is copied whole. Counts identify omitted facts and source records. The full evidence CSV is the authoritative source, including records excluded from the prompt.

## Supply a response for validation

With `ai_response_dir` blank (the default), each ready record reports `not_requested`. To validate local responses, set this optional String root variable to the absolute path to a local directory. For source row 1 supply `row_1.json`, and analogously for other one-based input rows. Run once to obtain the prompt hash, then run with the same inputs and settings. A response for another prompt, including a stale packet or selection, fails validation. The local envelope producer binds the hash to the candidate. The hash is an integrity check, not a digital signature or proof of authorship.

Use UTF-8 JSON, at most 16,384 bytes. Each file describes one chemical. Follow the response schema below. The allowed fact IDs and evidence IDs are the projected IDs for that particular endpoint. Text templates use immutable fact placeholders. A future renderer must resolve them from the verified evidence packet and escape raw content in its output context. Validation establishes structural and reference integrity only. A qualified reviewer assesses scientific interpretation.

A missing file, unreadable file, malformed response or rejected claim records the actual outcome in the CSV. Rejected response bodies are not written to that CSV. The workflow continues standard reporting. The dev.5 build makes no model or provider calls, imports no credentials, and adds no generated text to reports. The ordinary report renderer retains the existing scientific library version label.


## Structured response contract

The exact top-level keys are `schema_version` (equal to `qprf.enrichment.1`), `chemical_ref`, `prompt_sha256`, `sections` and `unresolved_questions`. Include each projected endpoint exactly once. Each section has `endpoint` and one to three `paragraphs`. A paragraph has `text_template`, `fact_ids`, `evidence_ids`, `claim_kind` and `limitations`. Claim kinds are `interpretation`, `evidence_context` and `limitation`. Cite one to twelve unique projected fact IDs per paragraph and up to twelve projected evidence IDs. Evidence context requires at least one source. The set of `{{FACT:f_...}}` placeholders must exactly match the paragraph's fact IDs for that endpoint. Include one to four nonempty limitations and up to four unresolved questions. Use JSON arrays for all lists.

A paragraph template is limited to 1,800 UTF-16 code units and to 640 Unicode code points after replacing each placeholder with “source value”. Each limitation or question is limited to 240 code points. Markup, URLs, raw numerals (including those revealed by Unicode compatibility normalization), recognized unit literals, unsafe controls, duplicate JSON keys, unexpected fields and unknown or cross-endpoint references are rejected. Use plain language around immutable placeholders. A successful result includes `status=accepted` and escaped `validated_content`; this is a structural check intended for later rendering and scientific review. Responses are UTF-8 without a BOM.

The validator checks shape, bounds, references and lexical protections. It does not certify scientific claims, material-form correspondence or the adequacy of a salt-policy limitation. These require further scientific and rendering acceptance.

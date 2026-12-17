# OPERA QPRF Reporter 4.7.0-dev.11

Import the workflow in KNIME Analytics Platform 5.4. In **Input and options**, select the OPERA prediction CSV and the report options. Leave the root variable `llm_mode` blank to use the form selection.

**Optional AI interpretation** defaults to **off**. Choose **prepare** to export local evidence and inspect the prompt. Choose **online** and execute to request an interpretation from GroqCloud using `openai/gpt-oss-120b`. PubChem retrieval uses the independent `internet_mode` setting.

When the first selected chemical is ready, enter your Groq key in **QPRF | Groq API key**. Selecting **OK** sends the selected evidence to Groq for the ready chemicals in this execution. The workflow holds the key in memory and uses it in the HTTPS authorization header. Selecting **Cancel** skips the provider and continues standard reporting. The masked prompt requires the KNIME desktop workbench.

The `*_QPRF_ai_preflight.csv` file records the provider outcome and any accepted paragraph templates. Each numeric fact in paragraph text uses a placeholder bound to a supplied fact ID. Limitations and unresolved questions use qualitative prose. Endpoints with no evidence IDs permit interpretation and limitation claims with empty evidence lists. The KNIME renderer adds accepted, row- and endpoint-matched reviews to section 7 in HTML and PDF. It fills fact placeholders from the saved prompt. A failure, rejection or cancelled key entry leaves the standard assessment available.

Validation checks the response structure, references and protected values. Review the scientific interpretation against the evidence before using generated text in a report.

For supported continuous endpoints, KNIME computes descriptive comparisons from retained, eligible observed/stored neighbor pairs. They include mean absolute error, the largest individual contribution, a sensitivity calculation and, when available, a uniquely identified reversal in observed and stored ordering. The original neighbor set and OPERA prediction remain authoritative. A request-specific short ID maps back to each canonical fact before validation. Prose is a draft for scientific review.

For a uniquely identified largest neighbor error with a retained comparison after exclusion, the review binds the before-exclusion maximum, excluded neighbor rank and after-exclusion maximum to distinct calculated facts. Section 7 uses KNIME's comparison sentence. An incompatible comparison is rejected.

CATMoS Figure 2 draws a blue whisker between the two reported experimental LD50 bounds for the target or any of the five neighbors. Exact observations use a blue dot. One-sided limits keep their printed qualifier and missing values have no mark. The target prediction range uses a separate orange bar.

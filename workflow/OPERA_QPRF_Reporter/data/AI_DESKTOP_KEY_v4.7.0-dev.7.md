# Enter your Gemini key in KNIME

Import the dev.7 workflow in KNIME Analytics Platform 5.4. Open **Input and options**, choose your prediction CSV and **online** under **Optional AI interpretation**, then apply the settings and execute. The public root variable `llm_mode` should be blank when using the form.

When the first chemical is ready to send, KNIME displays **QPRF | Gemini API key**. Enter your own Gemini API key in the masked field and select **OK**. This authorizes the fixed Google Gemini endpoint to receive the selected evidence for each ready chemical in that run. **Cancel** skips Gemini for the whole run and continues standard reports. One prompt covers all selected rows and endpoints. Running a reset workflow starts a fresh credential session. In **off** and **prepare** mode the workflow skips the key prompt. Use **prepare** to inspect the evidence first.

The workflow holds the key in execution memory. The key has no KNIME column, flow variable, workflow setting, or disk storage field. Saving, exporting, or sharing the workflow carries no key from the masked prompt. The key is used in the HTTPS request header. Google responses pass the dev.6 validator. The preflight CSV records the outcome and accepted content, and standard HTML/PDF reporting continues on cloud failure. Scientific review of a live response remains pending.

For unattended KNIME batch or OPERA launches, supply `QPRF_GEMINI_API_KEY` in the child process environment when online mode is selected. Without it the online result records `skipped / missing_credential`. The desktop prompt is independent of this batch credential. The reporter uses the existing KNIME Java Snippet feature and the bundled desktop UI. No additional installation is needed.

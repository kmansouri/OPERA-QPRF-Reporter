Historical development record. This is not the current setup or acceptance status; see README.md and VALIDATION.md.

OPERA QPRF Reporter4.3.13 — native report-capture recovery
Target: KNIME Analytics Platform5.4
Scientific content library:4.3.12

This is the replacement for4.3.12. Import as a fresh workflow and configure the usual OPERA CSV. The input options, command-line variables and output locations are unchanged.

The complete native reporting subtree has been restored to the implementation that produced the user's working4.3.11 PDFs. This reverses the four4.3.12 native layout/fragment changes. It restores native TableView66, the original TextView50 prefix-only fragment, original chart/caption layout and original heading transformations.

The improved4.3.12 content remains: target/neighbor figure commentary, actual response comparisons, dominant positive/negative errors, cancellation explanation, all-record/retained statistics labels, CATMoS interval/boundary interpretation and shortened neighbor text. No prediction, statistical or chemistry calculation is changed.

Layout scope
Styled HTML retains its width-controlled domain table. The PDF uses the known-working native Table View layout; its new column-width and compact chart changes are deferred. Stability of report capture takes priority for this repair. Global page numbers and cross-component PDF links are not introduced.

Error interpretation
The reported Component Output failure occurs during native report creation. The supplied console excerpt does not contain the exact underlying rendering exception, so no individual setting is asserted as a proven root cause. The downstream active-scope loop error is addressed by restoring report capture, not by adding loop rewiring. Existing-output and timings overwrite messages are warnings.

Validation
See VALIDATION_SUMMARY.json. The native reporting files are compared byte-for-byte with4.3.11 and the enhanced4.3.12 narrative/figure pipeline is checked through the restored fragments. There is no native KNIME runtime in the authoring environment; import, PDF capture and timing of this exact build require a local test.

Acceptance check
Import4.3.13 as a new workflow, select the same CSV and run the offline separate-report case first. Confirm both BP HTML and PDF are written and that execution continues to the remaining models. Then verify Section4 commentary and a combined report. Existing output files can be overwritten normally.

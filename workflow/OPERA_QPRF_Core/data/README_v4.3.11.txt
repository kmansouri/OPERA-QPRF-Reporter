Historical development record. This is not the current setup or acceptance status; see README.md and VALIDATION.md.

OPERA QPRF Reporter 4.3.11 — case-specific AD and confidence interpretation

Target: KNIME Analytics Platform 5.4, using the existing native/community nodes.
The OPERA prediction CSV remains the only required data input. No scripting
environment, new API key, online request or LLM is required for these changes.

WHAT TO LOOK FOR
Section 2 now explains binary AD, local coverage and confidence individually,
then gives a case-specific reading of their actual combination. A favorable
binary flag does not hide weak local evidence; better coverage does not imply
the model predicts that region accurately. The text explains confidence's
model/version-specific components and positive meaning rather than only what
the score is not. Some index calculations share inputs.

The overall assessment uses the already computed retained neighbor evidence:
zero, one and multiple exact pairs; target/repeated-record exclusions; MAE,
RMSE and bias for continuous endpoints; class agreement for ReadyBiodeg.
It retains CATMoS categorical/range-boundary context and BP/MP phase-order
warnings. No retained subset is claimed to reconstruct OPERA confidence or
to establish independent target validation.

MODEL AND VERSION CONTEXT
All 14 covered families have an offline reference profile. Historical QMRF
definitions are distinguished from documented OPERA 2.9.6 implementation
behavior. A filename containing OPERA2.9 does not verify patch 2.9.6. The
reporter preserves the exported indices and never recomputes OPERA AD/confidence.
Confidence below/at/above 0.5 describes position on its 0-to-1 scale, not a
new universal calibrated acceptance threshold. Local guidance and CATMoS
reference operating rules retain their model/version qualifications.

PERFORMANCE SCOPE
The new synthesis adds five scalar text expressions in the existing report
assembly node. The compact neighbor diagnostic node remains at 99 expressions.
There are no new readers, joins, nodes, report captures, network requests or
RDKit/descriptor calculations. The removed runtime salt analysis remains
removed. Native elapsed time must still be compared on your installation.

RUN AND REVIEW
Import this .knwf as a new workflow in KNIME 5.4. Use the same main-canvas
input options or the existing command-line variables. Reset/run a familiar
input, inspecting Section 2 and Section 7 in separate and combined reports.
For caffeine, BP should connect favorable indices with two retained pairs;
CATMoS should retain its single-pair limitation and category-boundary context.
Original values, figures, units and per-model distinctions should remain intact.
The earlier propantheline/protheobromine examples are included as synthetic
logic-test patterns, not regenerated OPERA predictions.

COMMAND LINE — UNCHANGED INTERFACE
"C:\KNIME\knime.exe" -nosplash -application org.knime.product.KNIME_BATCH_APPLICATION -workflowFile="C:\workflows\OPERA_QPRF_Reporter_KNIME54_v4.3.11.knwf" -reset -nosave -workflow.variable=opera_csv,"C:\data\example_OPERA2.9Pred.csv",String -workflow.variable=internet_mode,offline,String -workflow.variable=report_layout,combined,String

EDITING
The reference profiles are in data/assets/ad_confidence_profiles_v4.3.11.csv
and .json. They document sources and behavior; they are not an additional
runtime rule-table reader. Operative definitions are in nodes 32/313/314,
with the five scalar synthesis expressions in node 6002. Edit the native
settings through KNIME and recheck the relevant cases when changing rules.
See AD_CONFIDENCE_INTERPRETATION_v4.3.11.json and VALIDATION_SUMMARY.json.

VALIDATION BOUNDARY
Reference-executed serialized expressions, Java expression compilation and
static graph/archive checks are separate from native KNIME execution. Final
PDF/HTML layout, combined execution and timing require a native run of this
exact version. This build is for the next report review before publication.

Reporter/scientific interpretation library: 4.3.11.
Base offline catalogue: 4.3.4; source QMRF/model versions remain historical.

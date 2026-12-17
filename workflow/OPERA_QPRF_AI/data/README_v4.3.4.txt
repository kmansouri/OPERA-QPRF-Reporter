Historical development record. This is not the current setup or acceptance status; see README.md and VALIDATION.md.

OPERA QPRF Reporter 4.3.4
Target: KNIME Analytics Platform 5.4

INPUT AND OPERATION
Import the .knwf as a new workflow. Use the existing root input component for a graphical run, or the existing CLI flow variables. The only required data input remains the OPERA prediction CSV. Original output destinations, separate/combined grouping, automatic model selection and the online/offline switch are retained.

OFFLINE CONTENT CORRECTIONS
Applies to all 14 model families with bundled QMRFs: AOH, BCF, BioDeg, BP, HL, KM, KOA, Koc, LogP, MP, ReadyBiodeg, VP, WS and CATMoS.

The release fixes exact-versus-experimental numeric comparison and conditional constraint explanations; identifies target matches, repeated identical neighbor records and conservative sensitivity diagnostics; emphasizes individual discrepancies when only one exact pair is available; improves supplied-structure provenance and unit explanations; and adds offline software/model catalogue information.

The filename's OPERA label is inferred evidence only, even when it contains a full patch number. Model catalogue generation, historical software documented in the QMRF, exact execution declarations, QMRF document metadata and reporter/reference-library versions are kept distinct. The bundled reference snapshot is not proof of the version that generated an archived prediction. Source catalogue discrepancies are documented instead of imported as new class codes or kinetic conversions.

PERFORMANCE SCOPE
One native Expression node checks at most five existing neighbor records per model. No additional RDKit descriptors, fingerprints, structural similarity, molecular features, network calls, readers, joins or loops are added. Existing RDKit structure drawing, cache and SVG figure calculations remain unchanged. Physical-scale response bands use only the existing numeric range values for verified log10 endpoints; CATMoS retains linear mg/kg and ambiguous KM is not back-transformed.

NEIGHBOR EVIDENCE
All original exported ranks and all-record metrics remain available. Added counts refer to exact exported identifier/SMILES keys, not independently verified unique chemicals. The sensitivity summary excludes target identifier/exact supplied-SMILES matches, repeated identical records and unidentifiable records; different observed-response records remain distinct. It is not independent validation. Signed discrepancy and bias retain the original predicted-minus-observed convention.

REPORTING
The existing native HTML/PDF capture and Section 4 figure insertion are retained. New evidence text is shared by both report formats. The Section 6 subheading has explicit sizing, and Section 3 starts on a fresh printed page to avoid the previously observed late-page table start. No expert interaction or new required inputs are introduced.

VALIDATION
See VALIDATION_SUMMARY.json and LIGHTWEIGHT_OFFLINE_UPDATE_v4.3.4.json. Reference expression tests cover all 14 families and numeric, missing, censored, categorical and identity edge cases. They are not a full KNIME/CEF execution or a native performance benchmark; the build environment has no complete KNIME installation. QMRF PDFs and historical validation values are unchanged. Older README and baseline validation files are retained as development history.

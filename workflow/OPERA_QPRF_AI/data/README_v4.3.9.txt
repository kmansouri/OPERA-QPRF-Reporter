Historical development record. This is not the current setup or acceptance status; see README.md and VALIDATION.md.

OPERA QPRF Reporter 4.3.9 — first incremental salt-aware update

Target: KNIME Analytics Platform 5.4, native and existing community nodes.
Reporter/scientific content version: 4.3.9. Base reference catalogue: 4.3.4.

What changed
- Recognize supplied SaltIndex/Salt_info and supported provenance/status aliases
  through the existing query and neighbor mapping tables.
- Explain verified OPERA 2.9.6 salt-input capabilities for LogP, MP, BP, VP, WS
  and CATMoS, while distinguishing that reference from an archived run's actual
  executable/model inputs. Other endpoint policies remain explicitly unverified.
- Separate exported CAS/DTXSID correspondence from parent-SMILES/full-InChIKey
  structure correspondence. Parent/structure equality alone no longer causes
  automatic target-match exclusion.
- Preserve available salt evidence in repeated-record keys and flag conflicting
  metadata. Same parent graphs can correspond to different or unresolved forms.
- Add compact policy and exported-evidence text in Section 6 of HTML and PDF.
- Preserve original OPERA predictions and the full-record residual arithmetic.
  Reporter-derived sensitivity counts/statistics may intentionally change where
  the previous identity assumptions were too broad.

Recognized optional salt columns
Target: SaltIndex, Salt_index, Salt_info or SaltInfo; endpoint-prefixed forms
such as LogP_SaltIndex and MP_SaltIndex are also recognized. Neighbor metadata
can use the recognized model prefix followed by _SaltIndex_neighbor_1 through
_5 (Salt_info aliases are supported). VP/WS recognize their existing LogVP /
LogWS prefixes; CATMoS also recognizes unprefixed SaltIndex_neighbor_1..5.
Optional source/status names use SaltIndex_source / SaltIndex_status, with the
same supported model-prefix and neighbor-suffix conventions. Preserve these as
exported code/provenance fields rather than converting them to measured data.
The mapping CSVs contain the exact normalized aliases. Missing columns remain
supported. Zero is not automatically a verified no-salt code.

What is preserved
The input component, CLI variables, automatic model selection, combined/separate
reporting, output paths, offline/online gates, figures, local RDKit depiction
cache and serialized report-capture sequence are retained. No new nodes,
readers, joins, loops, network calls or chemistry calculations were introduced.

This increment does not yet add a shared online cache, external-study retrieval
or an LLM connection. The existing input options remain unchanged.

How to test
Import this archive as a separate/new workflow in KNIME 5.4. Run a known OPERA
CSV in offline mode using the existing controls. Compare target values, Section
4 neighbor identity/sensitivity notes and Section 6 salt evidence with 4.3.8.
Then test an actual full-output CSV containing SaltIndex if available. Missing
salt columns remain supported; missing/unverified zero values must not be read
as proof of a salt-free substance. Current recognized aliases and provenance
are documented in the bundled salt-policy/update records.

Validation boundary
The authoring environment can inspect XML, graph dependencies and actual
serialized expressions using reference fixtures. It does not contain a full
KNIME 5.4/CEF runtime. A native import, execution and final pagination check of
this exact version remains necessary. See VALIDATION_SUMMARY.json for checks.

Known inherited issue
The earlier five combined examples displayed an input basename different from
their output/audit stem. This increment does not claim to resolve that source-
file correspondence issue. Use a fresh reset run and retain any renaming map.

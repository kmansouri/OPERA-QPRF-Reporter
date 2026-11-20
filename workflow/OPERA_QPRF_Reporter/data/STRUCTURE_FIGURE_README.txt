OPERA QPRF Reporter v4.3.3

Local molecule drawings use the input SMILES and RDKit 2D depiction through native KNIME nodes. No Python, R, Java or JavaScript script nodes are present. Install the KNIME5.4-compatible RDKit extension and KNIME SVG Support once; subsequent offline runs need no internet.

The supplied SMILES are not automatically treated as the executed QSAR-ready structures. Export those explicitly from OPERA when available. Invalid/missing input drawings must be reviewed; numerical evidence remains available even when a structure is absent.

CATMoS LD50 is displayed and plotted in mg/kg on a LINEAR axis. Other endpoints retain their documented exported scale. Only exact finite observations are plotted as experimental points; censored/interval observations remain text. The capped target bar is the exported range, not an assumed 95% prediction interval.

Native HTML and PDF share the same vector figures. Their figures are appended as one native report page per model, so combined reports retain every model figure. Styled HTML retains the figures with the nearest-neighbor section.

Native report order (4.3.3): component 460 Sections 1-4 -> existing model figure report loop -> component 13450 Sections 5-8. Final Report Concatenate 13451 feeds both native writers. Keep each report component layout complete when editing its views.

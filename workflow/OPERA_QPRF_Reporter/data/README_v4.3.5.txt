Historical development record. This is not the current setup or acceptance status; see README.md and VALIDATION.md.

OPERA QPRF Reporter 4.3.5: target-structure dependency hotfix

Import as a new workflow and use the same input settings as before.

Version 4.3.4 incorrectly referenced figure_smiles_0 in the parallel chemical-rationale branch. That column is available only in the figure branch until stage 15 joins the results. Version 4.3.5 moves the target-structure presence paragraph to that existing merge point. Its scientific wording and conditional behavior are retained.

The neighboring structure columns figure_smiles_1..5 already originate upstream and remain valid in the neighbor interpretation branch. No branches are serialized or rewired. No nodes, joins, reads, loops, RDKit calculations or network calls are added. All v4.3.4 offline corrections, metadata, figures and writer destinations are retained.

The exact executed OPERA build remains distinct from filename inference and bundled reference information. The reporter is version 4.3.5; the scientific/reference library remains version 4.3.4.

Validation includes the actual root branch topology, upstream column definitions and preservation, relocated expression behavior across all 14 covered models, archive integrity and preserved output wiring. No complete KNIME/CEF runtime is available here, so a full native execution is not claimed.

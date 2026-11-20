# Third-party and source notices

The reporter imports OPERA prediction outputs; it does not recompute the OPERA QSAR models.

## OPERA and reference documents

- [OPERA source/models](https://github.com/NIEHS/OPERA) and [v2.9.6 reference release](https://github.com/NIEHS/OPERA/releases/tag/v2.9.6)
- [OPERA publication](https://doi.org/10.1186/s13321-018-0263-1)
- [QSAR-ready publication](https://doi.org/10.1186/s13321-024-00814-3)

QMRFs, endpoint catalogues, selected-descriptor documentation and derived interpretation tables retain their source identities, historical versions and hashes in the workflow data area. Reporter/library version is 4.3.16; the base reference catalogue remains 4.3.4. The [OPERA license](https://github.com/NIEHS/OPERA/blob/master/LICENSE) does not by itself assign a license to separately authored reporting-workflow material or override third-party document attribution.

## KNIME and extensions

KNIME Analytics Platform and compatible extensions are installed separately. This package redistributes workflow settings and source documents, not KNIME binaries, extension installers, RDKit binaries or a Python runtime. See [Installation](docs/INSTALLATION.md) for the required providers/features and their applicable terms.

## PubChem

Optional online mode retrieves qualified identity/property context from PubChem. Different contributors can underlie returned records. Computed properties do not become experiments or OPERA feature values. Live LLM/literature/endpoint-study retrieval is not shipped in this release.

## Public example copies

Five current offline v4.3.16 PDFs and one clearly labeled earlier v4.3.15 online example are supplied. Public copies remove local input directories and PDF metadata while retaining scientific text, graphics, source basenames and source URLs. Original/public hashes and modifications are documented in [example provenance](examples/PROVENANCE.json). The one-row input is reconstructed from a historical parsed-row audit, not the original current export or a new OPERA calculation.

## Repository license and attribution

Preserve the existing repository `LICENSE`, contributor attributions and any additional citation authors when applying the kit. No replacement license, software DOI, copyright assignment or actual publication date is invented here.

# Third-party notices and provenance

## Scope of the repository license

The maintainer selects the license for contributed workflow configuration and repository documentation in the root `LICENSE`. This does not relicense separately owned QMRFs, reference data, dependencies, publications or online services. Preserve their existing attribution and applicable notices. The publishing kit does not make a legal determination about each material's redistribution terms.

## OPERA and QMRFs

This workflow consumes OPERA output; it does not redistribute or execute OPERA itself. The upstream project is [kmansouri/OPERA](https://github.com/kmansouri/OPERA), whose repository license is MIT. Cite the relevant model publications as well as this workflow when reporting scientific results.

Fourteen source QMRFs are preserved in `workflow/OPERA_QPRF_Reporter_NoPython/data/assets/qmrfs/`: `AOH.pdf`, `BCF.pdf`, `BiodegHL.pdf`, `BP.pdf`, `HL.pdf`, `KM.pdf`, `KOA.pdf`, `KOC.pdf`, `LogP.pdf`, `MP.pdf`, `RBiodeg.pdf`, `VP.pdf`, `WS.pdf` and `CATMoS.pdf`. Their model-specific source references, document versions and SHA-256 values are recorded in `model_metadata.csv` and `asset_manifest.json`. Preserve those records and any notices in the PDFs when distributing them. Inclusion does not assert that historical definitions and validation statistics match a later executing model bundle.

## Chemical reference context and PubChem

Bundled reference context retains its source/provenance fields in the workflow assets. Online mode may retrieve additional PubChem identity/properties and records the resulting acceptance/provenance status. Fetched reference information is supplementary; it is not automatically verified executed structure or independent experimental validation. Applicable source/service terms remain with their providers.

## KNIME and community dependencies

KNIME Analytics Platform and its core/base, Expressions, Views, Reporting, Java Snippet infrastructure, Quick Forms, JSON and REST extensions are installed separately. The workflow also depends on the Vernalis community extension. This repository does not include their installers, plugin JARs or platform binaries; their licenses and notices remain applicable to those components. See [installation](docs/INSTALLATION.md).

## Publication-only packaging changes

The publication copies omit the unused `data/reference_documents/OPERA_regulatory_confidence_guidance.pdf` presentation and replace absolute development-machine paths in historical build provenance with portable labels. The presentation is not read by runtime nodes or report bibliography logic. Its exclusion avoids treating an unnecessary slide deck as required distributable model documentation.

Original archive hashes and publication-copy hashes are recorded separately by the publishing package. Node settings and required scientific model assets are preserved; refreshed manifest hashes describe the publication copy. Do not substitute an original archive's checksum for a differently packaged publication file.

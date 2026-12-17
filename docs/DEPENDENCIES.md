# AI workflow dependencies

## Reporter 4.7.0-dev.11

The saved reporter contains 792 native node settings and nine component settings. Its node headers identify the following providers. KNIME needs these providers when importing the complete workflow, including nodes whose execution depends on the selected mode. The machine-readable inventory gives the node counts and feature IDs present in those headers. [Dependency CSV](dependencies.csv)

| Function | Provider bundle |
| --- | --- |
| Tables, files, loops and component I/O | `org.knime.base`, `org.knime.core` |
| Expressions | `org.knime.base.expressions` |
| String Manipulation, Rule Engine and the two Java Snippets for AI validation and rendering | `org.knime.jsnippets` |
| Input form and flow control | `org.knime.js.quickforms`, `com.vernalis.knime.flowcontrol` |
| Parsing supplied SMILES, handling molecules and rendering structures | `org.knime.chem.base`, `org.rdkit.knime.nodes`, `org.knime.ext.svg` |
| Tables, text, images, charts and native report output | `org.knime.base.views`, `org.knime.reporting2` |
| PubChem requests and JSON processing | `org.knime.rest`, `org.knime.json` |

## Document investigation companion 0.2.0

The companion uses Table Creator from KNIME Base and a Java Snippet that calls the validator JAR bundled inside its workflow data area. The KNIME runtime executes the imported companion. A JDK is needed to rebuild the JAR from source. [Companion build and usage guide](../tools/ai/investigation/knime-companion/README.md)

The earlier inventory of 490 native node settings and four component settings applies to reporter 4.2.1. [Archived dependency inventory](https://github.com/kmansouri/OPERA-QPRF-Reporter/blob/22eacefd47226eb97f51e4732e77825f54644ad1/docs/DEPENDENCIES.md)

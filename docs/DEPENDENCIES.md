# Verified dependencies

For Core 4.7.0-rc.1, install the providers in the [installation guide](INSTALLATION.md#platform-and-extensions). The release candidate uses the Java Snippet extension for Section 7, KNIME Base Chemistry Types & Nodes and the RDKit nodes for depicting supplied structures, and KNIME SVG support. The bundled `data/build_manifest.json` records the candidate graph counts and file digests.

## Historical workflow inventory

Derived from the saved workflow factories/bundle headers. All are required even offline.490 native nodes plus4components=494settings. Historical header versions are not an installer lockfile.

| Extension | Exact bundle(s) | Native nodes | Purpose |
|---|---|---:|---|
| KNIME Analytics Platform core and Base nodes | `org.knime.core; org.knime.base` | 170 | CSV I/O, transformations, joins, loops, component I/O, formatting, timing |
| KNIME Java Snippet / String Manipulation and Rule Engine nodes | `org.knime.jsnippets` | 234 | 207 data String Manipulation, 4 variable String Manipulation, 23 Rule Engine nodes; no Java Snippet script node |
| KNIME Expressions | `org.knime.base.expressions` | 40 | Native multi-output Expression nodes |
| KNIME Views | `org.knime.base.views` | 31 | 20 Text Views, 9 Table Views, 2 Bar Charts |
| KNIME Reporting | `org.knime.reporting2` | 3 | Report Template Creator, Report HTML Writer, Report PDF Writer |
| KNIME JSON-Processing | `org.knime.json` | 4 | String to JSON and JSON Path inside optional online branches |
| KNIME REST Client Extension | `org.knime.rest` | 2 | GET Request inside optional online components |
| KNIME Quick Forms | `org.knime.js.quickforms` | 4 | Legacy File Upload and Value Selection input nodes |
| Vernalis KNIME Nodes (Flow Control) | `com.vernalis.knime.flowcontrol` | 2 | Flow Variable Value IF Switch and End IF for GUI/CLI routing |

Feature-group IDs are exact where present in the saved headers:

- KNIME Analytics Platform core and Base nodes: `org.knime.features.core.feature.group; org.knime.features.base.feature.group`
- KNIME Java Snippet / String Manipulation and Rule Engine nodes: `org.knime.features.javasnippet.feature.group`
- KNIME Views: `org.knime.features.base.views.feature.group`
- KNIME Reporting: `org.knime.features.reporting2.feature.group`
- KNIME Quick Forms: `org.knime.features.js.quickforms.feature.group`
- Vernalis KNIME Nodes (Flow Control): `com.vernalis.knime.feature.feature.group`

Expressions, JSON and REST headers omit feature IDs. Resolve these through exact bundle names and KNIME missing-extension installation rather than claiming a tested installer manifest.

Historical development record. This is not the current setup or acceptance status; see README.md and VALIDATION.md.

# Native JSON traversal correction

The serialized v4.5.1 parser requested `String` outputs for Section, Information and Reference objects. The official KNIME JSON Path implementation converts such results using Java `toString()`. The default JsonSmart ordered mapper creates `LinkedHashMap` objects; their text uses `key=value` notation. The next fail-soft String to JSON conversion therefore loses the child objects while scalar CID validation can still succeed.

The repair requests native `Json` collections, ungroups typed objects and feeds them directly into JSON Path. Complete Information, value and citation data become String through the same native String Manipulation pattern already used for live HTTP JSON bodies in the working workflow. An explicit column filter removes all remaining JSON and collection helpers before native Expression nodes. No new node factory, script node, HTTP request or interpretation rule is introduced.

Official source inspected:

- [KNIME multi-output JSON Path](https://raw.githubusercontent.com/knime-oss/knime-json/releases/STS/org.knime.json/src/org/knime/json/node/jsonpath/multi/JSONPathNodeModel.java): String conversion at lines 274–282 and 347–348; native Json conversion at lines 339–340 and 377–386.
- [JsonPath default provider](https://raw.githubusercontent.com/json-path/JsonPath/master/json-path/src/main/java/com/jayway/jsonpath/internal/DefaultsImpl.java): JsonSmart is the default.
- [JsonPath 2.9.0 JsonSmart provider](https://raw.githubusercontent.com/json-path/JsonPath/json-path-2.9.0/json-path/src/main/java/com/jayway/jsonpath/spi/json/JsonSmartJsonProvider.java): the default mapper is `DEFAULT_ORDERED`.
- [JsonSmart ordered mapper](https://raw.githubusercontent.com/netplex/json-smart-v2/master/json-smart/src/main/java/net/minidev/json/writer/DefaultMapperOrdered.java): objects are created as `LinkedHashMap`.

Authoring validation passed 31 request fixtures, including the actual aspirin response with 57 evidence rows and 15 references. Actual saved String Manipulation expressions compiled for 193 record cases. Separate checks preserve all 27 long-evidence and 15 reference fields, find no JSON at native Expression inputs, and confirm that the other 32 workflow graphs are unchanged.

The exact KNIME 5.4 source branch could not be retrieved; the inspected KNIME source is its official STS branch. These are source, serialization and reference-expression checks, not an installed KNIME execution or proof of rendered output. Original source payloads and detailed fixture outputs remain authoring artifacts and need not be embedded in the workflow.

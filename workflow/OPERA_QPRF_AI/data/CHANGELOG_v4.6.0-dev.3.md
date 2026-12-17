Historical development record. This is not the current setup or acceptance status; see README.md and VALIDATION.md.

# OPERA QPRF Reporter v4.6.0-dev.3

This development candidate corrects issues found in the supplied native
v4.6.0-dev.2 caffeine audit CSV. The native PDFs already confirm the preceding
estimated-origin and annotation-order fixes.

## Corrections

1. Both structured-observation and provider-request CSV writers now use the
   existing native ALWAYS quote mode. The preceding IF_NEEDED mode did not quote
   multiline JSON cells lacking a comma. Standard readers therefore split 39 of
   86 logical annotation records in the supplied observation export. Values,
   line breaks, quote escaping, encoding, headers and output paths are retained.
2. All explicit structured DOI/PMID anchors participate in ambiguity checks.
   Sentence punctuation matching one anchor no longer creates a false conflict.
   Recognized DOI/publisher URL query routing is excluded from a DOI identity.
   Distinct anchors remain ambiguous; bare DOI punctuation is not blindly
   stripped. These are source-work identifiers, not verified independent studies.
3. Literal pressure mentions retain a full source scientific-notation token,
   including '9.0X10-7 mm Hg'. No arithmetic, unit conversion, measurement
   verification or compatible-condition claim is introduced.

The public observation field set remains 53 columns. Read the actual CSV header
names: the configuration inclusion-list order is a field inventory and does not
promise physical column order. Original raw source cells remain unchanged.

## Evidence from the supplied native dev.2 run

The five PDFs correctly qualify the extrapolated VP entry as estimated/computed
with origin unestablished and restore the original CATMoS annotation order.
Their original scientific content and core figures match the comparison reports.
Minor reference/paragraph page continuations remain for later presentation work.
The request CSV is valid: three PubChem annotation groups were delivered from
cache, and EPA was disabled. These are outcomes, not four network requests.
Earlier roughly 120-second expression stalls did not recur in these timings;
individual node work is not whole-workflow elapsed time.

A separate recovered observation CSV is a quote-only repair of this supplied
dev.2 export: 86 source annotation records by 53 fields, with every decoded cell
preserved. It does not apply dev.3 identifier or pressure-fragment corrections,
and it is not a native dev.3 rerun. Records are not verified measurements or
independent experiments. The original attachment is unchanged.

## Preserved behavior and limits

EPA credentials, disabled-by-default setting, fresh-only acquisition and absence
of a persistent CTX cache remain unchanged. PubChem/cache behavior, GUI, root
variables, OPERA calculations, QMRFs, figures, endpoint maps, selection/caps,
estimated-origin qualification and restored annotation order are unchanged.
The new helpers use an existing native factory; there is no added extension or
scripting runtime. Assays, neighbor enrichment and PubMed/AOP remain later work.

Saved-expression and reference-method regressions pass, including replay of the
86 recovered annotation rows, genuine identifier conflicts and literal scientific
notation. The CSV reference quoting methods round-trip all 4,611 cells including
headers exactly. This is not installed KNIME 5.4 or native dev.3 execution.
Unsupported pressure notation yields no mention rather than a misleading suffix;
the complete original value remains available in the raw source fields.
Authenticated EPA retrieval and native credential handling remain untested.
Training overlap remains unknown without a version-matched reference dataset.

The exact recurring 'Output path must not be blank' message producer is still
unconfirmed. Existing path-variable restorers publish real paths during execution;
the new PDFs show their final destinations resolved. No validation is suppressed.
A red writer node or missing expected output still requires investigation.

## Next native check

Import this candidate and repeat the same five-model run with separate reports,
Online + Reuse and EPA disabled. Retain the new observation/request CSVs, VP and
CATMoS PDFs and timings. Confirm 86 records by 53 fields for this unchanged cached
input, no false ambiguity on the cited VP/LogP/ACS DOI records, and the full VP
pressure literal. A cache refresh or different source payload can change counts.
After this passes, configure the local named EPA credential as described in
CTX_SETUP.md for a separate authenticated integration check. Never put a key in
an audit CSV, PDF, shared workflow or message.

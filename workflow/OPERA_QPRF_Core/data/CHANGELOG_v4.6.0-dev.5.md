Historical development record. This is not the current setup or acceptance status; see README.md and VALIDATION.md.

# OPERA QPRF Reporter v4.6.0-dev.5

This development candidate removes the optional EPA API integration and extends
the existing PubChem environmental-context retrieval. Ordinary report generation
requires no API key, registration or credential configuration.

## EPA-free workflow

The EPA acquisition metanode, three provider-union chains, credential toggle and
rejected-record writer are removed. PubChem evidence/source/request outputs now
feed their existing consumers directly. EPA-only current setup/diagnostic files
and report messages are removed. Versioned historical validation records remain
clearly historical; legitimate EPA scientific references and dormant provider
compatibility inside the validated generic qualifier are retained.

The two remaining evidence exports are `<input-stem>_QPRF_observations.csv`
(53 fields) and `<input-stem>_QPRF_evidence_requests.csv` (13 fields). Their
ALWAYS quoting, original observation fields, DOI/PMID fixes, full pressure
fragments, conservative lineage qualification and restored ordering are kept.
No rejected-record CSV is produced. Existing files from earlier runs are not
deleted, so use a fresh output folder when checking the new release.

## More specific PubChem fate context

The original four request groups and URLs are preserved. Three separately
verified peer sections are added, only for the relevant model selections:

| New section | Models requesting it |
| --- | --- |
| Environmental Fate | AOH, BCF, BioDeg, KM, KOA, Koc, ReadyBiodeg |
| Environmental Biodegradation | BioDeg, ReadyBiodeg |
| Environmental Abiotic Degradation | AOH, BioDeg, ReadyBiodeg |

The broad Environmental Fate / Exposure Summary was already configured for
these seven environmental models. The new sections complement that summary.
BP, MP, VP, LogP and CATMoS retain their original request selections; their
baseline five-model selection, source entries, order and qualifications are
preserved. HL and WS mappings also remain unchanged.

For the seven fate models, selection reserves the first available annotation
from each relevant fate request group, then fills the existing ten-entry limit
in source order. This gives available fate material space alongside property
context; it does not rank study quality. Source leaf headings and complete raw
values/citations remain intact, including descendant headings. These are
request-section-scoped contextual annotations, not verified endpoint values.
No rates, half-lives, ready-biodegradability classes, reactive sites or fish
metabolic pathways are calculated or inferred. The existing KM scale ambiguity
and condition/independence limitations remain explicit.

New-group request statuses distinguish parsed source annotations from a response
with none parsed. Counts describe annotation rows, not studies or independent
measurements. Identity, HTTP, malformed-response and unavailable-source failures
remain distinct. A section heading alone does not establish measured evidence.

## Cache and report behavior

Full heading URLs remain the cache keys. The existing HTTP cache v1 schema,
filenames, Reuse/Refresh/Bypass settings, transport and persistence are unchanged;
new group URLs cannot collide with old group URLs. An old cache can reuse its
old sections and acquire the new sections when the selected models require them.
The additive request manifest revision is v2; the cache is still v1.

Offline retains the short path: no evidence HTTP, cache access or evidence CSV
writes. Online evidence is collected before separate/combined report grouping.
Scientific calculations, OPERA predictions, QMRFs, figures, input GUI and
classification rules are unchanged. All additions use existing native factories;
no new extension, scripting runtime or molecular calculation is introduced.

## Verification and limits

Saved-expression, source-fidelity, selection/cap, cache/schema compatibility,
mode-routing and independent bounded checks pass. The prior native dev.3
caffeine outputs remain the comparison baseline. This candidate has not run in
native KNIME. Actual new-section PUG JSON was unavailable from this execution
environment: official pages and PUG-View documentation verify the headings and
request contract, but page-derived JSON test envelopes are explicitly synthetic,
not live API recordings. Historical real PUG data and synthetic boundary fixtures
exercise the unchanged parser and new status/selection code. A native run must
confirm new-section retrieval, count/group/join ordering and final pagination.

Official PUG-View heading retrieval documentation:
https://pubchem.ncbi.nlm.nih.gov/pcfe/docs/markdown/pug-view.md

Coverage depends on the chemical and source. Returned narratives may contain
measured, estimated or unclear statements; they do not automatically validate
OPERA or establish compatible conditions, independent studies or absence of
training overlap. Minor existing PDF paragraph/reference continuations and the
unconfirmed recurring output-path warning are not addressed here. The earlier
mixed node timings do not establish whole-workflow speed improvements.

See TESTING_v4.6.0-dev.5.md for the remaining native checks.

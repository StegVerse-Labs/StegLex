# StegLex lexicon build 01, and the completeness determination at its head

Muse lane, 2026-12-18. Built under SPEC__STEGLEX__LEXICON__DEVELOPMENT__01
against the corpus as pinned (corpus@5a11de2e, manifest SHA-256 in
FOLD__RECEIPT.json). Discharge artifacts: candidates.json (the candidate
binding set with its evidence, PROPOSED items marked), the admitted delta
in translation/first_form/registry.json (each admission an individual
receipt in admission_receipts, naming its evidence), DETERMINATION.json
(per lesson, per language, gaps named, with the roll-up), and
FOLD__RECEIPT.json (source digests pinned, registry head before and
after, counts).

## What was admitted

34 candidates proposed from the corpus's governed vocabulary. 28 admitted
as native bindings, each on its own receipt: record, pair, chain, act,
receipt, hash, anchor, segment, crossing, key, standing, entry, state,
evidence, rule, table, path, witness, vault, fold, genesis, lane,
chamber, governance, projection, fork, and the phrases anchor chain and
state transition among them. 160 language forms admitted across the six
carried languages, each voted from the aligned corpus and receipted with
its support. fork leaves unbound_surfaces; it is bound now.

Left PROPOSED, counted as unbound: seal (4 occurrences, below the
evidence floor), receipt chain (2), and escrow, attestation, rejoin,
state transition at zero occurrences in the string tables. They are
ecosystem vocabulary the lesson strings do not exercise; rejoin's
exercise stands in the anchor lessons' prose, which this fold does not
cover (bound below).

## The voter, and its cures

First run defects, found by inspection before any carriage: function
words winning languages (Spanish es, French une), one form claimed by
two terms (registro for both record and anchor), inflections splitting
their votes (pavati against pavtyanchi), Japanese substrings carrying
particles (no-ryoushuusho). Voter v2: per-language stopwords, stem-group
voting so inflections vote together, a collision rule (one surface form
serves one TermID per language; the stronger claim wins it), and
particle trimming for Japanese. Spot check after the cures: chain takes
cadena, chaine, catena, keten; pair takes jodi in Romanized Marathi,
which the first run had wrongly given to receipt; receipt takes
pavtyanchi there instead; standing takes posicion, position, posizione,
the status sense the lessons use.

## The determination at the new head

Of 1,375 strings per language, translatable under the mechanism's
restore rule: Romanized Marathi 1,197; Spanish 1,147; French 1,160;
Italian 1,116; Dutch 1,132; Japanese 1,001. Lessons fully translatable:
7, 4, 5, 4, 4, and 3 of 63 respectively. Before this build the same fold
found 10 strings exercising any bound term. The gaps are named in
DETERMINATION.json: the standing unbound census is seal (3 strings) and
receipt chain (2); the largest form gaps are TERM-STANDING in Japanese
(102 strings) and TERM-KEY in Japanese (62), where no admitted form
cleared the evidence threshold and the canonical label does not appear
in the aligned text.

The translation mechanism's own demonstration re-runs clean against the
new registry (exit 0, source digest unchanged).

## Bounds

Single-token and stem-group voting; citation-form normalization is not
attempted (pavtyanchi is admitted as the corpus exhibits it, the
inflected form). Romanized Marathi is the weakest-evidenced language:
its agglutinative forms make token voting noisy, and its admitted forms
stand as corpus exhibits under that stated bound, open to refinement by
a later fold. Phrase language forms were not voted in this pass; the
two admitted phrases carry native bindings only. The anchor lessons
A1 to A8 are Markdown prose, not string tables, and were not folded.
A language form read from the aligned corpus is evidence of that form's
standing in the corpus; the determination claims nothing beyond it.

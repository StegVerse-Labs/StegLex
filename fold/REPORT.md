# StegLex completeness fold, first executed form

Muse lane, 2026-12-18. Tool: fold.py (this directory). Run against the
StegLex registry and translation pipeline exactly as they stand on main
(commit 5a11de2e), over the corpus carried into this repo: the 63 StegLearn
lesson string tables, 1,375 aligned strings in seven languages
(en, mr, es, fr, it, nl, ja).

## Method

The owner's form: decode each resource against the admitted table, re-encode,
compare. Decode is the pipeline's own protect() over the native (en) string.
Re-encode checks the aligned foreign text for the table's admitted form of
each protected term, or for the canonical label where no language form
stands admitted (the label carries over, per the binding rule).

## Results

- Strings folded: 1,375.
- Strings exercising a bound governed term: 10 (21 hits: ALLOW 15,
  FAIL_CLOSED 5, DENY 1).
- Strings aborting UNKNOWN: 8, every one on fork or Fork, the only surfaces
  the registry names as governed-but-unbound.
- Strings in which protect() found no governed form at all: 1,357.
- Re-encode checks generated: 14 per foreign language. Divergences: none.
  The disposition labels carry over literally in all six foreign texts.
  SI's single admitted foreign form (es Superinteligencia) was exercised
  by no corpus string in this pass.

## The finding

The 1,357 is the result, not a pass. The registry's governed set and the
corpus's governed vocabulary barely intersect: the lessons' working terms
are treated as ordinary prose because they are neither bound nor named
unbound. The registry does not know what it does not know, so protect()
alone cannot grade completeness; the candidate harvest is the other half
of the fold.

Candidate rows harvested from the corpus prose (proposals only; a row
binds on admission, never on harvest), top of the list by frequency:
record 394, pair 203, chain 166, act 161, receipt 138, hash 136,
anchor 123, segment 111, crossing 105, key 96, standing 127, entry 114,
state 66, evidence 70, rule 71, table 97, path 75. Full ranked list in
REPORT.json (candidate_rows_top).

## What completes it

Admit the corpus's governed vocabulary as rows: TermID, canonical label,
and, for each language, the form the aligned corpus itself exhibits,
admitted with the alignment as its evidence. The aligned string tables
are both the resource under test and the evidence base for the foreign
forms. Once those rows stand, this same fold re-runs as the
determination: strings aborting or passing without their governed terms
protected are the incompleteness, located per lesson and per language.

## Bounds of this form

Single-token harvest; multiword terms (anchor chain, state transition)
need a phrase pass. The anchor lessons A1 to A8 are Markdown prose, not
string tables, and were not folded in this pass.

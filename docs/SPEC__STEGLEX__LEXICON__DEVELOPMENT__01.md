# SPEC — StegLex lexicon development and translation completeness, first form

**The lexicon is the point.** The first form proved the binding machinery
over a hand-picked seed set. This build develops the lexicon itself, from
what is present across all lessons, and determines completeness for
translation across all languages as a derived state. Filed 2026-12-17 in
StegVerse-Labs/StegLex. This specification authorises nothing by itself;
the build issue carries the authorisation.

## 1. The seed that already stands aligned

The Diathesis language is defined in a lesson: the Diathesis lesson on
StegLearn, which stands translated into the other carried languages and
carries Diathesis as a language form over its worked example. The same
content therefore already stands in every carried language and in
Diathesis. That alignment is the lexicon's ground: a term's form in each
language is not invented by the lexicon, it is read from where the
record already carries the same content in that language.

## 2. Sources, pinned at every fold

The harvest folds over named sources, each pinned by digest in the
fold's receipt, and refuses a stale fold exactly as the occurrence
index refuses a stale index:

1. **The Diathesis lesson in all its standing forms** — English, the
   seven carried languages (Romanized Marathi, Spanish, French,
   Italian, Dutch, Japanese), and the Diathesis form over its worked
   example. The aligned seed.
2. **The lesson string catalog** — the 213-string catalog in its seven
   language forms (StegVerse-SDK lesson-source catalog): aligned string
   forms across the whole live corpus.
3. **The full lesson corpus** as catalogued in the SDK lesson-source
   catalog (the series, the derivations, the anchor lessons, the
   standalone pages, live and staged forms each named as such): the
   ground for the governed-term census.

The corpus is read, never modified. A source whose digest cannot be
pinned is named in the fold as unpinned, and nothing is harvested from
it silently.

## 3. The harvest: candidates with evidence

Candidate governed terms are extracted from the corpus: the vocabulary
whose use is disposition-bearing (the disposition alphabet, the
crossing and chain vocabulary, the ecosystem's named constants and
entities), together with every surface form each candidate takes across
the aligned sources.

For each candidate the harvest assembles its evidence: the aligned
occurrences (the same string standing in the other languages, with the
candidate's form in each), the occurrence count per source, and the
proposed binding (canonical label, aliases and language forms as the
alignment shows them, scope, and the candidate's definition as the
lessons' own usage constrains it).

A candidate is a proposal. Neuralese proposes equivalence by induced
state change; the aligned corpus is that proposal's evidence form here:
the same slot in the same string, across languages, is the induced
correspondence, shown rather than asserted.

## 4. Admission: no silent entries

No candidate enters the registry without an admitting receipt. Under
this build's authority the building lane admits a candidate only where
its aligned evidence stands in the fold (the candidate's forms shown
across the aligned sources), and each admission is an individual
receipted transition on the registry naming its evidence. A candidate
whose evidence does not stand remains PROPOSED, listed as such in the
fold, and the completeness determination counts it as unbound. There is
no bulk admission and no admission by assertion.

## 5. The completeness determination

Completeness is a derived fold over the registry and the corpus,
recomputed at each run, never edited and never asserted. For every
lesson and every carried language (and for Diathesis where a Diathesis
form of the lesson stands), the fold reports:

- strings total, and strings **fully bound**: every governed candidate
  in the string stands admitted in the registry;
- strings **translatable**: fully bound, and every binding the string
  relies on either carries an admitted form for that language or
  carries its canonical label into it under the translation
  mechanism's restore rule;
- the **gaps, named**: the unbound candidate terms per lesson, and the
  admitted bindings lacking a language form where the restore rule
  requires one, per language.

The fold also reports the corpus roll-up: per language, the share of
lessons fully translatable, and the standing unbound-term census across
all lessons, ordered by occurrence. The determination is a state with a
head; a later fold supersedes it by recomputation, and the delta
between folds is the lexicon's growth record.

## 6. Discharge

The build is discharged by a committed run of the fold over the pinned
corpus emitting, in this repository:

1. the candidate binding set with its evidence, PROPOSED items marked;
2. the admitted lexicon delta, each admission receipted with its
   evidence pointer;
3. the completeness determination for every lesson and every carried
   language, gaps named, with the corpus roll-up;
4. the fold's receipt: source digests pinned, registry head before and
   after, counts of candidates proposed, admitted, and refused or left
   proposed.

Bounds stated in the output: the determination covers the corpus as
pinned; staged lessons are determined as staged; a language form read
from the aligned corpus is evidence of that form's standing in the
corpus, and the determination claims nothing beyond it.

## 7. Relation to the translation mechanism

The translation mechanism (issue #3) restores governed terms from
bindings. This build is its prior work: the lexicon it restores from,
and the completeness state that says, per lesson and language, whether
a translation under the mechanism can run whole or where it will
refuse. The mechanism's demonstration stands as filed; where its
strings rely on terms this fold admits, the fold's receipts are the
evidence, and a refusal example in that demonstration is drawn from a
term the completeness census still names unbound.

## 8. Boundaries

- **Two-workflow rule.** No new workflow file; new directories only.
- **No personal information** in any candidate, binding, form, or fold.
- **Filed records are never rewritten.** The corpus is read-only to
  this build; the lexicon and the determination are new artifacts.
- **No silent admission.** A candidate without standing evidence stays
  PROPOSED and counts as unbound.
- **Completeness is derived, never asserted.** Any surface quoting a
  completeness figure cites the fold and its head.

# SPEC — StegLex translation mechanism, first form

**The governed pipeline by which a text's strings are carried into another
language without ever letting the prose translator touch governed
vocabulary.** Filed 2026-12-17 as the first form of the StegLex
translation mechanism, in StegVerse-Labs/StegLex. This specification
authorises nothing by itself; the build issue carries the authorisation.

## 1. What it is, and what it is not

StegLex binds vocabulary: a surface form resolves to one binding, and a
canonical string mints from its binding. Translation is a different act:
carrying prose from one natural language to another. This mechanism is
the governed crossing between the two. The prose translator, whatever
unit performs it, only ever sees prose with the governed vocabulary
already removed. Governed terms are never translated by the translator;
they are restored from their bindings afterward, in the form the binding
admits for the target language, or in their canonical label where the
binding admits no language form.

The mechanism is a called unit, born by the act and dead with it. It is
not a standing service, not a language model, and not an editor of filed
records: its output is a new artifact, and its source is never modified.

## 2. The unit of work

The mechanism translates **strings**: a string table of the form the
StegLearn language mechanism already uses (a key mapped to a source
string, per page), in a named source language, to a named target
language. It does not translate whole documents ad hoc, and it does not
wire into live surfaces in the first form.

## 3. The pipeline

Each step is receipted; the receipts are the act's record.

1. **INGEST.** The source string table is read and its digest pinned in
   the act's receipt. The source language and target language are named.
2. **CLASSIFY.** Every string is PROSE or RECORD, declared per string in
   the input. RECORD strings (exhibits, hashes, identifiers, quoted
   predicates, verdict-bearing text) are never translated; they carry
   into the output byte-identical. A PROSE string containing a protected
   pattern (a TermID, a canonical constant, a hash-length hex string) is
   refused for classification review: the act fails that string closed
   rather than guessing its class.
3. **PROTECT.** Each PROSE string is scanned for governed surface forms:
   every canonical label and alias standing in the registry, longest
   match first. Each occurrence is replaced by a placeholder carrying
   its TermID. A form that resolves UNKNOWN or AMBIGUOUS aborts the
   string with that named disposition. Nothing governed passes to the
   translator raw, and nothing is guessed.
4. **TRANSLATE.** The protected string is translated by a called
   translator unit. The mechanism does not prescribe the unit; it
   requires the unit to be named in the receipt (a lane and its pairing,
   a person, or a named external service), because the translation's
   provenance is part of the act. Placeholders must survive verbatim: a
   returned string with a missing, duplicated, or altered placeholder is
   refused, and the string is not restored from it.
5. **RESTORE.** Each placeholder is replaced by the binding's admitted
   form for the target language (§4). Where the binding admits no form
   for that language, the canonical label restores unchanged. The
   receipt records, per placeholder, which form restored it.
6. **VERIFY.** Four predicates, all shown in the receipt:
   (a) no placeholder remains in any output string;
   (b) the governed-term census is count-equal: every governed surface
   form occurrence in a source string has exactly one restored
   occurrence in its output string, in the admitted target form;
   (c) every RECORD string is byte-identical between source and output;
   (d) the source table's digest is unchanged by the act.
7. **RECEIPT.** The act issues one translation receipt: source digest,
   source and target languages, translator identity, and per string the
   key, the source and output digests, the resolutions relied on (with
   TermIDs), the restore forms used, and the verification results. The
   output string table is a new artifact carrying the receipt's id.

## 4. Language forms on bindings

A binding may carry **language forms**: a target language, a surface
form in that language, its class, and the admitting receipt. Admitting a
language form is a vocabulary act under the same governance as any
binding change: a transition on the registry, receipted, never a silent
edit. Absence of a language form is a standing state, not a gap: the
canonical label carries into that language unchanged, which is the
correct form for the ecosystem's constants (SI, the disposition names,
the seal schema string) unless a form is deliberately admitted.

First-form seed extension, for the demonstration only: the SI binding's
expansion carries an admitted Spanish form, `Superinteligencia` for
"Super Intelligence", admitted by a demonstration receipt in the build.
The abbreviation SI itself carries no language form and restores as SI.

## 5. Discharge: the demonstration

The build is discharged by a runnable demonstration, committed in this
repository, translating a bounded string set drawn from anchor lesson A1
("Fork and Rejoin"), a lesson that stands untranslated and unplaced,
from English to Spanish, in which all of the following are shown:

1. At least two PROSE strings containing seeded governed terms (SI and
   at least one disposition name) translate with those terms restored
   exactly: SI as SI, the disposition in its canonical label.
2. One PROSE string containing the SI expansion restores it as the
   admitted Spanish form, with the admission receipt shown.
3. One RECORD string (carrying a hash or a canonical constant) appears
   in the output byte-identical, its class and the byte comparison
   shown.
4. One string containing an unbound governed-looking term (for example
   "fork" or "rejoin", the lesson's own unbound vocabulary) is refused
   with the UNKNOWN disposition, not translated around and not guessed.
5. The verification predicates of §3 step 6 all pass and are printed,
   and the translation receipt of §3 step 7 is emitted whole.

The translator unit in the first form is the building lane, receipted as
such. The demonstration's bounds are stated in its output: proof of
concept over the demonstration string set, not live ingress, not a
claim about any other language pair or string set.

## 6. Boundaries

- **Two-workflow rule.** No new workflow file; the mechanism is a new
  directory's referents in this repository.
- **No personal information** in any string, binding, form, or receipt.
- **Filed records are never rewritten.** The source table is an input;
  the output is a new artifact.
- **No silent resolution.** Unknown or ambiguous governed forms fail
  the string closed with the named disposition. The mechanism never
  lets the translator improvise a governed term.
- **Record content is never translated.** The RECORD class carries
  byte-identical, in every language, without exception.
- **This build stands on the corrected §7.3** of the first-form spec
  (canonical `stegverse.dual-scope-seal/v1`), filed 2026-12-17.

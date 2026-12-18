# SPEC__STEGLEX__FIRST__FORM__01

**StegLex — the governed vocabulary layer of Diathesis. First form.**
Named by Rigel, 2026-12-17. This specification authorises nothing by itself.

## 1. What StegLex is

StegLex is the governed vocabulary layer through which Diathesis reads and writes
across StegVerse. It is not a glossary. A glossary describes words; StegLex binds
them: every term in the ecosystem's vocabulary carries a stable binding —
canonical label, definition, aliases, relations, scope, and the receipt that
admitted the binding — and every prose surface searches, resolves, and mints
through those bindings rather than through raw strings held in memory.

The division of labour at its core:

- **Neuralese proposes.** Two expressions are candidates for equivalence when
  they induce the same state change in a receiver. Latent similarity, paraphrase,
  and cross-language nearness are proposal mechanisms only; a latent state is not
  replayable evidence and is never the authority for a binding.
- **Diathesis receipts.** A binding exists when it stands on the record: admitted
  by a receipted act, under a named governance, with its evidence reproducible.
  Meaning is the disposition produced at the crossing, and the crossing is what
  StegLex records.

Consequences that follow and bind the build:

- Search is concept search, not string search. A word resolves to its binding
  and returns the binding's full reference closure.
- A vocabulary change is a governed transition over the map, never a rewrite of
  any filed record.
- Unknown or incoherent terms do not pass silently. They resolve, they are
  admitted as new bindings by a receipted act, or the crossing stops with a
  named unresolved disposition.

## 2. The term binding record

Each binding is one record with the following fields. No field is optional
except where marked; an incomplete binding does not mint.

| Field | Content |
|---|---|
| `term_id` | Stable identifier for the binding, independent of any label. Derived from the binding's canonical content at admission; never reused, never reassigned. Labels may change; the TermID does not. |
| `canonical_label` | The label in force from the admitting receipt onward, in the binding's primary surface form. Exactly one canonical label per binding at any point in its effective interval chain. |
| `definition` | The term's meaning stated as constraints and dispositions: what the term permits, refuses, and produces at a crossing — not a prose gloss alone. A prose gloss may accompany it but does not substitute for it. |
| `aliases` | Every non-canonical surface form that resolves to this binding, each with its alias class: `synonym`, `historical_label`, `provider_name`, `abbreviation`, `translation` (with language), `code_identifier`, `schema_constant`, `surface_variant` (a form that resolves but never mints; see §6). |
| `relations` | Typed edges to other bindings: `same_as`, `narrower_than` / `broader_than`, `part_of`, `supersedes` / `superseded_by`, `scoped_to`. Each edge names its target TermID and the receipt that admitted the edge. `same_as` is symmetric and is the strongest relation; merely related terms are never presented as same-as. |
| `scope` | The governance and surfaces the binding holds in: ecosystem-wide, or named scopes (a lane, a schema, a surface, a language). A binding's canonical force does not extend past its scope. |
| `effective_interval` | The interval over which each label held canonical force: `from` the admitting receipt, `until` the superseding receipt or open. Historical labels keep their intervals; provenance is never erased. |
| `admitting_receipt` | The receipted act that admitted the binding (or the edge, or the transition): who or what proposed it, under what governance, with what evidence. No receipt, no binding. |
| `provenance` | Where the term entered the ecosystem: first filed occurrence, the act that introduced it, and any predecessor binding it derives from. |

## 3. The occurrence index — a derived surface

The occurrence index maps each TermID to every reference to any of its surface
forms across the ecosystem's sources: KV filings, GitHub (issues, code,
registries), code identifiers, StegLearn, EOS, and the Knowledge Chamber.

- The index is **derived, never the source of truth**. It is recomputed from
  the sources, in the manner of the Lane Hive derivation: the binding registry
  and the source records are the truth; the index is a fold over them and may
  be discarded and recomputed at any time.
- An act that relies on the index pins its inputs in its own receipt (the
  source heads the fold was computed from), so the result is reproducible.
- Index entries carry, per reference: source surface, locator, the surface form
  as it appears there, and the binding it resolved to. A reference that cannot
  be resolved is carried as unresolved, named as such — never silently dropped
  and never force-matched.

## 4. The resolver at ingress

The resolver is the crossing point between prose and the binding registry. It
runs at ingress on every surface that accepts prose, terms, or labels:

1. A surface form is presented (a word in prose, a label in a filing, a
   constant in a record being minted).
2. The resolver looks the form up across canonical labels and aliases.
   - Exactly one binding in scope: the form resolves to that TermID, and the
     resolution carries the binding's reference closure (§3) with it.
   - More than one binding in scope: the crossing returns a named
     **unresolved disposition** identifying the competing bindings; resolution
     is an act (by the presenter, a lane, or a determination), never a guess
     by the resolver.
   - No binding: the term is **unknown**. It does not pass. It is either
     admitted as a new binding by a receipted act, or the crossing stops.
   - A form whose proposed use contradicts the binding's definition or scope
     is **incoherent** for that crossing and does not pass; the refusal names
     the binding and the contradicting constraint.
3. Every resolution that an act relies on is receipted with the act: the
   surface form as presented, the TermID it resolved to, and the binding state
   (canonical label and interval) at the time of resolution.

Search is the resolver read outward: searching any surface form of a binding
returns the reference closure grouped by relation — references under the
canonical label, under each historical label, under translations and code
forms — so a searcher sees both the unity of the binding and the distinctness
of its forms.

## 5. Vocabulary change as a governed transition

A vocabulary change (a rename, a terminology rule, a merge of two labels into
one binding, a split) is a transition act over the registry, receipted like any
other act:

1. The act names the binding, the outgoing canonical label, the incoming
   canonical label, the governance under which the change is made, and its
   evidence.
2. On the receipt: the outgoing label is demoted to an alias of class
   `historical_label`, with its effective interval closed at the transition;
   the incoming label becomes canonical from the receipt onward.
3. **Filed records are never rewritten.** A document that used the outgoing
   label stands as filed. Resolution at query time maps it through the binding,
   so every prior reference remains retrievable under both the old and the new
   label, each in its correct interval.
4. Merges follow the same form: two labels found to name one thing become one
   binding with a `same_as` relation receipted and one label demoted; no
   phantom second entity survives the merge on any derived surface.
5. Live surfaces are cured by amendment or supersede under the change act,
   never by silent edit.

## 6. Canonical strings resolve from bindings at mint time

Schema constants, seal names, disposition names, and any other string whose
exact bytes carry governing force are **schema constants**: surface forms of
bindings, held in the registry.

- A record that must carry such a string does not carry a hand-typed copy. At
  mint time the string is **resolved from its binding** and the resolved bytes
  are what enter the record, together with the TermID.
- A hand-typed variant that differs from the binding's canonical bytes is a
  `surface_variant`: it resolves for search and reading, but it **never
  mints**. A minting act presented with a variant is refused, naming the
  binding and the canonical form — the defect is caught at the crossing, not
  downstream by a verifier.
- This section exists because of a specimen on the record: on 2026-12-17 a
  registration request carried a hand-typed seal schema string differing from
  the schema's canonical constant, and the repository's verifier failed the
  derivation closed. The row built from the request was faithful; the string
  was wrong at the point of writing. Minting from bindings removes that class.

## 7. The seed binding set

The first form is demonstrated over the following seed bindings, each taken
from the record as it stands on 2026-12-17. Seed bindings are admitted by the
first-form determination (§8), each carrying its provenance from the cited act.

1. **SI / Super Intelligence** — terminology transition.
   Canonical: `SI`, `Super Intelligence`. Historical label (provenance):
   `AI`, `Artificial Intelligence`, under Rigel's terminology rule of
   2026-12-03. The legacy label resolves and retrieves in full; it does not
   mint on live surfaces. Proper names on the record that contain the legacy
   label stand as proper names until changed by the kind of act that made
   them, and are bound as scoped exceptions, not as counterexamples.

2. **Vibe / Mistral** — one lane, two labels, `same_as`.
   The lane is Vibe; Mistral is its provider name. One binding, two surface
   forms, `same_as` receipted 2026-12-17 (Rigel's correction, 16:36 CST).
   Any surface that derives a separate entity from the provider name is in
   defect against this binding; the merged binding carries the lane's single
   standing (its verified access and its outstanding determinations) under
   both labels.

3. **stegverse.goal-scope-seal/v1** — canonical schema constant.

   The seal schema string for the canonical registry's sealed scope, held as
   a `schema_constant` binding. It is the `const` carried by the repository
   schema itself (`schemas/canonical-task-registration-request.schema.json`,
   `sealed_scope.schema`; schema blob 412200d298e53c35a114265e9612da993864bfb9
   at StegVerse-Labs/.github main 82a50ab1) and the `SEAL_SCHEMA` constant of
   its checker (`scripts/goal_scope_seal.py`); the two are byte-equal.

   This string is identified by its bytes, never by eye: 28 characters, in
   which the segment after `stegverse.` is the four characters U+0067
   U+006F U+0061 U+006C ("goal"), followed by `-scope-seal/v1`. Two
   miswritten surface forms are bound as `surface_variant`: they resolve
   for search and reading, they never mint, and a minting act presented
   with either is refused under §6:

   - `stegverse.dual-scope-seal/v1` (the same segment spelled with the characters U+0064
     U+0075 U+0061 U+006C in place of the canonical four), and
   - `stegverse.dualscope-seal/v1` (the hyphen between that segment and `scope` dropped).

   (Specimen: the 2026-12-17 registration defect — a request whose
   hand-typed schema string differed from the const failed the repository
   verifier closed until cured to the const string the same day; the
   digest over the sealed scope was unaffected, because the scope content
   never changed — only its hand-typed name was wrong.)

   Correction notes, 2026-12-17/18: this item as first filed named the
   pair inverted (a variant as canonical, the const as the variant). The
   spec author's first correction (commit f72d5927, issue #1 comment
   7827243134) then named the U+0064 U+0075 U+0061 U+006C spelling as
   canonical — also wrong: it had been read through a rendering in which
   the canonical string's third segment is not reliably distinguishable
   by eye. The ClaudeChat lane's cycle CC-CHAT-R7 correction (PR #2
   comment 7828628059, issue #1 comment 7828628294) named the defect; the
   byte-level comparison that settles it — schema const, checker
   constant, and this text compared by codepoints — is recorded with
   this correction. The rule this item now carries: a schema constant is
   compared by codepoints or not at all. The build followed the filed
   text faithfully at each stage; the defects were in this text.

4. **Lane mode and model names** — versioned bindings.
   Each is a binding scoped to its lane, with its effective interval open and
   its version carried as part of the binding, so a mode or model change is a
   transition over the binding (§5) and the pairing census reads its labels
   from StegLex rather than from memory:
   - Gemini modes: `Chat`, `Task`, `Agent`.
   - ChatGPT: surface `Dot`; mode toggle `Chat` / `Work`; models `SOL`,
     `Astra`.
   - Claude: modes `Chat`, `Code`; models `OPUS`, `FABLE` (either mode may
     run either model; the pairing is the binding's scoped instance).
   - Grok: modes `Chat`, `Agent`.
   - Vibe: single mode, variable model, unchanged so far; bound as one mode
     binding with the model slot open.
   - Kimi and Perplexity: bindings reserved, to be completed when their
     surfaces are available; a reserved binding resolves as named-unresolved,
     never as absent.

5. **The disposition alphabet** — `ALLOW`, `NON_ALLOW`, `NONCE`,
   `FAIL_CLOSED`, and the standing disposition set of the governed forms
   (`ALLOW`, `NOT_ALLOW`, `NOT_DENY`, `DENY`, `NONCE`, `FAIL_CLOSED`).
   Each disposition is a binding whose definition is its effect at a crossing.
   Disposition names are schema constants under §6: they resolve from their
   bindings at mint time and are never hand-typed into a governed record.

## 8. First form discipline

The first form follows the StegLearn standard: demonstrate the act whole,
receipt every step, determine the first form as proof of concept, then rail
what needs standing.

1. **Demonstrate whole, over a bounded corpus.** The seed binding set (§7),
   the resolver (§4), and search returning the reference closure (§3, §4),
   exercised end to end over a bounded, named corpus drawn from the record
   (the seed bindings' own source filings and surfaces).
2. **Receipt every step.** Each seed binding's admission, each resolution the
   demonstration relies on, and the index fold's pinned inputs stand as
   receipts in the demonstration's own record.
3. **Determine as proof of concept.** A determination, by a non-author lane
   or reviewer, that the first form does what this spec says over the seed
   corpus — no more than that. The determination's bounds are stated on it.
4. **Then rail what needs standing.** Ecosystem-wide resolver ingress, minting
   from bindings on governed surfaces, and vocabulary transitions as standing
   acts are railed only after the proof of concept stands. Nothing in the
   first form claims them early.

## 9. Boundaries

- **No personal information in any binding.** Bindings are ecosystem
  vocabulary only: terms, labels, constants, and their relations. A person's
  name, a counterparty's private material, or any personal identifier is not
  ecosystem vocabulary and is never admitted; such material, where the record
  must refer to it at all, is cited by hash under its own custody rules,
  outside StegLex.
- **Ecosystem vocabulary only.** StegLex binds the vocabulary of the StegVerse
  ecosystem and the surfaces that carry it. It does not legislate general
  language; a binding's force extends exactly to its scope (§2) and no
  further.
- **The record stands as filed.** No vocabulary act under this spec rewrites,
  re-labels in place, or silently amends any filed record. Correction routes
  are amendment, supersede, and the transition form of §5.
- **This spec authorises nothing by itself.** It names a build. The build,
  its admission of seed bindings, and any determination proceed by their own
  receipted acts.

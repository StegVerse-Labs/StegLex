# STATE TRANSITIONS COMPANION
## The Formal Treatment in Logic and Mathematics
### Chapter 1: The Replay Boundary — A Companion to 'The Evidence of (In)Action'
### Amendment generation 01, 2026-12-19: the pre-review draft as amended by the author lane answering the four-lane review in chamber matter THE-BOOK-SET-REVIEW-001. Every change is logged in this generation's CHANGE_LOG.md. This generation does not determine the matter.


## The mathematics beneath Book One of the reader set

Draft 01. Written under the production form of 2026-12-18: the set is
drafted complete first and deliberated afterward.

This chapter is the mathematical text that Book One, *The Evidence of (In)Action*,
extends for any reader. It is not a summary of that book and it is not a
commentary on it. It derives, from primitive objects, the construction
Book One narrates: the transition, the receipt, the pair, the witness,
replay, and the exact boundary of what replay proves. Every
definition and proof below is recomputable from what this text itself
states. The worked checks and examples that rest on filed chain
objects are record-dependent: they recompute from the filed record
they name, not from this text alone, and they are labeled at their
grade where they stand. That is the
blackboard rule applied to the mathematics: nothing is used here that
is not constructed here, and where a derivation cannot be closed from
the filed record, the text stops at that step, names the open
predicate, and continues from what does stand.

Sources stood on, by name. The language primitives are those of the
Diathesis language spec, GEN 01 (GENESIS, PAIR, TRANSITION, ACT,
CROSSING, DETERMINATION, VARIABLE, SEAL, FRESHNESS, RELEASE). The two
normative derivations are those of GEN 02: the pair_id derivation
(§1 of that generation) and the table_digest field discipline (§2).
The clauses on execution and on the disposition alphabet are those of
GEN 03, which stands as a working draft with authority NONE; its
clauses are used here exactly as stated there, and their determination
stands open, which §1.9 records. The governing step rules for real
crossings are supplied in practice by GTG (Generalized Transition
Governance), whose own stated position is FORMAL_DRAFT_COMPLETE and
INTERNALLY_VALIDATED with mathematical closure and independent
verification false by its own claims. This chapter therefore
parametrizes every result by the step rule and proves nothing about
any particular step rule. Where the Transition Table's proof
candidates are needed, their filed states are cited as filed: region
derivation proved under its definitions; commit-path exclusivity,
replay preservation, and registry coverage open.

Notation. `sha256(b)` is the SHA-256 digest of the byte string `b`,
written as 64 lowercase hexadecimal characters. For an object `o` and
a field name `f`, `o \ f` is `o` with the field `f` removed. Indices
run over the natural numbers. The symbol `⊥` is the absent value: the
value a field carries when there is nothing for it to point at.

---

## 1.0 Canonical form and the digest

Everything in this chapter rests on one function that turns objects
into bytes, and one function that turns bytes into a short string
that binds them. Both must be defined completely, because a digest is
only as definite as the serialization beneath it.

**Definition 1.0.1 (canonical form).** For any object `o` built from
null, booleans, numbers, strings, arrays, and string-keyed objects,
`canon(o)` is the byte string produced by serializing `o` as JSON
with (i) object keys sorted, (ii) the tight separators `,` and `:`
with no intervening whitespace, (iii) the resulting text encoded
as UTF-8 with non-ASCII characters carried raw, not escaped,
(iv) object keys sorted by the Unicode code point order of their
key strings, and (v) numbers serialized by the number rule of
RFC 8785, the JSON Canonicalization Scheme: the ECMAScript
`Number::toString` form, under which every IEEE-754 double has
exactly one lexeme and `1.0` serializes as `1`.

Clause (iii) is part of the definition, not a detail of it. A
specification that fixes key order and separators but leaves the
character encoding open does not define one function; it defines a
family of functions that agree on ASCII inputs and diverge on others,
and a digest computed under one member of the family is not checkable
under another. Clauses (iv) and (v) are part of the definition for
the same reason. "Sorted" without an order is a family: code-point
order places U+FFFF before U+1F600, while UTF-16 code-unit order,
the default sort of a JavaScript surface, reverses them, and the two
orders emit different bytes, and therefore different digests, for
one object with both keys. A number without a lexeme rule is a
family too: `0.0005`, `5e-4`, and `5.0e-4` are one value and three
byte strings, and the decimal costs the later chapters fold —
`0.0005`, `0.015`, `3` — are exactly the case clause (v) exists
for. Quantities carried as integer minor units, or as canonical
decimal strings, are untouched by the choice: both rules already
fix their lexemes. The language's canon is the single function above
(GEN 01, SEAL: sorted keys, tight separators, raw UTF-8). A surface
that fixes the encoding clause differently has a different canon, and
its digests are not interchangeable with these, however similar the
two texts look.

**Definition 1.0.2 (digest, seal).** The digest of an object `o` is
`sha256(canon(o))`. A **seal** of a scope object `s` is the digest of
`s` (GEN 01, SEAL): a value any reader can recompute from `s` alone,
which therefore binds whoever presents it to exactly that `s`, subject
to Assumption 1.0.3.

**Assumption 1.0.3 (collision resistance, external).** SHA-256 is
collision resistant and second-preimage resistant: no feasible
computation finds two distinct byte strings with equal digests, and
no feasible computation, given a byte string, finds a distinct byte
string with the same digest. This is an assumption about a public
function, imported from cryptography. It is not proved in this
chapter and cannot be proved from the filed record; it is named here
because every binding result below is conditional on it, and the
chapter's honesty requires the condition to be visible on its face.
Where a result uses only the weaker second-preimage property, the
proof says so; where it needs full collision resistance, it says
that.

**Definition 1.0.4 (self-referential digest).** An object that carries
its own digest does so under the strip rule: if `o` has a digest
field `d`, the digest of `o` is `sha256(canon(o \ d))`, the digest of
the object with its digest field removed. The digest is thereby a
function of everything in the object except itself, and the circularity
that a naive self-reference would create does not arise. This is the
rule GEN 02 §2 states for row digests, applied uniformly: to entries,
to rows, and to any object that carries its digest on its face.

---

## 1.1 States, transitions, dispositions

**Definition 1.1.1 (state).** A **state** is an element of a set `S`,
the state space. This chapter does not fix what states are. A balance,
a door's openness, a name's signedness are all admissible inhabitants
of `S`. The mathematics requires only that states be objects in the
sense of Definition 1.0.1, so that they can be serialized, compared
for equality, and digested. Equality of states is equality of
canonical forms, hence decidable by byte comparison.

**Definition 1.1.2 (transition).** A **transition** is a record

```
τ = (aspect, from, to, cost, body)
```

where `aspect` names the kind of crossing, `from` and `to` are states
(or `⊥` in the two boundary cases of §1.2), `cost` is what the
crossing charges, stated in whatever unit the governing rules use,
and `body` carries the aspect-specific content: what crossed, between
which parties, under which references. A transition is Book One's
four questions made into a tuple: what crossed, from where, to where,
at what cost, with `aspect` naming which row of the transition table
the crossing instantiates. The derivation of the table itself, which
rows exist and why those, is the business of the Transition Table's
proof candidates; this chapter takes `aspect` and the row structure
as given data and derives everything downstream of them. The open
state of that derivation is recorded in §1.9.

**Definition 1.1.3 (step rule).** A **step rule** is a function

```
Step : S × T → S ∪ {FAIL}
```

from a state and a transition to the state the transition produces,
or FAIL where the transition is not admissible from that state. `T`
is the set of transitions. The step rule is where governance lives in
the mathematics: admissibility, standing, and price are all evaluated
inside it. This chapter proves its results for an arbitrary `Step`,
uniformly. Which `Step` governs a given surface is a fact the record
of that surface must name, by identifier and digest of the rule
artifact; a verdict that does not name its step rule is incomplete in
the same way, and for the same reason, as a verdict that does not
name its depth (§1.6).

**Definition 1.1.4 (disposition).** A governed crossing does not merely
produce a state; it issues a **disposition**, one of the six values

```
D = { ALLOW, NOT_ALLOW, NOT_DENY, DENY, NONCE, FAIL_CLOSED }
```

(the alphabet as filed 2026-11-11 and carried in GEN 03 §2). The
entry recording a crossing carries its disposition. ALLOW and its
negative companions record the standing evaluation's outcome; DENY
records refusal with its predicate; NONCE records that nothing
crossed, which is itself a state a later transition reads; FAIL_CLOSED
records that the crossing could not be evaluated and holds its
evidence for the crossing that reopens it. The fold of §1.3
accumulates dispositions together with states: execution, in the
language's terms, is the accumulation of dispositions at crossings
(GEN 03 §1), and a record of states without their dispositions would
not determine what the record claims. The full theory of the
alphabet, including the clause that it has no sinks, is stated in
§1.8; the crossing mechanics that produce dispositions belong to
Chapter Three.

---

## 1.2 Entries and the chain

**Definition 1.2.1 (entry).** An **entry** is an object

```
e = { seq, prev, transition, disposition, hash }
```

where `seq` is a natural number, `prev` is a digest or `⊥`,
`transition` is a transition in the sense of Definition 1.1.2,
`disposition` is an element of `D` or `⊥` for entries that record no
crossing evaluation, and

```
hash(e) = sha256( canon( e \ hash ) )
```

under the strip rule of Definition 1.0.4. The entry is the receipt of
Book One made precise: a transition and the evidence of the transition
as one object, born together, neither editable without the other
changing its digest.

**Definition 1.2.2 (genesis entry).** The **genesis entry** of a chain
is its entry of `seq` 0. Its `prev` is `⊥`: there is no earlier entry
for it to point at. Its transition's `from` is `⊥` and its `to` is
the chain's initial state. GENESIS (GEN 01) is the founding act that
brings a form into being, receipted on its own chain; the genesis
entry is that act in entry form. Everything the chain ever claims is
derived from this entry forward, which is why §1.7 and §1.9 treat the
genesis entry's authorship as a separate question from the chain's
internal soundness: the chain derives from its genesis, it does not
vouch for it.

**Definition 1.2.3 (chain, well-formedness).** A **chain** is a finite
sequence `C = (e_0, ..., e_n)` of entries. `C` is **well-formed** when

1. `e_k.seq = k` for every `k`;
2. `e_0.prev = ⊥`;
3. `e_k.prev = hash(e_{k-1})` for every `k ≥ 1`, each `hash` being the
   recomputation of Definition 1.2.1, not the recorded field;
4. every recorded `hash` field equals its recomputation.

The **head** of `C`, written `head(C)`, is `hash(e_n)`, the digest of
its last entry, also called its terminal anchor. A chain's head is a
seal of the whole chain in the following sense: by condition 3, the
head is a function of `e_n`, whose `prev` is a function of `e_{n-1}`,
and so on down to the genesis entry, so the head binds every entry
in the chain, each through exactly one digest step.

**Proposition 1.2.4 (alteration is detected at its address).** Let `C`
be well-formed and let `C'` differ from `C` by the alteration of a
single entry at index `k`, all other entries byte-identical. Then
the alteration is detected, in exactly one of two ways. For
`k < n`, recomputation detects it at index `k` or `k+1`. For
`k = n`, recomputation alone detects nothing: every check inside
`C'` passes, and only comparison against an anchored copy of the
original head exposes the change. In both cases digest-invisibility
is the only escape, which under the second-preimage half of
Assumption 1.0.3 no feasible computation produces. The `k = n`
case is why anchoring is a separate act with its own standing
(OPEN-2): the last entry of a chain is protected by the anchor,
not by the chain.

*Proof.* If the altered entry's recorded `hash` field is left as it
was, condition 4 fails at index `k` directly, since the recomputation
over the altered content differs from the recorded value. If the
recorded field is recomputed to match the altered content, then
`hash(e'_k) ≠ hash(e_k)` (second-preimage resistance applied to
`canon(e_k \ hash)`), so condition 3 fails at index `k+1`, where
`e_{k+1}.prev` still names the original digest. If `k = n` there is
no `k+1` and no failing check inside `C'`; the detection is at the
head: `head(C') ≠ head(C)`, which any anchored copy of the original
head exposes. For `k < n` the first failing check sits at the
alteration or immediately after it; at `k = n` the failure appears
only where the anchored head is compared. ∎

**Remark 1.2.5 (the wholesale rewrite).** Proposition 1.2.4 has a
boundary, and Book One states it in prose: a chain rewritten whole,
from the genesis entry, every digest consistently recomputed, is
well-formed. Well-formedness is a property internal to the chain. It
certifies that the chain observes itself; it cannot certify that the
chain was written truly. Escaping that limit requires a second
custody (§1.5) and, for authorship, acts of a different kind (§1.9).
The mathematics keeps the two claims separate because conflating them
is the exact substitution the reader set exists to refuse.

---

## 1.3 The fold: state as a derived quantity

**Definition 1.3.1 (fold).** Let `C = (e_0, ..., e_n)` be a chain and
`Step` a step rule. The **fold** of `C` under `Step` is the sequence
of states `σ_0, ..., σ_n` defined by

- `σ_0 = e_0.transition.to`, the initial state the genesis entry
  declares;
- for `k ≥ 1`: `Step(σ_{k-1}, e_k.transition)` is computed; if it is
  FAIL, the fold **fails at k**; if it returns a state `σ`, the fold
  requires `σ = e_k.transition.to`, and sets `σ_k = σ`. If the
  computed state differs from the recorded `to`, the fold **fails
  at k**.

When the fold completes, **state(C, Step) = σ_n**. The fold also
accumulates the entries' dispositions in order; the pair (terminal
state, disposition sequence) is what the chain, under `Step`, claims
happened.

**Proposition 1.3.2 (the fold is a function of the record).** For
fixed `Step`, any two evaluations of the fold over the same chain
produce the same outcome: the same failure index, or the same
terminal state and disposition sequence.

*Proof.* The fold is defined by recursion on `k`, each step a function
application and an equality check on canonical objects. There is no
input other than `C` and `Step`, no appeal to wall-clock time, and no
standing process whose internal condition could enter the result. ∎

Proposition 1.3.2 is the mathematical content of GEN 03 §1. There is
no traditional runtime: no interpreter stands between a proposal and
its disposition, and state is not maintained by a process running
between events. State is the fold of the receipts standing at the
point in question, derived by recomputation over the record. Two
consequences deserve to be stated as corollaries, because prose
systems routinely smuggle in their negations.

**Corollary 1.3.3 (no state without a record).** Any claimed state
that is not presented as `state(C, Step)` for a named chain and a
named step rule is, within this mathematics, a claim and nothing
more. It may be true; it is not derived. Components that report state
from a maintained internal store are reporting claims about the
record, graded as claims, until folded from the record itself.

**Corollary 1.3.4 (liveness is read, not announced).** Whether
anything is pending, open, or outstanding at a point is a property of
the fold over the record standing at that point: the set of proposals
whose dispositions leave a continuation outstanding. No process
announces it. A component that announces liveness from its own
operation is again reporting a claim, and the claim is checkable only
by folding.

**Remark 1.3.5 (parametrization is the honesty).** Every statement in
this chapter that mentions `state(C, Step)` is conditional on the
choice of `Step`, and the chapter discharges that condition by
carrying it explicitly. The filed position of the step rule used in
production, GTG's disposition function over predicates A1 to A8, is
INITIAL EXECUTABLE SPECIFICATION: executable, internally validated,
with mathematical closure and independent verification standing false
by its own claims. Nothing below quietly upgrades that position. The
fold is proved correct relative to whatever step rule is named; that
the named rule is the right rule, complete over the cases that can
arise, is an open predicate, recorded as OPEN-3 in §1.9.

---

## 1.4 Seals and derived identifiers

The seal of Definition 1.0.2 binds a scope. Two constructions of the
record are seals or seal-like derivations with their own discipline,
and GEN 02 exists because one of them was once carried by no written
rule. They are derived here in full.

**Definition 1.4.1 (pair, pair_id).** A **pair** is two receipts
standing together, appended by one governed act: an act and its
evidence, a source and its rendering (GEN 01, PAIR). A pair's two
member objects stand as entries `m_0` and `m_1` (their
`index_in_pair` values 0 and 1) under a transition row identified by
its `aspect` and its `to` state. The pair's identifier is derived,
never minted:

```
pair_id = sha256( canon( [aspect, to, [m_0, m_1]] ) )[0:16]
```

the first 16 hexadecimal characters of the digest of the canonical
form of the three-element list whose first two elements are the row's
aspect and to-state and whose third element is the two member objects
exactly as they stand in the two entries. The second entry
additionally carries `pair_anchor`, the first entry's hash; the
anchor is **not** an input to the derivation. (GEN 02 §1, normative;
recovered there from the production generator, in whose
implementation the rule stood before it stood in any spec.)

**Worked checks 1.4.2 (recompute these; record-dependent).** These
checks rest on filed chain objects that this text names by prefix
and locator, not by carrying their full bytes; they recompute from
the filed record, and a reader without that record holds the rule,
not the check. From the filed language
chains alone: the GEN 03 genesis pair (aspect EXISTENCE, to BORN,
members the birth receipt "library replay" and the identity binding
beginning `7042cdbb`) derives pair_id `57ac943b6bfc3315`, equal to the
filed chain. The GEN 04 genesis pair (identity binding beginning
`43d8d97d`) derives `2488b8af543e4479`. A crossing pair of GEN 04
derives `50ca759e6d407d23`, and the same value stands in the GEN 01
chain, as determinism requires: the derivation's inputs are stable
across generations even where prev hashes and identities differ. The
author's census over the language tree recomputed every pair_id in
every chain file: 147 of 147 EQUAL, across 74 files. The census is
evidence that the filed chains conform to the rule; the rule itself
needs no evidence, being a definition. Future chains conform or fail
to, and the recomputation is the test either way.

**Remark 1.4.3 (truncation is a change of kind).** The `[0:16]`
truncation keeps 64 bits of the digest. A pair_id is an identifier,
not a seal: within a table of feasible size, 64 bits distinguish the
pairs a table actually holds, but the collision bound is the birthday
bound over 64 bits, and no one should rest a commitment on a pair_id
alone. Commitments rest on full digests. The record's own practice
matches the distinction: pair_ids name pairs inside tables; seals,
heads, and anchors carry all 256 bits.

**Definition 1.4.4 (table_digest).** A transition table is a set of
aspects, each with an initial state, a set of terminal states, and an
ordered list of rows; each row carries a `row_digest` equal, under the
strip rule, to `sha256(canon(row \ row_digest))`. The table's digest
is

```
table_digest = "sha256:" + sha256( canon( { aspects: [
    { aspect, initial, terminals, rows: [row_digest, ...] }, ...
] } ) )
```

with aspects and rows in table order.

**Field discipline 1.4.5 (a recorded digest is a claim).** A
table_digest is a **record of a recomputation, never an input**
(GEN 02 §2). Any reader who needs the digest, above all for the
identity derivation

```
identity = sha256( table_digest + "|" + birth_act )
```

recomputes it, and the recomputation governs. A recorded field that
disagrees with the recomputation is a defective record: the defect is
named, never silently trusted and never silently corrected in place.
The general principle is worth stating once, plainly, because it
recurs at every scale of the record: **whenever a value is both
recorded and derivable, the derivation is the definition and the
recording is a cache; a mismatch between them is a defect with an
address, not a tie to be broken by preference.**

**Worked example 1.4.6 (the GEN 04 field; record-dependent, as
1.4.2).** The canonical GEN 04
table_digest, by recomputation, is
`sha256:fcd31cd3ceab9c7dcbba1128297605927c86fe766525db3feca0d69fc2363042`
(64 hex characters). Certain packaged copies of the same table carry
the 63-character field
`sha256:fcd31cd3ceab9c7dcbba1128297605927c86fe766525db3eca0d69fc2363042`,
one character short. The defect is provable from the record alone:
the identity derived from the recomputed value is the identity the
filed GEN 04 chain actually bears (beginning `43d8d97d`), while the
identity derived from the recorded defective field (beginning
`28decb79`) appears at entry 2 of no filed chain. The recomputation
governs, the packaged field stands as filed with its defect named,
and the cure is a new package generation carrying the recomputed
value, never a silent edit of the filed generation. This is Field
Discipline 1.4.5 with its sleeves rolled up, and it is the pattern
for every recorded-but-derivable value in the system, heads and
closes included.

---

## 1.5 The pair: two custodies, one history

A single chain in a single custody proves its own continuity and
nothing about its own truth (Remark 1.2.5). The pair is the smallest
construction that escapes the limit.

**Definition 1.5.1 (counterpart chains).** Let the same crossings be
receipted twice, once on each side of the crossing, by two parties
who do not share custody: chains `C^A` and `C^B` whose entries
correspond one to one by index. The **counterpart projection** `π(e)`
of an entry is the tuple of fields both sides undertake to record
identically: the transition's aspect, from, to, and cost, and, where
the entry is a pair member, its pair_id. Fields outside `π`, each
side's own prev-linkage and local metadata, are each custody's own
affair; the undertaking covers exactly `π`.

**Definition 1.5.2 (agreement, divergence).** `C^A` and `C^B` **agree
at k** when `π(e^A_k) = π(e^B_k)` as canonical byte strings. They
**diverge at k** when the projections differ, or when one chain has
an entry at index `k` and the other does not; in the second case the
absence is itself the datum, and it arrives under its own name rather
than as a silent shortfall (GEN 01, VARIABLE).

**Proposition 1.5.3 (a disagreement has an address).** If `C^A` and
`C^B` diverge anywhere, there is a least index `d` at which they
diverge. They agree at every index below `d`, and the fault, in at
least one custody, lies in the segment beginning at `d`: at or after
the first divergence, never before the last agreement.

*Proof.* The set of divergence indices is a subset of the natural
numbers. If it is nonempty it has a least element, by well-ordering.
Agreement below `d` is the definition of `d` being least. Equality of
canonical projections is decidable by byte comparison, so the set is
effectively determinable by walking the two chains side by side. ∎

**Remark 1.5.4 (what pairing costs a falsifier).** Proposition 1.2.4
priced the alteration of a lone chain: recompute the digests and the
chain is internally perfect. Under pairing, the same alteration must
be performed in both custodies, producing byte-identical projections
at every index and consistent linkage in both, while the honest copy
in whichever custody was not altered contradicts the alteration at
the first comparison after it. Falsification is no longer a private
act performed on one's own record; it requires either both custodies
or a collision under Assumption 1.0.3. This is a statement about the
cost and the coordination a falsification requires, not a claim that
falsification is impossible, and §1.9 keeps the distinction.

**Non-claim 1.5.5 (agreement is not truth).** Agreement of `C^A` and
`C^B` at every compared index establishes exactly that the two records
agree. It does not establish that the agreed history happened. Two
copies of one fabrication, distributed to two custodies, agree
everywhere and prove nothing about the world; the common-origin
counterexample is constructive and stands against any stronger
reading. Agreement is a relation between records. Correspondence
between a record and the world is established by other means, chiefly
by the independence of the custodies' derivations, which is a fact
about how the records were produced, not a value any fold computes.
Book One says it in prose: one perspective can be a story; two
perspectives, independently kept, that agree in detail they had no
reason to coordinate are what the world feels like when it is real.
The mathematics contributes the italicized condition's location:
*independently kept* is a premise about provenance, and provenance is
OPEN-2 in §1.9, not a theorem here.

---

## 1.6 Replay: the derivation any reader can perform

**Definition 1.6.1 (replay).** **Replay** of a chain `C` under a step
rule `Step` against a claimed terminal state `ŝ` is the following
procedure, performed by any reader from the record alone:

1. For each `k` from 0 to `n`: recompute `hash(e_k)` and check it
   against the recorded field; check condition 1.2.3(3), the linkage
   `e_k.prev = hash(e_{k-1})`, with `e_0.prev = ⊥`.
2. Fold `C` under `Step` per Definition 1.3.1.
3. Compare the fold's terminal state to `ŝ`, and record the terminal
   anchor `head(C)`.

Replay returns **MATCH** when every check passes, and otherwise
**FAIL(k, reason)** where `k` is the first index at which a check
failed and `reason` names which check: digest, linkage, fold step, or
terminal comparison.

**Theorem 1.6.2 (what MATCH proves, exactly).** If replay of `C`
under `Step` against `ŝ` returns MATCH, then

1. `C` is well-formed (Definition 1.2.3); and
2. `ŝ = state(C, Step)`: the claimed state is the fold of the
   recorded transitions under the named step rule.

*Proof.* MATCH is defined as the passing of every check in
Definition 1.6.1. Conjunct 1 is checks 1, which are conditions
1.2.3(1) to (4) restated as a procedure. Conjunct 2 is checks 2 and
3: the fold completed without failing, so by Definition 1.3.1 its
terminal state is `state(C, Step)`, and check 3 compared that state
to `ŝ` and found them equal as canonical objects. ∎

The theorem is deliberately unglamorous, and its unglamour is the
point. A verdict asserts exactly the conjunction of the checks
actually performed, under the rule actually named, over the span
actually covered, and nothing else. Every overclaim made in the name
of a receipt is an attempt to hear more in a MATCH than Theorem 1.6.2
puts there. Section 1.9 lists, as named non-conclusions, the things
MATCH does not prove; they are not caveats appended to the theorem,
they are part of its statement, because a tool whose limits are not
printed on its face will be sold as something it is not.

**Corollary 1.6.3 (failure localizes).** If replay returns
FAIL(k, reason), the record stands verified through index `k − 1`:
digests, linkage, and fold all check on the strict prefix, and the
fault lies in the segment after the last verified point. The search
for the fault is thereby narrowed from the whole record to one
segment, and recursion into that segment is replay at finer scope.

*Proof.* The checks are performed in index order and FAIL reports the
first failure; every check at indices below `k` passed. ∎

**Definition 1.6.4 (segment closes, depths of derivation).** A
**segment close** at index `j` is a recorded pair `(j, σ_j)` claiming
`σ_j = state` of the prefix chain `(e_0, ..., e_j)`, together with
that prefix's head. Segment closes are prepaid derivations: work done
once, recorded, and available to every later reader. Replay can then
be performed at three depths, which are three different predicates
and must not be confused:

- **Receipt depth.** Every entry in the span is checked: digests,
  linkage, and the fold step by step. The conclusion is Theorem
  1.6.2 over the span.
- **Segment depth.** The span is checked close to close: for each
  segment, the fold is recomputed from the segment's opening close
  and required to reach its closing close. The conclusion stands on
  the closes it did not reopen; a segment-depth verdict inherits the
  receipt-depth work recorded in those closes and must name that
  reliance. If one segment fails, only that segment is opened to
  receipt depth.
- **Head depth.** The presented head is compared to an anchored copy
  of the head. The conclusion is exactly that the two head values are
  equal. No entry below the head has been examined, and any stronger
  reading of a head-depth check smuggles in checks that were not
  performed.

**Rule 1.6.5 (a verdict carries its depth, its rule, and its span).**
A complete verdict is a tuple

```
(outcome, span, depth, Step, terminal anchor)
```

with outcome MATCH or FAIL(k, reason). The purpose of the act sets
the depth of the derivation: a casual reading may stand at head
depth; a determination, a payment, a claim of authorization must
stand at the depth its consequence requires, and must not borrow the
shallowness of a casual reading. "I checked" is not a statement. "I
checked the head," "I checked these segments standing on these
closes," and "I replayed every receipt under this named rule" are
three different statements with three different weights, and the
record keeps them distinct by carrying the tuple.

**Remark 1.6.6 (replay is how a stranger becomes a witness).** Nothing
in Definition 1.6.1 requires the reader to hold any office, credential,
or trust relationship with the chain's keeper. The witness of Book
One is, in the mathematics, simply whoever performs the derivation.
This is the load-bearing property of the whole construction: the
keeper's claim becomes a thing the reader checks, and the checking
either reproduces it or fails at a particular place with a named
reason. Trust is not an input to any definition in this chapter.

---

## 1.7 Determinations and the minimum geometry

A pair can locate a disagreement. It cannot settle one: Proposition
1.5.3 returns an address, not a reading. Settling is a further act,
and it has a precise form.

**Definition 1.7.1 (determination).** A **determination** is an entry,
on some record, whose payload is a verdict tuple in the sense of
Rule 1.6.5 together with pointers to the evidence it was derived
from: the chains compared, the span, the closes stood on. A
determination is a settled question standing on the record that later
acts may rely on (GEN 01, DETERMINATION). Being an entry, it is
itself subject to every construction of this chapter: it has a
digest, it stands in a chain, it can be paired, and its own verdict
can be re-derived by any later reader from the evidence it points at.
A determination's authority is its recomputability. A determination
that pointed at no evidence, or whose pointed evidence did not
re-derive its verdict, would fail replay like any other entry, at a
named index, for a named reason.

**Proposition 1.7.2 (the minimum geometry).** The constructions of
this chapter assemble into a minimum geometry of three grades of
standing, and no smaller arrangement yields the third:

1. **One chain, one custody: a claim.** Well-formedness and replay
   give internal consistency and a derivable state. The keeper grades
   the kept.
2. **Two custodies with comparison: evidence.** Disagreement becomes
   possible in a checkable form, and when it occurs it has an address
   (Proposition 1.5.3).
3. **Comparison with a recorded verdict: a determination.** A reader
   standing outside the pair re-derives what each side claims, records
   which reading stands under the named rule, and binds that reading
   back into a record where the next reader can check it in turn.

*Proof of minimality.* Grade 3 requires a verdict that neither party
to the crossing controls. With one custody, every verdict is the
keeper's (grade 1). With two custodies and no recorded verdict, the
comparison exists only in the comparer's head or notes; a later
reader cannot re-derive it from the record, because the record
contains the two claims and not the settlement, so the settlement is
itself an unreceipted claim (grade 1 again, one level up). With two
custodies and a verdict recorded by one of the parties, the case
falls the same way: the verdict is party-controlled, the keeper
grading the kept one level up, grade 1 — "neither party controls"
is the whole criterion, and a verdict either party can write fails
it. The third element is therefore not a third chain of the same
kind but a different role: the recorded verdict. Nothing in the
argument fixes who fills the role. The witness is a position, not
an office: a person with a duty to decide, a second system
re-deriving the state, or a stranger years later with the pair
still there to be read. What makes the determiner the determiner
is standing outside the pair, reading from the record itself, and
binding the reading back into the record. ∎

The count is a floor, not a census. The argument establishes that
three grades are necessary and that these three suffice for a
determination; it does not establish that there are exactly three.
Signed and anchored records (OPEN-2) plausibly assemble into
further grades above the third, and nothing here classifies them.

---

## 1.8 The alphabet has no sinks

One clause of GEN 03 belongs to this chapter because it constrains
what the fold can ever output. The disposition alphabet `D` of
Definition 1.1.4 has **no sinks**: for every disposition `d ∈ D`,
the consequence of `d` is itself a candidate next transition. An
ALLOW's consequence crosses onward. A DENY's predicate is a
specification a later proposal can meet or a build can cure.
FAIL_CLOSED holds its evidence for the crossing that reopens it.
NONCE records that nothing crossed, which is itself a state a later
transition reads. The transition graph therefore has no terminal
node, and two consequences follow for the mathematics of the fold.

**Consequence 1.8.1 (finished-ness is not a fold value).** No
evaluation of `state(C, Step)`, over any chain, yields "the system is
finished," because no disposition terminates the graph. A claim of
finished-ness asserted as a state is therefore not derivable; it is a
claim about the record, graded as a claim, and under GEN 03 §2 it is
a defective record of the same class as a recorded field that
disagrees with its recomputation (Field Discipline 1.4.5): named,
never silently trusted, never silently corrected in place.

**Consequence 1.8.2 (quiescence is relative to a horizon).** The
system can be quiescent, and quiescence is definable, but only as a
derived property relative to a named horizon: no standing proposal
within the vicinity of a chain's crossings inside that horizon.
Formally, quiescence is a predicate `Q(C, V, H)` over a chain, a
vicinity, and a horizon, evaluated by folding; it is not a state any
component declares. As density increases, vicinities fill and rest
horizons shorten. Rest is a property of neighborhood density relative
to a horizon, not of a state. The full development of the alphabet,
and of the crossings that issue its values, is Chapter Three's; this
chapter needs only the constraint: the fold accumulates, and nothing
it accumulates is an end.

---

## 1.9 What this chapter does not derive

The derivations above close. What follows is the census of the points
at which they stop, each named as an open predicate, in the order the
chapter met them. A reader who knows exactly where a construction's
proofs run out holds the construction correctly; a reader who does
not will eventually be sold the construction as more than it is.

**OPEN-1 (Assumption 1.0.3): COLLISION_RESISTANCE(sha256).** Every
binding result in the chapter (Proposition 1.2.4, the seal, the head
as a binding over the whole chain) is conditional on the collision
and second-preimage resistance of a public hash function. This is an
imported assumption of cryptography, believed on evidence external to
this record, not a theorem of it. If it falls, the chapter's
constructions degrade to exactly the grade the fall specifies, and
not one step further in either direction.

**OPEN-2: PROVENANCE(genesis).** Replay proves internal agreement,
not authorship. Nothing in §§1.2 to 1.6 binds a chain to its
originator: the wholesale rewrite of Remark 1.2.5 is well-formed, and
two custodies can hold copies of one fabrication (Non-claim 1.5.5).
Binding a chain to a signer is a signature's act; binding a state to
a place and time outside the chain is an anchor's act. Each of those
acts can itself be receipted and examined, but neither is produced by
replay, and neither may be smuggled into a replay verdict. While a
chain is unsigned and unanchored, its provenance stands unbound, and
the honest verdict says so. Who may act, and what their acts bind, is
Book Two's subject and Chapter Two's.

**OPEN-3: STEP_CLOSURE(Step).** Every fold result is parametrized by
the step rule (Definition 1.1.3, Remark 1.3.5). The production rule,
GTG's disposition function over predicates A1 to A8, stands at INITIAL
EXECUTABLE SPECIFICATION: FORMAL_DRAFT_COMPLETE and
INTERNALLY_VALIDATED, with mathematical closure and independent
verification false by its own claims, and its completion criteria
name the remaining research program (proof and counterexample
development for theorem candidates; independent implementations;
interoperability; adversarial boundary testing). This chapter proves
that the fold is correct relative to a named rule. That the named
rule is complete, that no arising case falls outside its predicates,
is not proved here and is not claimed by its source.

**OPEN-4: COMMIT_PATH_EXCLUSIVITY (Transition Table candidate
TT-PC-003), open.** Replay verifies the record presented to it. It
does not and cannot verify that the record is the whole record: that
no transition affecting the state occurred off the chain, through a
path the chain does not receipt. The claim that the receipted path is
the only path by which the state can change is a property of the
system's construction, not of its record, and as a filed proof
candidate it stands open. Until it closes, every replay verdict
carries an unstated premise that the reader must supply from outside
the mathematics: that the chain offered for replay is the chain there
is. A verification that passes over an incomplete record is a
verification of the part, wearing the whole's clothes, and the
chapter names the gap rather than dressing it.

**OPEN-5: REPLAY_PRESERVATION (TT-PC-004), open in general.** Theorem
1.6.2 proves replay soundness for the construction defined in this
chapter: these entries, this linkage, this fold. The general
candidate, that receipts as actually kept across the system's
surfaces suffice in every case for deterministic replay, that no
surface's record silently omits a field the fold needs, stands open.
Exercise-grade MATCHes on named surfaces are evidence toward it, each
at its named span and depth; they are not the general theorem, and
this chapter does not present them as one.

**OPEN-6: the table's own derivation.** Chapter One takes `aspect`
and the transition table's rows as given (Definition 1.1.2). The
filed candidates stand in mixed states: region derivation proved
under its definitions (TT-PC-001); sandbox necessity proved under its
axioms (TT-PC-002); registry coverage (TT-PC-005) and the
external-framework alignment candidate (TT-PC-006) open; and the
table's mathematical, proof, and validation candidates remain pending
source-confirmed extraction from the canonical source, a gap the
goal's source base records as not yet closed. The mathematics of
later chapters inherits this standing exactly as stated and builds
nothing on a stronger version of it.

**OPEN-7: the standing of GEN 03.** Sections 1.3 and 1.8 use the
clauses of the language spec's GEN 03, which stands as a working
draft, authority NONE, not filed. Its three clauses are used here as
stated. Their determination through the Sandbox's own process stands
open, and if that process amends them, this chapter's dependent
statements (Corollaries 1.3.3 and 1.3.4, Consequences 1.8.1 and
1.8.2) are to be re-derived against the amended text, not assumed to
survive it.

---

## Notation index

- `canon(o)`: canonical serialization of `o` (Definition 1.0.1).
- `sha256(b)`: SHA-256 digest of byte string `b`, 64 hex characters.
- `o \ f`: object `o` with field `f` removed (strip rule, 1.0.4).
- `S`, `T`: state space; transition set (1.1.1, 1.1.3).
- `τ = (aspect, from, to, cost, body)`: a transition (1.1.2).
- `Step`: a step rule, `S × T → S ∪ {FAIL}` (1.1.3).
- `D`: the six-value disposition alphabet (1.1.4).
- `e`, `hash(e)`: an entry and its recomputed digest (1.2.1).
- `C = (e_0, ..., e_n)`, `head(C)`: a chain and its terminal anchor
  (1.2.3).
- `state(C, Step)`, `σ_k`: the fold and its intermediate states
  (1.3.1).
- `pair_id`, `pair_anchor`: derived pair identifier and the second
  entry's pointer to the first (1.4.1).
- `table_digest`, `row_digest`: a table's recomputation record and a
  row's digest (1.4.4).
- `π(e)`: the counterpart projection of an entry (1.5.1).
- Verdict tuple: `(outcome, span, depth, Step, terminal anchor)`
  (Rule 1.6.5).
- OPEN-1 to OPEN-7: the chapter's named open predicates (§1.9).

Chapter One derives the receipt: a transition carrying its evidence
as one object; a chain whose head binds its whole history; a fold by
which state is derived and never merely reported; a pair whose
disagreement has an address; a replay any stranger can perform, whose
verdict asserts exactly the checks performed and no more; and a
determination that binds a reading back into the record for the next
reader. The question the mathematics deliberately leaves standing at
the chapter's edge is the one Book Two takes up, and Chapter Two
derives: the fold can show that an act was recorded and what state it
produced. It cannot show that the actor held the standing to act.
*Who said you could* is a derivation of a different kind, and it
begins from the record this chapter built.

---

*(Mathematical Set, Chapter One, amendment generation 01.)*

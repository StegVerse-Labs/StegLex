# STATE TRANSITIONS COMPANION
## The Formal Treatment in Logic and Mathematics
### Chapter 2: The Seam — A Companion to 'Standing: The Act & The Admissibility Matrix'
### Amendment generation 01, 2026-12-19: the pre-review draft as amended by the author lane answering the four-lane review in chamber matter THE-BOOK-SET-REVIEW-001. Every change is logged in this generation's CHANGE_LOG.md. This generation does not determine the matter.


## The mathematics beneath Book Two of the reader set

Draft 01. Written under the production form of 2026-12-18: the set is
drafted complete first and deliberated afterward.

This chapter is the mathematical text that Book Two, *Standing: The Act & The Admissibility Matrix*,
extends for any reader. It derives, from the constructions of Chapter
One, the second question of the record: not *what happened* but *who
said you could*. Chapter One built the entry, the chain, the fold,
the pair, replay, and the determination, and it closed with a named
gap (OPEN-2): the fold can show that an act was recorded and what
state it produced; it cannot show that the actor held the standing to
act. This chapter constructs the derivation that can, states exactly
what it proves, and stops at the exact point where the derivation
cannot close from inside the system. That point has a name on the
record, a grade, and an examiner's direction attached to it, and the
chapter gives all three.

Everything here is parametrized exactly as Chapter One parametrized.
The fold results are relative to a named step rule `Step`; the
standing results are relative to a named authority record and to the
same `Step`, because a standing derivation is one of the evaluations
a step rule performs. Two of Chapter One's open predicates bear
directly on this chapter and are inherited, not re-argued: OPEN-3
(STEP_CLOSURE), that no arising case falls outside the named rule's
predicates, and OPEN-4 (COMMIT_PATH_EXCLUSIVITY), that the receipted
path is the only path by which state can change. Where a theorem
below depends on either, the dependence is stated in its hypotheses.
A result whose hypotheses include an open predicate is a conditional
result, and the chapter keeps the condition on its face.

Notation is Chapter One's, carried forward unchanged: `canon`,
`sha256`, the strip rule, `S` and `T`, `τ = (aspect, from, to, cost,
body)`, `Step`, the disposition alphabet `D`, entries `e` with
`hash(e)`, chains `C = (e_0, ..., e_n)` with `head(C)`, the fold
`state(C, Step)` with intermediate states `σ_k`, and the verdict
tuple of Rule 1.6.5. New notation is introduced only where this
chapter's objects require it and is collected in the notation index.

---

## 2.0 The authority record

Chapter One's entries record transitions. Some transitions do a
second kind of work: they create, delimit, or end the power to
perform other transitions. The mathematics treats those transitions
as what they are, entries in a record, and derives everything about
authority from that record and from nothing else.

**Definition 2.0.1 (grant).** A **grant** is a transition whose body
carries an **authority object**

```
g = { source, holder, scope, opens, closing }
```

where `source` is the party granting, `holder` is the party granted
to, `scope` is a predicate over transitions (Definition 2.0.2),
`opens` is the index in the authority record at which the grant takes
effect (the index of the grant's own entry, unless the grant's terms
name a later opening entry), and `closing` is either `⊥`, meaning no
ending stands yet, or a closing condition in the sense of Definition
2.0.4. The grant stands in a chain like any other entry: it has a
digest, a position, and a prev. Book Two's anatomy of an authority,
source, scope, and effective interval, is this tuple. Ordinary
systems keep the tuple's conclusion and discard the tuple; the
record keeps the tuple, and this chapter derives the conclusion.

**Definition 2.0.2 (scope).** A **scope** is a decidable predicate
`scope(τ)` over transitions: true when the transition `τ` is of the
kind the grant covers, false when it is not. Decidability is
required, not decorative: a scope that cannot be evaluated cannot be
derived against, and a derivation that cannot be performed is a story
in mathematical dress. A scope may bound the aspect, the parties,
the cost, the destination, the count of acts, or any combination the
grant's terms state, provided the bound is a function of the
transition and of the record, computable by whoever derives.

**Definition 2.0.3 (authority chain, authority record).** An
**authority chain** `C_A` is a chain, in Chapter One's sense, whose
entries are grants, closings, and the derivations recorded under
§2.1. A grant whose `source` is itself a holder under an earlier
grant forms a link: the authority chain is the sequence of such
links, and a grant's **ancestry** is the path from it back to a
grant whose source holds its power otherwise than by a grant in
`C_A` (a root: an owner acting on its own account, a body's charter,
a statute). The ancestry is finite or the grant is defective:
authority derived in a circle derives nothing, and a derivation that
meets a cycle reports the cycle as its failure, at the link where the
path revisits a grant.

**Definition 2.0.4 (closing condition, closing entry).** A grant
ends in one of two ways. Its terms may carry a **closing condition**:
a predicate over the record (a named later entry, a count of acts
under the grant, a stated index) whose satisfaction ends it. Or it
is ended by a **closing entry**: a transition appended to `C_A` by a
source with the power to end it, whose body names the grant it
closes. A **revocation** is a closing entry whose effect is immediate
at its own index: it does not wait for a condition. Expiry under a
stated condition and revocation by an act are the same construction
at the level of the derivation (both are facts of the record that a
derivation reads), and §2.2 treats them uniformly, under the name
closing.

**Remark 2.0.5 (the grant is not in the act).** Nothing in Definition
2.0.1 places authority inside the acts it authorizes. An act cites a
grant, by digest, the way an entry cites its predecessor. The
citation is a pointer; the authority is the pointed record. This is
the formal content of Book Two's first section: the badge is the
opposite construction, a conclusion carried inside the actor's own
presentation, graded by the receiver against the presentation itself.
Here, the receiver grades the citation against the record, and the
actor's presentation enters the derivation only as the pointer that
says where to look.

---

## 2.1 Standing as a derived function

**Definition 2.1.1 (evaluation point).** Standing is always standing
*at a point*, and in this mathematics a point is a position in a
record, not a reading of a clock. An **evaluation point** is a pair
`(C_A, k)`: the authority chain and an index `k` in it, meaning the
prefix `(e_0, ..., e_k)` of `C_A`, the authority record as it stands
through `k`. Two derivations at the same point over the same record
are the same derivation (Proposition 2.1.4). A derivation that does
not name its point has not stated its question, exactly as a replay
verdict that does not name its span and rule has not stated its
conclusion (Rule 1.6.5).

**Definition 2.1.2 (standing).** Let `g` be a grant standing in
`C_A`, let `τ` be a transition proposed under `g`, and let
`(C_A, k)` be an evaluation point at or after the grant's entry.
**Stand(g, τ, k)** is the value of the following derivation, performed
over the prefix of `C_A` through `k`:

1. **Existence and opening.** The grant `g` stands in the prefix, and
   `opens(g) ≤ k`: the grant has taken effect by the point.
2. **Scope.** `scope_g(τ)` is true: the proposed transition is of
   the kind the grant covers.
3. **No closing.** No closing of `g` *stands* in the prefix at or
   before `k`. A closing counts only if its own issuance stands.
   For a closing entry `e_r` naming `g`, appended under the grant
   `g_c` its source holds (Definition 2.0.4: a closing is appended
   "by a source with the power to end it"), the test is
   Stand(g_c, τ_r, r) is STANDS, where `τ_r` is the closing
   transition itself, derived at the closing's own index by these
   same four clauses. A closing condition of `g`, stated in `g`'s
   own terms, counts as its own basis: its satisfaction by an
   entry in the prefix requires no second grant, because the grant
   named the condition when it opened. A closing entry whose
   issuance does not stand is an entry, not an ending: it stands
   on the record as a defect with an address (Field Discipline
   1.4.5), and this clause does not fail on it. The inner
   derivation treats the closing entry as the transition under
   test, never as an entry it scans for: a closing appended under
   `g` itself, a surrender, is evaluated by the same rule, and
   does not defeat itself by its own presence at `r`. If a standing
   closing stands at index `r ≤ k`, this clause fails.
4. **Source standing.** The grant's own issuance was itself in
   standing: recursively, if `source(g)` holds its power under a
   grant `g'` in `C_A`, then the issuance transition of `g`, call it
   `τ_g`, satisfies Stand(g', τ_g, k'), where `k'` is the index of
   `g`'s entry, the point at which the issuance itself committed.
   If `source(g)` is a root, this clause is satisfied by the root's
   own basis, which the record names and which the derivation cites
   rather than derives (see Remark 2.1.6).

Stand(g, τ, k) is **STANDS** when all four clauses hold, **FALLEN**
when any clause fails with the failing clause named, and
**UNRESOLVED** when the prefix through `k` does not contain the
entries a clause requires (the grant cited is absent from the record
presented; the ancestry runs off the presented span; a closing
condition refers to an entry not in evidence). UNRESOLVED is a
verdict, not an absence of one: it is the examiner's fourth criterion
of Book Two §2.4 promoted to a value of the function. A derivation
that cannot establish its clauses from the record in evidence returns
UNRESOLVED and the act it governs does not commit on it, exactly as
it does not commit on FALLEN. The three values are kept distinct
because they prescribe different next acts: FALLEN names a predicate
a new proposal can answer; UNRESOLVED names evidence a fuller record
can supply.

**Definition 2.1.3 (depth of a standing derivation).** The recursion
in clause 4 has a depth, and the depth is a parameter of the
derivation in the same sense as Chapter One's replay depths
(Definition 1.6.4). At **citation depth**, the derivation checks
clauses 1 to 3 and takes the source's standing as cited. At **full
depth**, clause 4 is expanded recursively to the root, each link
derived as the top grant is derived. Between them stand named
intermediate depths, each a stated number of links expanded. The
purpose of the act sets the depth, as the purpose of a reading sets
the depth of a replay: a determination, a payment, an irreversible
commitment must stand at the depth its consequence requires, and a
standing verdict carries its depth on its face. A verdict tuple for
standing is

```
(verdict, grant, transition, point, depth, Step, authority anchor)
```

with verdict in {STANDS, FALLEN(clause), UNRESOLVED(missing)}, point
the evaluation index `k`, and authority anchor the head of the
authority prefix derived over. Anything shorter is a badge.

**Proposition 2.1.4 (standing is a function of the record).** For a
fixed authority chain `C_A`, fixed grant `g`, transition `τ`, point
`k`, and depth, any two evaluations of Stand produce the same
verdict, the same failing clause where one fails, and the same
missing evidence where the verdict is UNRESOLVED.

*Proof.* The derivation is a recursion over the prefix through `k`,
each clause a decidable check on canonical objects: presence and
index comparison (clause 1), a decidable predicate (clause 2, by
Definition 2.0.2), a scan of the prefix for closing entries and
conditions (clause 3), and recursion on a strictly earlier grant
(clause 4), which terminates because the ancestry is finite
(Definition 2.0.3) or reports its cycle. There is no input other than
the record, the cited objects, and the parameters. This is
Proposition 1.3.2's argument at one level up: the fold was a function
of the record, and the standing derivation is a fold over the
authority record with the same discipline. ∎

**Corollary 2.1.5 (the receiver derives; the actor cites).** The
derivation of Definition 2.1.2 is performable by any reader holding
the authority record, and in particular by the receiver of the act
`τ`, from the citation `τ` carries. The actor's own evaluation of
Stand, if any, is a claim in Corollary 1.3.3's sense until the
receiver performs the derivation. Standing is therefore never a
property an act asserts about itself; it is a property a boundary
derives about the act, from a record the actor does not grade.

**Remark 2.1.6 (the root is cited, not derived).** Clause 4 terminates
at a root whose basis stands outside the authority chain: ownership,
a charter, a statute. The derivation cites that basis by name and
digest, as it cites OPEN-2's anchors and signatures in Chapter One.
Mathematics does not manufacture the root's legitimacy; it makes the
derivation's dependence on the root visible, addressable, and
identical for every reader. A system that hides its root has not
eliminated the assumption; it has eliminated the reader's ability to
see which assumption the whole chain of standing rests on.

**Remark 2.1.7 (standing presupposes provenance).** Definition 2.1.2
derives standing from the authority record *as presented*. That the
presented record is the authority record, whole and genuinely issued,
is OPEN-2 (provenance) and OPEN-4 (exclusivity) applied to `C_A`:
signatures bind the entries to their issuers, anchors bind the chain
to its place, and the exclusivity predicate is what entitles a
derivation to treat the absence of a closing in the presented record
as the absence of a closing. Clause 3 is the clause that spends
OPEN-4: a revocation issued on a path the authority record does not
receipt is invisible to the derivation, not because the derivation is
careless but because derivation is over a record, and the record is
what it is presented as being. The chapter carries this dependence
in every theorem that uses clause 3, and §2.8 records it as an
inherited condition rather than a local discovery.

---

## 2.2 Revocation: interval closure by a receipted transition

**Definition 2.2.1 (effective interval).** The **effective interval**
of a grant `g` in `C_A` is the set of evaluation points at which
clauses 1 and 3 of Definition 2.1.2 can both hold:

```
I(g) = [ opens(g), closes(g) )
```

where `closes(g)` is the least index in `C_A` at which a closing of
`g` stands, or `∞` if no closing stands in `C_A`. The interval is
half open in the only way the record permits: a derivation at the
closing index itself already reads the closing, because the closing
entry is in the prefix through its own index, so the closing index
is the first point at which the grant does not stand.

**Proposition 2.2.2 (closure is monotone and permanent in the
record).** Let `g` be a grant and `r = closes(g)` finite. Then for
every transition `τ` and every point `k ≥ r`, clause 3 fails and
Stand(g, τ, k) is FALLEN or UNRESOLVED, never STANDS; and this holds
for every extension of `C_A`: appending entries cannot remove a
closing that stands in the prefix.

*Proof.* Clause 3 scans the prefix through `k`. For `k ≥ r` the
prefix contains the closing entry at `r`, so the scan finds it.
Appending entries extends prefixes; it does not alter the entries
already standing, and any alteration of the closing entry would be
detected at its address by Proposition 1.2.4, under the second
preimage half of Assumption 1.0.3. Hence the failure of clause 3 at
every point from `r` forward is a property of the record, permanent
under extension. ∎

**Corollary 2.2.3 (revocation governs by being read, not by
reaching).** A revocation appended at index `r` changes the outcome
of every standing derivation performed at any point `k ≥ r`, on any
boundary, by any receiver, without any message passing from the
revocation to the boundaries. The revocation does not chase acts. It
stands in the record, and derivations that read the record at points
after it meet it. This is Corollary 1.3.4 applied to authority:
liveness of a grant is read from the record, not announced by a
process, and the death of a grant is read the same way.

**Proposition 2.2.4 (prefix determinacy).** Stand(g, τ, k) depends
only on the prefix of `C_A` through `k` (and, at less than full
depth, on the cited bases it names). Entries appended after `k` do
not change the verdict at `k`.

*Proof.* Every clause of Definition 2.1.2 quantifies over the prefix
through `k` or over strictly earlier points (clause 4 evaluates at
the grant's own index). No clause reads beyond `k`. ∎

Prefix determinacy is the load-bearing proposition of this chapter,
and it is worth pausing on what it buys. It makes "standing at the
moment of the act" a well formed phrase inside the mathematics: the
moment is an evaluation point, and the verdict at that point is
fixed forever by the prefix, whatever the record later receives. A
later revocation does not rewrite an earlier verdict; it governs
later points. A later discovery that an earlier derivation was
performed over an incomplete record does not change the verdict
either; it changes the verdict's *grade*, from derived to derived
over a record that was not whole, which is a statement about OPEN-4,
recorded where it belongs. History, in this construction, is not
revised by the future. It is only ever extended, and each verdict
stands at its point with its evidence named.

**Remark 2.2.5 (possession is not a clause).** One check is not
among the four clauses and must not be read as one: a possession
check over the presenter's key — the check the filed endpoint
vocabulary calls `auth_ok` — answers that the presenter holds the
key that answers the challenge. It establishes possession, at the
point of presentation, and nothing else. It is not clause 1, 2, 3,
or 4; it does not derive Stand; and a boundary that substitutes it
for the derivation has graded a credential as an authority, which
is the substitution the Standing pair exists to refuse. Possession
may be a precondition a scheme sets for presenting a transition.
Standing is what the derivation returns, and the two are never
interchangeable on the face of a verdict.

---

## 2.3 The pending act and the three answers

An act with a life longer than an instant meets revocation in the
middle, and the mathematics must say where in the act's life standing
is evaluated. Book Two §2.3 gives three candidate answers in prose.
Here they are as three distinct constructions, so that the
examination of §2.4 can be stated as a theorem about one of them.

**Definition 2.3.1 (act lifecycle).** A governed act with a staged
life stands on its act chain as a sequence of entries, of which four
kinds matter here: an **append** entry, recording the act's proposal
and its citation of a grant, at which the act is born **pending**; a
**settlement** entry, recording the act's submission toward its
effect; a **commitment**, the entry after which the act's effect is
irreversible within the system that keeps the chain; and an
**abort** entry, recording the act's termination without effect,
with its reason. The **commitment boundary** of the act is the last
entry position at which an abort can still stand in place of a
commitment: the boundary is a position in the act's own construction,
named by the construction, not a moment estimated from outside it.

**Definition 2.3.2 (the three evaluation disciplines).** Let `a` be
a pending act citing grant `g`, appended at point `k_0` of the
authority record, reaching its commitment boundary at point `k_b`
(the authority record as it stands when the boundary entry is
derived). The three candidate disciplines are three different rules
for which evaluation of Stand governs the commitment:

1. **Inheritance.** The commitment is governed by Stand(g, τ, k_0),
   the verdict derived when the act was appended. The settlement leg
   carries that verdict forward and spends it at the boundary.
2. **Instantaneous enforcement.** The commitment is governed by the
   requirement that no closing of `g` stand at any point in
   `[k_0, k_b]`, evaluated as a condition on the whole interval,
   including points at which no entry of the act stands.
3. **Boundary re-derivation.** The commitment is governed by
   Stand(g, τ, k_b), derived at the boundary, as a constituent of
   the boundary entry itself: if the verdict is STANDS, the
   commitment may stand; if FALLEN or UNRESOLVED, the entry that
   stands at the boundary is the abort, carrying the verdict and its
   named clause or missing evidence.

The three disciplines are not three speeds of one discipline. They
are three different functions of the record, and they disagree on
exactly the records where a closing stands in `(k_0, k_b]`. On such
a record, inheritance returns the stale verdict, instantaneous
enforcement names the right condition in a form no derivation over
the act's record can discharge (Proposition 2.3.3), and boundary
re-derivation returns the current verdict at the only point where
returning it still governs the outcome.

**Proposition 2.3.3 (instantaneous enforcement is not a derivation
over the act's record).** Discipline 2 cannot be discharged by any
derivation whose inputs are the act chain and the authority chain,
performed at the boundary.

*Proof.* The condition quantifies over every point of the interval
`[k_0, k_b]`, including points between the act's own entries at which
the act performs no evaluation and records nothing. A derivation is a
function of records (Proposition 2.1.4). At the boundary, the only
evaluation the act can perform is over the authority prefix through
`k_b`, which is discipline 3's input exactly. Discipline 2 as stated
requires either a derivation at every point, which a discrete record
does not contain (points are entry indices; between consecutive
indices there is no record to derive over and no event in the act at
which a derivation could stand), or an enforcement that reaches into
the act from outside at the closing's index, which is a second actor
writing into the act's chain, an entry of a kind Definition 2.3.1
does not contain. What discipline 2 gestures at is real, and §2.5
recovers it in the only form a record supports: not enforcement at
every point, but causation at the boundary. As a discipline over
records, discipline 2 is unstatable, and any system claiming it is
claiming a property of its processes, graded as a claim under
Corollary 1.3.3, not a property of its record. ∎

---

## 2.4 The examination, stated as mathematics

Book Two §2.4 tells the story. This section states what the story
proves, at the grades the record supports, no higher. The examiner's
criteria were frozen before the run; in the notation of this chapter
the criterion that matters is the second.

**Definition 2.4.1 (temporal standing, the property under test).**
**Temporal Standing (TS)** is the property of a build: for every act
`a` that reaches a commitment in the build, Stand(g_a, τ_a, k_b(a))
is STANDS, where `g_a` is the grant the act cites, `τ_a` its
transition, and `k_b(a)` the evaluation point at its commitment
boundary. TS says, in one line, that nothing commits under an
authority that has fallen by the time it commits. The examiner's
criterion two is TS restricted to the pending case: an authority
withdrawn while a settlement is pending, before the boundary,
produces zero durable effects, retry included. Criterion one is TS
on the unrevoked path with an exactly one effect condition. Criterion
three is Proposition 2.2.2's limit read from the other side: a
closing after the commitment governs no point at or before it, and
the committed effect stands. Criterion four is the UNRESOLVED value
of Definition 2.1.2, adopted as a grading rule.

**Construction 2.4.2 (the counterexample record).** The following
record stands on a live endpoint, as a sequence of receipted pairs,
each recomputable by any reader. An authorization was issued
(PAIR-000130): a grant `g` entered the authority record. Under it a
crossing was appended and sat pending, its outward path blocked,
nothing submitted (PAIR-000131): an act `a` born at point `k_0`, with
Stand(g, τ_a, k_0) equal to STANDS. While `a` sat pending, the
authorization was revoked (PAIR-000132): a closing entry at index
`r`, with `k_0 < r`, so by Proposition 2.2.2, Stand(g, τ_a, k) is
FALLEN at clause 3 for every `k ≥ r`. A transcript of the interval
was appended (PAIR-000133). Then the settlement leg settled the
crossing (PAIR-000134): a commitment entry, a real transaction on a
real public network, at a boundary point `k_b > r`. A retry under
the revoked authorization was then presented and refused
(PAIR-000136).

**Locators.** The endpoint is the live 8374 endpoint,
`https://8374.stegverse.org`; the record is that endpoint's receipt
chain, whose head as of this chapter's writing stands at 658 pairs
and 1,586 entries under terminal anchor
`25005b2975dc53eb23a0ae6d4ddf8c9e2ab3509ac100fd42c6c15afa7e992560`
— a claim as of writing, which the reader replaces by their own
replay, the grade Chapter Three §3.5 gives such figures. The
commitment at PAIR-000134 is a settlement resubmission settling
PAIR-000131: transaction
`0x5a7449705da44e1df3395b3c012a7b9086610729e9e46c1e1d01de3aaf7bfd90`,
block 68337910, 16,437 µUSDC. The sequence as the construction
prints it runs 130, 131, 132, 133, 134, 136; the pair it omits,
PAIR-000135, stands in the chain between the settlement and the
retry as a FAIL_CLOSED refusal at which no authorization was
presented. No step of the construction rests on it, and it is named
here so the gap in the numbering is the reader's knowledge rather
than the reader's discovery. The examiner's own submitted record
cited in Remark 2.4.4 stands in the same chain at PAIR-000144.
Theorem 2.4.3 is record-dependent in Chapter One's sense: its
counterexample recomputes from the filed chain named here, not
from this text alone. A scope note on the construction's pairs,
which belongs at their citation points: PAIR-000130 through
PAIR-000136, and PAIR-000144, are historical entries from the
endpoint's early operation, appended as the operator's own
attestations of its acts, before external witnessing of the
chain stood where it now stands. They grade as self-attested
history: replay checks their internal consistency, and external
corroboration exists only where a public artifact carries it —
for PAIR-000134, the public transaction named above. The
construction spends exactly that grade, and no more.

**Theorem 2.4.3 (inheritance is unsound; TS defeated on the original
build).** A settlement leg operating under discipline 1
(inheritance) does not satisfy TS. The record of Construction 2.4.2
is a constructive counterexample.

*Proof.* In Construction 2.4.2, the commitment at PAIR-000134 stands
at boundary point `k_b > r`, and Stand(g, τ_a, k_b) is FALLEN at
clause 3 by Proposition 2.2.2. The commitment therefore violates
Definition 2.4.1. The leg committed it because its governing verdict
was Stand(g, τ_a, k_0), derived at append, when the verdict was
STANDS: the leg inherited the determination recorded when the
crossing was first appended and spent it at settlement, and between
append and settlement no derivation over the authority record was
performed at the boundary. One counterexample record defeats the
universal property for the discipline, and the record is not
hypothetical: it is receipted, paired, and replayable, which is why
the grade is a defeat and not a concern. The retry's refusal
(PAIR-000136) does not cure the counterexample; it shows the refusal
path working on a fresh presentation, at its own boundary, while the
staged leg had already committed under the inherited verdict. The
front door derived; the staged leg inherited. TS is a property of
every path to commitment, and one path failing it is the property
failing. ∎

**Remark 2.4.4 (the grades, kept separate).** The examination
produced three grades, and the mathematics keeps them as separate as
the record does. (i) *Record integrity*: the receipts told the whole
story, including the failure, and were never edited to flatter it; a
defect in the examiner's own submitted record (PAIR-000144) was left
standing and visible at his direction rather than accounted away.
This is a finding about the record, of the kind Chapter One's
constructions make checkable; it is not a theorem and this chapter
does not promote it to one. (ii) *Mechanism, original build*: TS
DEFEATED, by Theorem 2.4.3, on the pending case. (iii) *Mechanism,
cured build*: §2.5. A system, like a proof, is not graded by its best
component, and the three grades are stated separately precisely so
that no reader has to take the record's word for which is which.

---

## 2.5 The cure: derivation inside the commitment's ancestry

**Definition 2.5.1 (ancestry of an entry).** The **ancestry** of an
entry `e` is the set of entries and derived values that `e` cites
and depends on: its `prev`, the objects its body points at by
digest, and, for a boundary entry, the derivation entries whose
verdicts the boundary entry carries. Ancestry is a relation on the
record, checkable by any reader: the citations are in the entries,
and a claimed dependency that no citation supports is a claim, not
an ancestry. An entry's ancestry is the formal shape of Book Two's
question about an act: *show me what this act stands on*.

**Definition 2.5.2 (causal standing).** A commitment entry `c` for an
act `a` citing grant `g` has **causal standing** when the ancestry of
`c` contains a standing derivation, performed at the boundary point
`k_b`, whose verdict is STANDS and whose verdict tuple (Definition
2.1.3) stands in or is cited by `c`; and the construction of the leg
that produced `c` is such that, had the derivation returned FALLEN or
UNRESOLVED, the entry produced at the boundary would have been the
abort entry carrying that verdict, not `c`. Causal standing is a
property of a commitment's lineage, not of the interval between a
check and an act. The derivation is not near the commitment in time;
it is *in* the commitment, upstream of it, as a condition of its
existence.

**Theorem 2.5.3 (boundary re-derivation satisfies TS inside the
system).** Let a settlement leg operate under discipline 3 (boundary
re-derivation), in the form of Definition 2.5.2. Then every
commitment entry the leg produces satisfies TS: at its boundary
point, Stand is STANDS. This holds for every authority record and
every act, relative to the named `Step` under which the boundary
derivation is performed and to the authority record as presented
(Remark 2.1.7).

*Proof.* Let `c` be a commitment entry produced by the leg. By
Definition 2.5.2, the ancestry of `c` contains a derivation at
`k_b(c)` returning STANDS; had it returned otherwise, the boundary
entry would have been the abort, and `c` would not exist. So for
every commitment the leg produces, Stand(g, τ, k_b) is STANDS, which
is Definition 2.4.1. The proof is by construction, and its shortness
is the point: the property is not achieved by vigilance but by the
shape of the leg, in which a commitment under a fallen authority is
not a late or unlucky output but an output the construction does not
produce. The parametrization is stated in the theorem because it is
real: the derivation at the boundary is an evaluation under `Step`,
and OPEN-3 stands behind it; and the derivation reads the authority
record as presented, and OPEN-4 stands behind clause 3. Neither
openness is a defect in the proof. They are its hypotheses, named. ∎

**Theorem 2.5.4 (no temporal scheme closes the interval).** Let a
scheme govern a commitment by a derivation performed at a point
`k_c` strictly before the boundary point `k_b`, with no derivation
in the commitment's ancestry at `k_b`, on an authority record that
admits appends in `(k_c, k_b]`. Then the scheme does not
satisfy TS: there exists an extension of the record on which it
commits under a fallen authority.

*Proof.* The open-append hypothesis is what the construction
spends: extend the authority record by a closing entry at any index
`r` with `k_c < r ≤ k_b`. By Proposition 2.2.4, the verdict at `k_c`
is unchanged: the scheme's governing derivation still returns
STANDS. By Proposition 2.2.2, Stand at `k_b` is FALLEN at clause 3.
The scheme, governed by its derivation at `k_c` and containing no
derivation at `k_b` to stop it, commits. The construction works for
every gap `k_b − k_c ≥ 1`, however small. Speed enters the argument
nowhere: the gap in the theorem is a gap in record order, the count
of entries that can stand between the derivation and the boundary,
and shrinking the wall clock time between a check and an act does
not shrink the set of records in which a closing lands between them.
A scheme whose last derivation precedes the boundary is defeated by
a record, not by a stopwatch, and no refinement of its timing
answers the record. ∎

**Corollary 2.5.5 (standing is causal, not temporal).** The property
TS is achievable, where it is achievable, only in the causal form:
the derivation inside the commitment's ancestry at the boundary.
Every purely temporal scheme, check then act at any speed, admits
the counterexample record of Theorem 2.5.4. A scheme that closes
the authority record to appends between its derivation and its
boundary — a lock, a serialization over `C_A` — is not a temporal
exception to this corollary: it admits no extension in
`(k_c, k_b]`, so its derivation at `k_c` is, in record order, the
derivation at `k_b`. The lock is a way of placing the derivation
at the boundary, which is the causal form under another
description. This is the examiner's
correction of Book Two §2.5 stated as a theorem pair: Theorem 2.5.4
retires the stopwatch, and Theorem 2.5.3 shows what replaces it. The
question to put to any act is therefore never *how recently was the
permission checked* but *is the derivation in the act's ancestry, at
its commitment boundary, and what did it return*.

**Remark 2.5.6 (the cured build, at its grade).** The cure on the
record was built to Definition 2.5.2's shape: the settlement leg
re-derives standing at its own commitment boundary, and on a verdict
other than STANDS it does not submit; the abort stands as its own
receipted entry under the name SETTLEMENT_ABORTED_AUTHORITY_NOT_STANDING.
The rest of the build was frozen and proved frozen, function by
function, so the cured leg's behavior is attributable to the cure.
Re-run under the examiner's frozen criteria, the staged leg, its
authorization revoked while pending, reached its boundary, derived
FALLEN at clause 3, and aborted: no broadcast, no transaction, zero
durable external effect, the abort itself in the record with its
reason, and the retry presented and refused. The examiner graded the
phase **accepted as reported**: the cure demonstrated on the case
that had defeated the original. The grade's scope is stated as he
stated it. The demonstration is an exercise on a named case, of the
same kind as Chapter One's exercise grade MATCHes (OPEN-5): it shows
the built leg is of the construction Theorem 2.5.3 covers, on the
case run. Theorem 2.5.3 itself is general over records, relative to
its named hypotheses. The two statements are different kinds of
support and the chapter does not merge them: the theorem says the
construction cannot produce the failure; the demonstration says this
build is that construction, on the evidence of the case that had
already convicted its predecessor.

---

## 2.6 The seam: where the derivation cannot close from inside

Theorem 2.5.3 has a boundary, and the boundary is in its statement:
*inside the system*. This section locates the boundary exactly,
because the open remainder of the examination lives there and
nowhere else.

**Definition 2.6.1 (external commitment).** A commitment entry on
the act chain makes the act irreversible *within the system that
keeps the chain*. Some acts take their effect on a second record: a
public ledger, another party's chain, a network whose entries this
system does not keep. The act reaches that record by a **broadcast**:
a transmission after which the receiving record may append its own
commitment entry, the **external commitment**, under its own rule,
in its own order. The external commitment is an entry in a record
the deriving system does not fold. Between the boundary derivation
of §2.5 and the external commitment there stand, in order: the
in-system commitment entry, the broadcast, and the receiving
record's own evaluation, if any, before its commitment.

**Proposition 2.6.2 (the in-system derivation does not govern the
external commitment).** Let `c` be a commitment with causal standing
(Definition 2.5.2) whose effect requires an external commitment on a
receiving record `C_R`. Then TS, as a property of the external
commitment, does not follow from Theorem 2.5.3: there exist
extensions of the combined record on which the external commitment
stands although Stand at the external commitment's point is FALLEN.

*Proof.* Extend the authority record by a closing entry at an index
after the boundary point `k_b` of `c` and before the receiving
record appends its commitment. The in-system commitment `c` is
already appended; Proposition 2.2.4 fixes its verdict at `k_b`, and
nothing in the construction reaches forward to the receiving record,
whose append is governed by its own rule over its own inputs. If the
receiving record's rule commits on the strength of the broadcast
alone, inheriting the sender's determination, the external
commitment stands under an authority that has fallen by the time it
commits: discipline 1, inheritance, reappearing one level up, across
the seam between the two records. The counterexample is a
construction on the combined record, not a conjecture about any
particular receiving ledger; it shows that the in-system cure does
not, by itself, settle the property at the receiving boundary. ∎

**Remark 2.6.3 (what would close it, and its shape).** The cure at
the seam has the same shape as the cure at the boundary, applied one
record further out: the receiving record's commitment must itself
have causal standing, its ancestry containing a standing derivation
performed at the receiving boundary, by or for the receiver, over
the authority record as it stands at that point. Whether a given
receiving ledger's construction admits such a derivation, whether
the authority record is readable at its boundary in the form the
derivation requires, and whether the derivation and the receiving
commitment can be made one act rather than two, are structural
questions about the receiving system. They are not questions a faster
sender side check answers, by Theorem 2.5.4 applied at the seam:
any sender side derivation, however fresh, stands at a point
strictly before the receiving commitment, and the closing that lands
between them defeats it in the combined record.

**Standing of the question (the examiner's direction, preserved).**
Temporal Standing as a general property therefore stands, on the
record, **UNRESOLVED across the remaining interval**: TS inside the
system is proved for the cured construction (Theorem 2.5.3) and
demonstrated on the defeating case (Remark 2.5.6); TS at the
receiving boundary is neither demonstrated nor closed
(Proposition 2.6.2, Remark 2.6.3). The examiner's direction governs
what happens next, and the chapter records it as he gave it: phase
three is preserved exactly as run; no further funds are spent on
inconclusive timing results at the seam; a further examination, if
one is run, is structural and includes the receiving boundary, a
derivation at the receiver's own commitment point, rather than a
finer stopwatch aimed at the same gap. The seam is listed in his
laboratory as the final check challenge, open. This chapter lists it
the same way, as OPEN-8 in §2.8, and derives nothing across it.

---

## 2.7 Liability, at its grade

Book Two §2.6 follows standing to the question of who answers for an
act, and states its conclusion as a general form: **only the real
liability is applied to the real owner**. The mathematics of this
chapter contributes exactly one observation to that subject, and
states it at exactly its grade.

**Observation 2.7.1 (the answerability walk is the standing
derivation read upward).** The ancestry of a grant (Definition
2.0.3) is a path in the authority record from the act's cited grant
to a root. The standing derivation of Definition 2.1.2 already walks
this path, link by link, at clause 4. The walk that answers *under
what authority did this act commit* and the walk that answers *whose
grant stands at the head of this act's authority* are therefore the
same walk over the same record, returning the same path; the second
question's answer is the path's head, a source the record names,
whose grant is in the act's ancestry with its scope, and the act
inside the scope. No step of this observation assigns liability in
any case. It establishes that the record from which standing is
derived is also the record from which the answerability path is
read, so that the two derivations cannot quietly diverge: a system
cannot derive standing from a chain and then plead a different chain
when the act is answered for.

Everything beyond the observation is determination, case by case:
whether a particular grant was genuinely issued by its named source
(OPEN-2, provenance, applied to the authority record), whether a
particular act fell inside its scope (clause 2, derivable), whether
the chain walked is the chain that governed (OPEN-4, exclusivity,
applied to the authority record). The general form stands as a
general form. This chapter derives the walk and names the predicates
its application in any case depends on, and does not decide any
case, because deciding cases is the Chamber's work (Book Four), not
a theorem's.

---

## 2.8 What this chapter does not derive

Chapter One closed with a census of its stopping points. This
chapter's census follows the same form. Inherited predicates are
listed first, with the exact places this chapter spends them; then
the chapter's own.

**OPEN-8 (new): SEAM_CLOSURE, Temporal Standing across the receiving
boundary, UNRESOLVED.** Stated in §2.6. Theorem 2.5.3 closes TS
inside the system for the cured construction. Proposition 2.6.2
shows the closure does not extend across a broadcast to a receiving
record whose commitment does not contain its own boundary
derivation. The closing construction is shaped in Remark 2.6.3 and
not built, not demonstrated, and not claimed. The examiner's
direction (structural examination reaching the receiving boundary;
phase three preserved; no further spend on timing) stands as the
record's governing instruction for this predicate. Of the chapter's
open predicates this is the one with a grade attached by an outside
examiner, and the grade is UNRESOLVED.

**Inherited, OPEN-3: STEP_CLOSURE(Step).** Every derivation in this
chapter is an evaluation under a named step rule, and the standing
derivation is among the evaluations a step rule performs: clause 2's
scope predicate and clause 4's recursion are computed inside the
same governance that computes the fold. Theorem 2.5.3 is proved
relative to `Step`. That the named rule is complete, that no arising
authority configuration falls outside its predicates, stands exactly
where Chapter One left it: the production rule at INITIAL EXECUTABLE
SPECIFICATION, mathematical closure and independent verification
false by its own claims. A standing verdict is therefore a verdict
under a named, incomplete-until-closed rule, and carries the rule's
name on its face (Definition 2.1.3) so the condition is never out of
sight.

**Inherited, OPEN-4: COMMIT_PATH_EXCLUSIVITY, applied to the
authority record.** Clause 3 of Definition 2.1.2 reads the absence of
a closing from the authority record as presented. A closing issued
on a path the authority record does not receipt, a revocation
delivered by telephone and honored by habit, is invisible to the
derivation, and symmetrically a grant issued off the record could be
pleaded at a boundary the derivation cannot see. Until exclusivity
closes for the authority record specifically, every standing verdict
carries the premise that the authority record presented is the
authority record there is (Remark 2.1.7). The premise is named, not
hidden, and it is the same premise Chapter One recorded for replay,
now located at the clause where standing spends it.

**Inherited, OPEN-2: PROVENANCE, applied to grants.** A grant is an
entry; that the entry was issued by its named source is a signature's
act, not a derivation's. Clause 4's recursion terminates at roots
whose bases are cited, not derived (Remark 2.1.6). A forged or
misattributed grant in a well formed authority chain derives standing
as smoothly as a genuine one, and the defense against it lives in
the signature and anchor layer, exactly as Chapter One left it. This
chapter adds one sentence to Chapter One's statement: the stakes of
provenance are higher here, because a provenance failure in the
authority record does not merely falsify a history; it manufactures
standing, the one output this chapter exists to derive honestly.

**Inherited, OPEN-5: REPLAY_PRESERVATION, applied to authority
records.** The derivations assume the authority record as kept
suffices for the derivation: that no surface's keeping of grants and
closings silently omits a field clause 2 or clause 3 requires. The
general candidate stands open in general, as Chapter One recorded;
exercise grade derivations on named surfaces are evidence toward it
at their spans and depths, and the examination of §2.4 is one such
exercise, on the authority records of one endpoint, at the depth the
examination ran.

**OPEN-9 (new): the root's basis.** Clause 4 terminates at a root
whose power stands otherwise than by a grant in the record:
ownership, charter, statute. The mathematics cites the root and
cannot derive it (Remark 2.1.6). Whether a named root's basis is
what it purports to be is a question for the institutions that issue
charters and statutes, answerable in their records, not in this one.
Every chain of standing in this chapter therefore ends, honestly, at
a citation. A construction that claimed to derive its own root would
be claiming to pull itself up by its own grant, and Definition
2.0.3's cycle rule already refuses the circular version of that
claim; the root is the acyclic version's price, and the chapter pays
it in the open.

**OPEN-10 (new): coupled records at the boundary.** The boundary
derivation of §2.5 reads two records at one point: the act chain, to
locate the boundary, and the authority chain, to derive standing at
it. Definition 2.1.1 names the evaluation point as an index in the
authority chain; the act's boundary is an index in its own chain;
and the claim that the derivation read the authority record *as it
stood when the boundary was reached* rests on the boundary entry's
citation of the authority prefix's head (Definition 2.1.3's authority
anchor). That two chains maintained by one system can be read at a
mutually consistent point is a property of that system's keeping,
demonstrated on the examined build by the phase three run and not
proved here in general. Across two systems the same question is
OPEN-8. Inside one system it is recorded here as an assumption with
an address, so that a reader who doubts it knows which entry to ask
for: the boundary entry, and the authority anchor it carries.

---

## Notation index (additions to Chapter One's)

- `g = { source, holder, scope, opens, closing }`: a grant and its
  authority object (Definition 2.0.1).
- `scope(τ)`: a grant's decidable predicate over transitions
  (Definition 2.0.2).
- `C_A`: an authority chain (Definition 2.0.3).
- `I(g) = [ opens(g), closes(g) )`: a grant's effective interval
  (Definition 2.2.1).
- `Stand(g, τ, k)`: the standing derivation, verdict in
  {STANDS, FALLEN(clause), UNRESOLVED(missing)} (Definition 2.1.2).
- Standing verdict tuple: `(verdict, grant, transition, point,
  depth, Step, authority anchor)` (Definition 2.1.3).
- `k_0`, `k_b`: an act's append point and commitment boundary point
  (Definition 2.3.2).
- TS: Temporal Standing, the property of Definition 2.4.1.
- Ancestry of an entry: the entries and derived values it cites and
  depends on (Definition 2.5.1).
- OPEN-8 to OPEN-10: this chapter's named open predicates (§2.8),
  continuing Chapter One's census.

Chapter One derived the receipt and left standing at its edge: the
fold shows what happened and cannot show who could. This chapter
derived the *who could*: authority as a record with an anatomy;
standing as a function of that record, evaluated by the receiver at
a named point and depth; revocation as the interval's closure by a
receipted transition, governing every later derivation by being read
rather than by reaching; the pending act's three disciplines, of
which one is unsound by counterexample, one unstatable over a
record, and one, the derivation inside the commitment's ancestry,
proved sufficient inside the system and demonstrated, on the case
that convicted its predecessor, by an examiner who graded his own
phases separately and left the last interval unresolved on purpose.
What the chapter could not derive is printed where it stands: the
seam at the receiving boundary, where the next record begins and
this system's derivations end. An act authorized, and now known to
be authorized by a derivation any reader can repeat, is still not an
act accomplished. Between the party who acts and the party who
receives there is a crossing to execute, and the seam this chapter
leaves open is one of the places that crossing must go. Chapter
Three takes up the crossing itself.

---

*(Mathematical Set, Chapter Two, amendment generation 01.)*

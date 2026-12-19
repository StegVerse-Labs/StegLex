# STATE TRANSITIONS COMPANION
## The Formal Treatment in Logic and Mathematics
### Chapter 3: Where Action and Consequence Bind — A Companion to 'The Crossing: A Governed Transition'
### Amendment generation 01, 2026-12-19: the pre-review draft as amended by the author lane answering the four-lane review in chamber matter THE-BOOK-SET-REVIEW-001. Every change is logged in this generation's CHANGE_LOG.md. This generation does not determine the matter.


## The mathematics beneath Book Three of the reader set

Draft 01. Written under the production form of 2026-12-18: the set is
drafted complete first and deliberated afterward.

*Amendment note (generation 01): this chapter carries two of the
review's required repairs, both in §3.4: the refusal-cost bound in
Definition 3.4.2, under which a refusal cannot drive a remainder
negative, and the scoping of exhaustion in Proposition 3.4.3 to
the remainder at or below zero, with per-threshold permanence.
Definition 3.1.2 now states the precedence of its six values, and
Proposition 3.1.6 carries its one-chain hypothesis on its face.*

This chapter is the mathematical text that Book Three, *The
Crossing*, extends for any reader. Chapter One derived the receipt:
the entry, the chain, the fold, the pair, replay, and the
determination, and it proved what a MATCH asserts and no more.
Chapter Two derived standing: authority as a record with an anatomy,
standing as a function of that record evaluated by the receiver at a
named point and depth, revocation as interval closure, and the cure
for the pending act, the derivation placed inside the commitment's
ancestry at its boundary. Both chapters stopped at the same edge,
from two sides. An act recorded is not an act accomplished, and an
act authorized by a derivation any reader can repeat is still not an
act accomplished. Between the party who acts and the party who
receives there is a crossing to execute. This chapter derives the
crossing: its parties, its answering function, its segmentation, the
point at which its payment binds, the construction that keeps its
custody empty, and the arithmetic by which its budgets end.

The parametrization of the earlier chapters is inherited whole.
Every result is relative to a named step rule `Step` (OPEN-3), to
the records as presented (OPEN-2, OPEN-4), and to Chapter Two's
standing derivation `Stand` with its verdicts and its boundary
discipline. Where a theorem below spends an inherited open
predicate, the hypothesis is stated in the theorem, not discovered
in a footnote. The execution clauses are those of the language
spec's GEN 03: no traditional runtime (execution is the accumulation
of dispositions at crossings; state is the fold of receipts), and
the disposition alphabet has no sinks. GEN 03 stands as a working
draft with authority NONE (OPEN-7), and this chapter uses its
clauses exactly as stated there, as the earlier chapters did. The
destination act's governing sentence is a general form on the
record, stated in Book Three §3.2 and derived as mathematics in
§3.2 below: no delivery is fully paid until the destination action
is reached. The non-custodial claim of §3.3 stands on the record as
a determination about a construction, and §3.3 renders it at exactly
that grade, as Book Three §3.4 does. The worked specimen of §3.5 is
the public endpoint chain at 8374, cited at its live grade.

Notation is Chapters One and Two's, carried forward unchanged:
`canon`, `sha256`, the strip rule, `S` and `T`,
`τ = (aspect, from, to, cost, body)`, `Step`, the disposition
alphabet `D`, entries `e` with `hash(e)`, chains
`C = (e_0, ..., e_n)` with `head(C)`, the fold `state(C, Step)`
with intermediate states `σ_k`, the verdict tuple of Rule 1.6.5,
grants `g` with their authority objects, the authority chain `C_A`,
`Stand(g, τ, k)` with verdicts in {STANDS, FALLEN(clause),
UNRESOLVED(missing)}, the effective interval `I(g)`, an act's
append point `k_0` and commitment boundary point `k_b`, and the
ancestry of an entry (Definition 2.5.1). New notation is introduced
only where this chapter's objects require it and is collected in
the notation index.

---

## 3.0 The crossing: presentation and parties

**Definition 3.0.1 (presentation).** A **presentation** is a tuple

```
p = (τ, g, dest, terms)
```

where `τ` is a transition in the sense of Definition 1.1.2, `g` is
the grant the act cites, by digest, in the sense of Remark 2.0.5,
`dest` names the destination of the crossing, the party at whom,
and the act by which, the crossing is to take effect, and `terms`
carries the crossing's own stated conditions: its cost, its budget
references, and any closing conditions the parties to the crossing
have placed on it. A presentation is appended to the act chain as
an entry, the crossing's **append entry**, at which the crossing is
born pending in the sense of Definition 2.3.1. The presentation is
the whole of what the crossing asks. Anything the act needs that the
presentation does not carry, the record does not have, and a
derivation that needs it returns UNRESOLVED rather than reaching
for it off the record.

**Definition 3.0.2 (the three parties; attestation and execution).**
A crossing has three parties, and the mathematics assigns each a
distinct act. The **proposer** presents: appends the presentation.
The **gate** derives and answers: performs the standing derivation
of Chapter Two over the cited grant at the crossing's boundary
point, evaluates the transition under the named step rule, and
appends the disposition (§3.1). The **destination** performs the
**destination act** (§3.2): the act the crossing is for, at the
party the presentation names. Two of the three acts, without the
third, do not execute anything:

- The proposer's presentation and the destination's performance,
  receipted on both sides and agreeing under the counterpart
  projection of Definition 1.5.1, are an **attestation**: grade 2
  of Proposition 1.7.2, evidence that the two parties' records
  agree. No disposition stands, and nothing has been judged.
- The gate's disposition is what converts attestation into
  **execution**. A crossing is **executed** when its disposition
  entry stands with value ALLOW and the destination act it allows
  is receipted. The disposition is not a report about the
  execution, appended afterward by an observer. It is a
  constituent entry of the act itself, one of the pair of §3.1.4,
  and an act whose disposition entry does not stand has not
  executed, whatever its presentation and its story say, in
  exactly the sense of Definition 1.2.1: an act whose evidence
  does not exist has not been evidenced.

**Remark 3.0.3 (the gate is a position, not an office).** Nothing
in Definition 3.0.2 fixes who fills the gate's role, any more than
Proposition 1.7.2 fixed who fills the determiner's. What fixes the
gate is functional: the gate is whichever party performs the
derivation and appends the disposition, standing outside the
proposer's presentation in the one respect that matters, that its
answering authority is not the proposer's own assertion. The next
proposition makes the respect precise, because its failure mode is
the badge system of Book Two returning in crossing dress.

**Proposition 3.0.4 (a self-judged crossing derives nothing beyond
attestation).** Let a crossing's gate answer under a judging grant
`g_J` whose ancestry (Definition 2.0.3) passes through the
proposer's own grant for the act, or through the proposer itself as
source. Then the gate's disposition carries no standing beyond the
proposer's own claim: the construction grades as attestation
(Definition 3.0.2), not execution.

*Proof.* The gate's authority to judge is itself a grant, and its
standing is derived by Definition 2.1.2, clause 4, by recursion
over its ancestry. If that ancestry passes through the proposer's
grant, then the derivation of the judging authority depends on the
standing of the very act under judgment, or on the party presenting
it: the ancestry contains a cycle in the dependency of the
derivation, or terminates at the proposer as its own root for its
own act. Definition 2.0.3 already disposes of the circular case: a
derivation that meets a cycle reports the cycle as its failure, and
authority derived in a circle derives nothing. The terminating case
is the same defect one step removed: the root of the judging
derivation is the party whose act is being judged, so the verdict
is the actor grading its own presentation, which Corollary 2.1.5
grades as a claim until a boundary independent of the actor
performs the derivation. A disposition issued on such an ancestry
is therefore the proposer's claim wearing the gate's form. The
pair may still agree, and agreement is evidence (grade 2); what it
is not is a judgment by a third party, and execution under
Definition 3.0.2 requires the judgment. ∎

**Remark 3.0.5 (the gate's standing is Chapter Two's derivation,
applied to the gate).** The gate's judging grant stands in an
authority record like any other grant: it has a source, a scope
(which crossings it may judge), an opening, and closings. A gate
whose judging grant has fallen by the crossing's boundary point, or
whose scope does not cover the crossing's aspect, is a gate whose
disposition derives nothing, and §3.1.2's FAIL_CLOSED is the value
that records the gate discovering this about itself. The recursion
terminates where Chapter Two's does, at roots cited rather than
derived (Remark 2.1.6, OPEN-9): the mathematics does not
manufacture the legitimacy of whoever charters gates. It makes the
dependence visible, at a named link, identical for every reader.

---

## 3.1 The disposition function and single-shot execution

**Definition 3.1.1 (the disposition function).** Let `p` be a
presentation appended at point `k_0` of the authority record,
reaching its commitment boundary at point `k_b` (Definition
2.3.2). The **disposition function** is

```
Disp(p, k_b) = the value in D returned by the gate's evaluation
```

where the evaluation's inputs are exactly: the presentation `p`;
the prefix of the authority record through `k_b`; the prefix of
the act chain through the crossing's boundary entry; and the named
step rule `Step`. The evaluation is the composition of Chapter
Two's boundary discipline with the step rule: the gate derives
Stand(g, τ, k_b) at full depth or at the depth the crossing's
consequence requires (Definition 2.1.3), and evaluates
`Step(σ, τ)` from the fold state `σ` at the boundary, and the
disposition is the value the composition returns. The disposition
entry the gate appends carries, in or by citation, the standing
verdict tuple of Definition 2.1.3 and the authority anchor of the
prefix derived over, so that the disposition's own ancestry
(Definition 2.5.1) contains the derivation that produced it. A
disposition entry whose ancestry does not contain its derivation
is a badge in entry form: the conclusion carried, the derivation
discarded, graded accordingly.

**Definition 3.1.2 (the six values at the crossing).** The values
of `D` (Definition 1.1.4), read at a crossing, are:

- **ALLOW**: the standing derivation returns STANDS at `k_b`, the
  step rule admits the transition from the fold state, and the
  crossing's terms are met. The act commits; the disposition entry
  is the commitment entry of Definition 2.3.1, and the crossing
  proceeds to its destination act.
- **DENY**: a refusal predicate named in the record affirmatively
  holds: the standing derivation returns FALLEN with its clause
  named, or the step rule's named refusal condition for the aspect
  is satisfied. DENY is a finding against the act, receipted with
  the predicate that grounds it, and the predicate is a
  specification a later presentation can answer (GEN 03 §2).
- **NOT_ALLOW**: the conditions for allowing were not established
  and no refusal predicate affirmatively holds: the standing
  derivation returns UNRESOLVED, with its missing evidence named,
  or a precondition of the step rule is unmet without a refusal
  predicate standing. Nothing was found against the act; the case
  for it was not made, and the act does not commit.
- **NOT_DENY**: a ground for denial was presented and examined and
  the conditions for denying were not established: the derivation
  or the step rule does not support the refusal proposed. The
  crossing declines to refuse what it cannot ground a refusal in,
  and the examination is receipted, so the gate's honesty in the
  direction of the proposer is as checkable as its honesty in the
  direction of the receiver.
- **NONCE**: the crossing was posed and no determination stands:
  the presentation is on the record, the asking is receipted, and
  no evaluation completed. NONCE is the disposition entry a
  crossing carries when the question it poses has received no
  answer, and it is a datum, never a discharge: nothing executed,
  and no later act may cite a NONCE as a passing, a failing, or a
  settling of the crossing. Its cost stands in the manifest of
  §3.4 like any other outcome's, because the work of posing was
  real whether or not an answer came back.
- **FAIL_CLOSED**: the gate could not establish its own state: its
  record does not replay at the depth the crossing requires, or
  its judging grant does not derive (Remark 3.0.5), or the
  machinery of evaluation is itself in doubt. The act does not
  pass, and the failure is receipted as a failure of the gate, not
  of the act: the direction of the failure is the design, since a
  gate that cannot verify itself must become less able to act,
  never more. FAIL_CLOSED holds its evidence for the crossing
  that reopens it (GEN 03 §2); it is not a terminal state, and
  §3.1.7 states the limit of what it certifies.

**Precedence.** The six values are not a menu the gate chooses
among. An evaluation returns the first whose conditions hold, in
this order. **FAIL_CLOSED**, when the gate cannot establish its
own state: a gate in doubt answers about itself before it answers
about any act. **DENY**, when a refusal predicate affirmatively
holds, whether the gate's own derivation found it or an objecting
party presented it: the objection is entered by the party raising
it, and the entry carrying the ground for denial is that party's
entry, or the gate's derivation entry where the gate found the
ground itself, named in the disposition either way. **ALLOW**,
when the standing derivation returns STANDS, the step rule
admits, and the terms are met. **NOT_ALLOW**, the residue: no
refusal predicate holds, and the conditions for allowing were not
established. **NOT_DENY** is the answer to a different question:
it is returned when, and only when, a ground for denial was
presented and examined and the conditions for denying were not
established. It is a finding on the objection, not a disposition
of the crossing. NOT_DENY does not commit the act, does not allow
it, and does not settle it: after a NOT_DENY the presentation
stands uncommitted and undisposed, and the crossing proceeds only
when the gate separately returns ALLOW on the presentation's own
merits, or one of the disposing values on theirs. **NONCE** is
not in the order at all: it is what the record shows when no
evaluation completed, the absence of a value rather than a value
returned.

Which of the six a given evaluation returns, over the whole space
of presentations that can arise, is the content of the governing
step rule and of the standing derivation's clauses. This chapter
defines the function's type, its inputs, and the semantics of its
values; it does not re-derive the case analysis of any particular
rule, and OPEN-3 stands behind every application, exactly as
Remark 1.3.5 left it.

**Proposition 3.1.3 (the disposition is a function of the
record).** For a fixed presentation, fixed boundary point, fixed
records, and a fixed named `Step`, any two evaluations of `Disp`
return the same value, and where the value rests on the standing
derivation, the same verdict with the same named clause or missing
evidence.

*Proof.* The evaluation's components are the standing derivation,
which is a function of the record by Proposition 2.1.4, and the
fold step, which is a function application and an equality check
by Definition 1.3.1. The composition of functions of the record is
a function of the record. There is no other input: no wall-clock
reading, no standing process, no gate's internal condition enters
except as the gate's record, folded. ∎

**Corollary 3.1.3a (two gates disagreeing have an address).** If
two gates return different dispositions for the same presentation
at the same boundary point under the same named `Step`, then the
records they derived over differ, or one of them did not perform
the derivation it cites. The first differing entry between the two
presented records is the address of the disagreement, by
Proposition 1.5.3 applied to the records as counterpart chains.
Disagreement between honest derivations over one record is not a
possible output of the construction; it is a finding about the
records or about a derivation, and it localizes.

**Definition 3.1.4 (the crossing's pair; the executed act).** A
crossing stands on the act chain as a **pair** in the sense of
Definition 1.4.1: the append entry and the disposition entry,
appended by one governed act, the act and its evidence as one
object, with `pair_id` derived by Definition 1.4.1's rule from the
row's aspect and to-state and the two member entries. One
evaluation, one pair: the pair is the unit in which crossings are
counted on a governed record, and §3.5's specimen is counted in
it. The act the pair records is **executed** exactly when the
disposition member carries ALLOW and the destination act (§3.2)
stands receipted; the pair with any other disposition records a
crossing that was judged and did not execute, and the record keeps
it at the same grade of permanence as the executed ones, because
the refusals are part of what the record is for.

**Proposition 3.1.5 (single-shot).** In a governed act chain, each
crossing append entry is answered by exactly one disposition
entry. A second disposition entry citing the same append entry is
either absent or a well-formedness failure, detectable at
receipt-depth replay at the second entry's address.

*Proof.* Extend Definition 1.2.3's well-formedness to governed act
chains with the condition the construction runs on: every crossing
append entry is cited by exactly one disposition entry, whose
ancestry contains the evaluation of Definition 3.1.1. Given the
condition, the count of disposition entries citing a given append
entry is a fold over the chain, decidable by any reader at receipt
depth. If the count is two, the second such entry is the first
index at which the extended condition fails, and replay in the
sense of Definition 1.6.1, extended by the count check, returns
FAIL at that index with the condition named. The proposition is a
construction property with a detection procedure, and its two
halves are stated separately on purpose: the construction does not
issue twice, and if anything ever did, the record would show it at
an address rather than absorb it. A presentation of the identical
act a second time is not a second issuance under this proposition.
It is a second crossing: a new append entry, a new pair, evaluated
on the record as it stands when it arrives. The record's own
instance stands in Chapter Two's Construction 2.4.2: the retry
under the revoked authorization (PAIR-000136) was a fresh
presentation, derived at its own boundary, and refused on its own
merits. Single-shot governs the answering of a crossing, once;
nothing in it promises the answer a new crossing will receive,
which is the derivation's business at its point. ∎

**Proposition 3.1.6 (no second issuance under the same
authorization).** Let a grant `g` carry in its scope a count bound
`n` over acts of a stated kind (Definition 2.0.2 permits scope to
bound the count of acts, as a function of the transition and of
the record), and let the crossings under `g` of that kind stand
on one act chain, the chain whose prefix the count folds. Then at
most `n` crossings under `g` of that kind can derive ALLOW, and
the `(n+1)`-th presentation derives FALLEN at clause 2 of
Definition 2.1.2. Where a grant's acts stand on more than one act
chain, the hypothesis fails and the fold undercounts by
construction; §3.6 lists the point among OPEN-10's spends, and
the count must then be taken over the authority record, or the
chains joined, before the bound derives.

*Proof.* By Definition 2.0.2, `scope_g` is a predicate over the
transition and the record. Under a count bound, its evaluation at
a boundary point includes the count of prior crossings under `g`
of the stated kind whose dispositions are ALLOW, which is a fold
over the act chain's prefix at that point, a function of the
record by Proposition 1.3.2's argument. If the count stands at
`n`, the predicate is false for the next presentation of that
kind, clause 2 fails, and the standing derivation returns FALLEN
with clause 2 named, on any boundary, by any receiver performing
the derivation (Corollary 2.1.5). The authorization is therefore
spent by derivation, not by the spender's report: what a grant
has issued is the sum of what the record shows it issuing, and
§3.4 is this proposition generalized from counts to costs. ∎

**Remark 3.1.7 (what FAIL_CLOSED certifies, and what it does
not).** FAIL_CLOSED is the gate's report about the gate. A gate's
derivation over its own record is, by Corollary 1.3.3, a claim
until folded from the record by a reader other than the gate; the
gate that returns FAIL_CLOSED is asserting that its self-check
failed, and the assertion is checkable in exactly the way its
passing would have been, by replay of the gate's record at the
named depth. What the construction cannot derive is that a gate
will return FAIL_CLOSED when it should: a gate whose construction
defaults to allowing while its state is in doubt is a gate built
against the rule, and its outputs are dispositions whose ancestry
does not contain the self-check the rule requires, detectable in
the disposition entry's ancestry (Definition 3.1.1) by any reader
who asks for it. The direction of failure is a property of the
gate's construction, enforced by the ancestry discipline, not a
theorem about gates in general, and the chapter grades it as
such: construction, with detection, under OPEN-3.

**Remark 3.1.8 (no sinks, at the crossing).** Each value of
Definition 3.1.2 is a candidate next transition's premise (GEN 03
§2), and the crossing is where the alphabet's shape is spent. A
DENY's predicate is a specification the proposer can meet in a new
presentation. A NOT_ALLOW's named missing evidence is a list of
what a fuller record would supply. A NONCE stands in the record as
an unanswered question that later transitions read as a state,
priced, not as a silence. A FAIL_CLOSED holds the crossing's
evidence for the crossing that reopens it, which is a new crossing
whose presentation cites the failed one. Nothing the gate returns
ends the graph; the fold accumulates dispositions, and the record
of a crossing economy is a record of questions answered and
questions standing, never of a system that has finished answering.


---

## 3.2 Segments, the destination act, and the binding of payment

A crossing that moves anything across distance, time, or custody
is rarely one act. This section constructs the long crossing from
the short one, states the destination act as a definition, and
derives the two properties Book Three's second section is built
on: payment binds to the destination act, and failure is confined
to the segment after the last good receipt.

**Definition 3.2.1 (segment; segmented crossing).** A **segment**
is a crossing in the sense of §§3.0 and 3.1, with its own
presentation, its own pair, and its own destination act. A
**segmented crossing** is a finite sequence of segments
`s_1, ..., s_m` standing on the act chain under one governing
presentation, where each segment's destination act is the next
segment's origin: the destination of `s_j` is the state from
which `s_{j+1}` is presented. A segment is **complete** when its
pair carries ALLOW and its destination act stands receipted; its
**completion receipt** is the pair of entries (disposition entry,
destination receipt) that establish the completion, standing
together in the segment's ancestry. The completion receipt of
`s_j` is the trigger of `s_{j+1}` in the only sense this
mathematics recognizes: `s_{j+1}`'s presentation cites it, and a
presentation of `s_{j+1}` whose cited trigger does not stand in
the record derives UNRESOLVED at the citation, exactly as a
standing derivation over a missing grant does (Definition
2.1.2). Nothing in the construction advances a segmented crossing
on a promise. Each segment stands on the receipt of the one
before it, or it does not stand.

**Definition 3.2.2 (destination act).** The **destination act** of
a crossing (or of a segment) is the act the crossing is for: the
act named by the presentation's `dest`, performed at the
destination, whose receipt is the crossing's completion. The
destination act is a constituent of the presentation, named before
the crossing is judged, not a description fitted afterward to
whatever occurred. A crossing whose presentation names no
destination act has no completion condition, and a payment bound
to it under §3.2.3 has nothing to bind to; such a crossing can be
attested and can be judged, but the construction gives its
completion no meaning, and the chapter treats the omission as a
defect of the presentation, named at its face.

**Definition 3.2.3 (payment binding).** Let a segmented crossing
carry, for each segment `s_j`, a payment obligation `P_j`, an
amount and a payee fixed in the governing presentation's terms. A
**release** of `P_j` is a transition whose effect is the movement
of `P_j`'s amount to its payee. The construction binds payment to
the destination act by a condition on the release's ancestry
(Definition 2.5.1): the release transition for `P_j` is admissible
under the governing rule only if its ancestry contains the
completion receipt of `s_j`. Payment, in this construction, has
causal standing or it does not occur, in exactly the sense of
Definition 2.5.2: the derivation that authorizes the release is
not performed near the destination act in time; the receipt of
the destination act is *in* the release, upstream of it, as a
condition of its existence. A release entry whose ancestry does
not contain the completion receipt it requires is, under the
governing rule, not a release the rule produces; if such an entry
stands on a record, it stands as a transition the step rule
should have refused, and its presence is a finding against the
rule's enforcement on that surface, graded under OPEN-3 and
OPEN-4, not a reinterpretation of the binding.

**Proposition 3.2.4 (failure localizes to the segment after the
last good receipt).** Let `s_1, ..., s_m` be a segmented crossing
under Definition 3.2.3's binding, and let `j` be the least index
at which a segment is not complete (no completion receipt stands
for `s_j`), with segments before `j` complete. Then:

1. Segments `s_1, ..., s_{j-1}` stand executed and their payments
   `P_1, ..., P_{j-1}` stand released, each release's ancestry
   containing its segment's completion receipt.
2. The payment `P_j` has not been released by any admissible
   release: no entry admissible under the governing rule can carry
   `P_j`'s release, because the completion receipt its ancestry
   requires does not stand.
3. The failure lies in segment `s_j`: the segment beginning at the
   last good receipt, and in no earlier segment.

*Proof.* (1) is the definition of completeness applied to the
prefix, with Definition 3.2.3 supplying the releases' ancestry.
(2): a release of `P_j` admissible under the rule requires the
completion receipt of `s_j` in its ancestry; by hypothesis no
such receipt stands in the record, and ancestry is a relation on
the record (Definition 2.5.1), so no admissible release entry for
`P_j` exists over this record. (3) is Corollary 1.6.3 read along
the segmentation: the record verifies through the completion of
`s_{j-1}`, the checks that would establish `s_j`'s completion are
the first that fail, and the fault is thereby narrowed from the
whole crossing to the one segment after the last verified point.
∎

**Remark 3.2.5 (the unpaid money, and the premise it spends).**
Clause (2) of Proposition 3.2.4 is a statement about admissible
entries on the record. The stronger sentence of Book Three §3.2,
that the failed segment's payment *never moved* and remains
exactly where it started, follows from clause (2) together with
OPEN-4, COMMIT_PATH_EXCLUSIVITY, applied to the payment path:
that no release of the payment occurs off the record, through a
path the record does not receipt. The premise is named here
because the sentence spends it. On a surface where exclusivity
stands open, the honest statement is the conditional one: the
record shows no release, every release the rule admits requires
the receipt, and whether the surface admits releases by another
path is the open predicate, located exactly at the payment leg.
The chapter does not let the commercial sentence borrow more
certainty than the predicate supplies, because the sentence is
the one readers will repeat.

**Remark 3.2.6 (the seam, inherited at the destination).** A
destination act may itself take effect on a receiving record: the
arrival is committed elsewhere, by a record this system does not
fold. Then the completion receipt the payment binding requires is
a receipt about an external commitment, and Chapter Two's §2.6
governs: the in-system derivation does not govern the external
commitment (Proposition 2.6.2), and what would close it is a
derivation at the receiving boundary of the same causal shape
(Remark 2.6.3). OPEN-8 therefore stands behind every segmented
crossing whose destination act is external, at exactly the
segment whose destination it is, and Proposition 3.2.4's clause
(2) is stated, for such a segment, relative to the completion
receipt as it stands on the record that keeps it. The chapter
derives nothing across the seam, here either.

---

## 3.3 The table: what a record of evidence can and cannot do

**Definition 3.3.1 (table).** A **table** is a chain, in Chapter
One's sense, whose entries' bodies are restricted to three kinds
of content and no other:

1. **Hashes**: digests, under Definition 1.0.2, of a package
   (Definition 3.3.2), by which a presented copy of the package is
   checked against the package as deposited, in the manner of
   replay.
2. **References**: pointers to where the package lives: the
   identity of its holder, the address of its custody, and the
   seal or digest under which the holder keeps it.
3. **States**: the package's administrative states, deposited, in
   transit, released, and their kin, each state a receipted
   transition on the table's record, derived by folding the
   table's receipts in the manner of Definition 1.3.1.

The restriction is on the bodies of the entries, and it is the
whole construction. A table entry carrying a fourth kind of
content, the package itself or any part of it, is not a table
entry with extra content; it is a failure of the construction at
that entry's address, detectable by any reader who folds the
table and reads its bodies against the restriction.

**Definition 3.3.2 (package; holder).** The **package** is the
thing the arrangement is about: a document, a key, a sum, an
instrument. The package is never an entry body on the table. It
lives in the custody of a **holder**, named by the table's
references, and it moves only on the correct transition of
§3.3.3: when the crossing governing the package completes, its
disposition ALLOW with standing derived at the boundary in
Chapter Two's manner, the holder is presented with the completion
receipt, and the holder's move of the package, when it happens,
is receipted back onto the table as a state transition. The
package's own movements are acts in the world and on the holder's
record; the table's part in them is the evidence, before and
after.

**Proposition 3.3.3 (the table cannot transfer what it does not
hold).** No transition constructible from the table's entries
alone delivers the package. A release of the package is an act of
its holder, and the table's contribution to the release is the
authorizing receipt and the record of the state change, never
the thing released.

*Proof.* The table's state at any point is the fold of its
entries (Definition 1.3.1), and its entries' bodies are, by
Definition 3.3.1, digests, references, and states. None of the
three is the package: a state names the package's condition, a
reference names its location, and a digest binds its content
without containing it, since recovering the package from its
digest is a preimage computation, infeasible under Assumption
1.0.3 (OPEN-1). A transition is a function of records and of the
acts of parties; the only party whose acts can move the package
is the party holding it, and the holder is not the table. Hence
every release decomposes into the holder's act, performed on
presentation of the table's completion receipt, and the table's
receipting of the resulting state. The table cannot be made, by
pressure, error, or malice operating on the table alone, to hand
over what it does not hold, because there is no operation on
fingerprints, addresses, and states whose output is the thing
fingerprinted. ∎

**Remark 3.3.4 (what compromise of the table exposes).** The
converse reading of Proposition 3.3.3 grades the table's own
risk. A compromise of the table exposes its three kinds of
content: fingerprints, from which nothing about the package's
content is recoverable beyond confirmation of a presented copy
(OPEN-1 again); references, which disclose what was where, a
real loss of confidentiality about the arrangement's shape; and
states, which are the fold and are recomputable in any case. The
construction's claim is comparative and conditional: the loss is
the map, not the library, and the conditional is the digest
assumption, named. The chapter does not grade the references'
confidentiality further; what a reference reveals is a fact about
the reference's content, which the arrangement's terms choose,
and a table can carry references as digests of addresses where
the arrangement requires even the map to be sealed. The
construction permits it; the terms decide it.

**Non-claim 3.3.5 (non-custodial, at its record grade).** The
reader set's fourth section of Book Three states the consequence:
a platform built on the table takes no deposits, keeps no user
balances in custody, carries no float, and is **non-custodial**,
and it states the claim's grade on its face: a determination
about the construction, not a policy and not an observation. This
chapter keeps the grade exact. What is *proved* here is the
conditional of Proposition 3.3.3: if a platform's table contains
only the three kinds of entry over its history, and its packages
live only in their holders' custodies, then the platform holds
evidence and cannot hand over, lend, stake, or lose the things
the evidence concerns, because it does not hold them. What is
*not* proved here, and is not a theorem of this chapter, is that
any named platform's table in fact satisfies the antecedent over
its whole history, or that no custody is taken on a path outside
the table. Those are, respectively, a determination's standing
and OPEN-4. A determination (Definition 1.7.1) is an entry whose
authority is its recomputability: the non-custodial determination
stands while the table it points at replays to the restricted
form, every body of every entry of the three kinds, and it falls
at the first entry that carries a fourth. The verification is
therefore not a matter of trusting the platform's description of
itself. It is a replay at receipt depth over the table, performable
by the parties the table concerns, and the determination inherits
exactly that checkability and no more. The chapter asserts the
conditional and names the determination's grade. It does not
observe any platform.

**Remark 3.3.6 (the displayed balance is a projection).** What a
user of such a platform sees as a balance is
`state(C, Step)` folded over the record of the crossings that
concern them: a projection, in Book Three §3.4's word, standing
only while it replays MATCH against the record it projects. If
the projection and the record disagree, the record governs, and
the disagreement has an address by Proposition 1.5.3 and
Corollary 1.6.3: the first index at which the fold the projection
claims departs from the fold the record computes. The platform
cannot adjust the balance, because there is no balance to adjust;
there is a record, paired and anchored, and editing it is a
forgery with an address, under Proposition 1.2.4 and Remark
1.5.4. This is Corollary 1.3.3 with a user interface: the number
on the screen is a claim, and the construction's whole point is
that the claim is checkable by the person it concerns, from
evidence already in their hands.

**Remark 3.3.7 (leaving, stated as a derivation).** Exit from the
platform is the projection remark read in the direction of
departure. A user leaves with their complete record: their side
of every pair concerning them, sufficient to re-derive their
entire state under any other roof by the fold of Chapter One,
without the platform's participation. The protection this gives
the departing holder is the holder's own boundary derivation:
the holder derives, at the boundary of leaving, that what they
carry is their complete side — Definition 2.3.2's discipline, the
derivation performed by the party who will rely on it, of the
same shape Theorem 2.4.3's record taught at the seam. The exit
is protected because the holder can check it, not because the
platform certifies it. The construction's negative
statement is the informative one: the platform holds nothing the
user needs that the user cannot reproduce, because the user's
state was never a thing the platform possessed; it was a thing
the record proved. Hostage-taking over a record requires holding
the sole copy of something the derivation needs, and under
pairing (Definition 1.5.1) the derivation's inputs stand in two
custodies by construction. Whether a given platform in fact
delivers the user's side complete is again a determination about
that platform, graded as Non-claim 3.3.5 grades it; the
construction's part is that completeness is checkable, pair by
pair, against the platform's side, with divergences addressed by
Proposition 1.5.3.


---

## 3.4 Exhaustion by subtraction

Book Three's second section ends its budget discipline in one
sentence: the spender's assertion about its remaining budget is a
story, and the subtraction is a derivation. This section makes the
subtraction a definition and proves the two properties the economy
of §3.5 runs on.

**Definition 3.4.1 (manifest).** A **manifest** `M` is a named
span of a record, the entries that stand under one budget: a
segment's crossings, an authorization's acts, a machine's spending
over a stated interval of the record. The manifest is named by
its span and its budget's identity, the way a replay verdict names
its span (Rule 1.6.5). A remainder computed over an unnamed
manifest is a number without a question, and the chapter does not
compute any.

**Definition 3.4.2 (spent; remainder).** Let `M` be a manifest
whose governing terms fix a budget `B`, stated in the budget's
unit. The **spent** of `M` is

```
spent(M) = the sum, over the dispositioned crossings in M,
           of the costs those crossings carry
```

where each crossing contributes the cost its disposition
carries. An ALLOW contributes the cost of its transition as
recorded (Definition 1.1.2): the price of what crossed. A refused
crossing, DENY or NOT_ALLOW, contributes its **refusal cost**:
the price of the work of judging and refusing, as the terms price
it, and never more than the remainder standing when it was
refused — `refusal_cost ≤ rem` over the manifest's prefix at the
refusal, and 0 where the gate's pre-check refuses the crossing
before any priced work is performed. A refusal is the budget
discipline working; it cannot itself break the budget, and terms
that priced a refusal above the remainder would make the refusal
the crossing that overspends, which this construction does not
admit. A NONCE contributes the price of the work of posing
(Definition 3.1.2). A FAIL_CLOSED contributes the price of the
work of failing, borne by the manifest the crossing's terms name
for it — the gate's own, where the terms so provide — and not by
default by the proposer's manifest: the failure was the gate's,
and its price follows the terms, not the proposer's balance.
Every non-ALLOW contribution is bounded by the remainder
standing when it is charged, on the refusal cost's terms, and a
charge the remainder cannot bear is refused at the pre-check at
cost 0; an ALLOW, by Proposition 3.4.4, is never returned for a
crossing priced above the remainder. Under this accounting
`spent(M) ≤ B` at every prefix, so
`rem(M) ≥ 0` at every point: the remainder is a budget's unspent
balance, and a negative remainder is not a state this arithmetic
produces. The **remainder** is

```
rem(M) = B − spent(M)
```

and the budget is **exhausted** at a point in two senses the
text keeps separate: absolutely, when `rem` computed over the
manifest's prefix through that point is zero, a state
Proposition 3.4.3 proves permanent; and relative to a named
crossing, when `rem` is less than that crossing's cost, a
relation between the remainder and the crossing that
Proposition 3.4.3 scopes and Proposition 3.4.4 spends. Both
`spent` and `rem` are folds: sums over a record, in record order,
of recorded values.

**Proposition 3.4.3 (the remainder is a function of the record,
and monotone).** For a fixed manifest and budget, any two
computations of `rem(M)` over the same record agree; and under
extension of the record, `rem` never increases.

*Proof.* Agreement is Proposition 1.3.2's argument applied to a
sum: the computation's only inputs are the record's entries and
their recorded costs, each step an addition of a fixed value.
Monotonicity: costs are charges, nonnegative in the budget's unit
by the terms that state them; extending the record appends
entries, each contributing a nonnegative term to `spent`, so
`spent` is non-decreasing under extension and `rem = B − spent`
is non-increasing. Permanence is per threshold, and the
proposition states it exactly: once `rem` stands at or below any
value, it stands at or below that value at every later point over
every extension. Absolute exhaustion — `rem` at zero, the budget
wholly spent, `remaining ≤ 0` in the only form the arithmetic
admits — is therefore permanent: Proposition 2.2.2's permanence
read in arithmetic, the subtraction governing by being read, no
appending reopening it. But exhaustion in Definition 3.4.2's
second sense, `rem` less than the cost of the crossing next
presented, is a relation between the remainder and a named
crossing, not a state of the budget. Take the record the review
itself produced: budget 10, spent 6, remainder 4. A crossing
priced 5 is refused, at a refusal cost of 1, leaving 3. A
crossing priced 2, presented after it, is admitted, leaving 1.
The record that shows both has contradicted nothing, and a text
that called the budget exhausted at the first refusal would be
refuted by the second crossing's ALLOW. A zero-cost crossing, priced 0 by its
terms, is admitted at any remainder, zero included, unless a
named hard-stop rule in the governing terms refuses it on another
ground; arithmetic alone does not stop what costs nothing. ∎

**Proposition 3.4.4 (exhaustion refuses by derivation).** Let a
crossing be presented under a budget whose manifest is `M`, at a
boundary point where `rem(M)` computed over the prefix is less
than the crossing's cost. Then the gate's evaluation cannot
return ALLOW for the crossing under the governing rule: the
budget check is a precondition of the step rule's admission,
evaluated inside the evaluation of Definition 3.1.1, and its
failure returns the disposition the rule names for an
unestablished condition, NOT_ALLOW, or DENY where the rule names
exhaustion as a refusal predicate, in either case with the
derived remainder and the crossing's cost standing in the
disposition's ancestry.

*Proof.* The evaluation's inputs include the record (Definition
3.1.1), and the remainder is a function of that record
(Proposition 3.4.3), identical for every evaluator. An ALLOW
requires the step rule to admit the transition, and admission
under a budget the record shows insufficient is a transition the
rule, as constructed, does not produce: the crossing's cost
exceeds what the manifest derives as remaining, so the
transition's own terms are unmet. The refusal is therefore not an
act of vigilance by the spender or the gate. It is the output of
the same derivation any reader performs, and a gate that returned
ALLOW against it would have produced a disposition whose ancestry
contains a remainder computation that refutes it, detectable by
the reader who recomputes. The spender's own announcement of its
emptiness enters nowhere: crossings stop when the record shows
the budget spent, in the words of Book Three §3.5, and not when
anyone announces anything. And the refusal this proposition
derives is itself accounted under Definition 3.4.2 at its refusal
cost, bounded by the remainder it reports: the derivation that
refuses is the derivation that keeps the arithmetic sound, and
exhaustion never drives a remainder below zero by refusing. ∎

**Remark 3.4.5 (the recorded balance is a cache).** A remainder
recorded on a surface, a balance figure carried in a state, a
budget's self-report, are recorded-but-derivable values, and
Field Discipline 1.4.5 governs them: the subtraction is the
definition and the recording is a cache; a mismatch is a defect
with an address, located by replaying the manifest, never a tie
broken by preferring the recorded figure. The economy of the next
section is possible at machine prices precisely because no party
to it has to be believed about a balance. Balances are derived,
or they do not exist.

---

## 3.5 The specimen: the endpoint at 8374

The constructions of this chapter are not hypothetical, and the
chapter closes its derivations the way the reader set closes Book
Three: with the specimen, at its grade.

At 8374.stegverse.org there is an endpoint where machines pay
machines. A machine presents a crossing: work to be evaluated, a
state to be checked, a claim to be judged. The crossing is
governed as §§3.0 and 3.1 construct it. Standing is derived at
the boundary. A disposition returns from the alphabet of
Definition 3.1.2, receipted whichever of the six it is, because a
refusal is an outcome and outcomes are what the record keeps.
Payment binds to the destination act under Definition 3.2.3: the
evaluation delivered, the verdict returned, the anchor set; no
destination act, no payment, and the unpaid price unreleased.
Budgets exhaust by §3.4's subtraction, computed from manifests of
crossings, in public.

The prices are the specimen's filed prices, stated in Book Three
§3.5 and repeated here at the same grade: a receipt crossing at
0.0005 USDC (500 micro-USDC), a full evaluation with verdict and
anchor at 0.015 USDC (15,000 micro-USDC) — the endpoint's machine
prices as filed in its offer v11, issued 2026-11-17 — and a
standalone anchor at three dollars, the ratified standalone
price under the anchor service's own ratification
(ANCHOR-SERVICE-001, filed 2026-12-04, item W-2; the service's
price table states it at the human door, per act), which stands
outside offer v11's machine tiers. The chain stands, as this
chapter is written, at **658 pairs**, each pair a crossing and its
disposition under Definition 3.1.4, every pair public. Anchoring,
the periodic binding of the chain's head to a place outside the
chain, is the specimen's provenance support in the sense of
OPEN-2: an anchor is an act about the chain, receipted and
examinable, and it is not a replay output and not a substitute
for one.

The grade of all of this is exercise grade, and the chapter
states it in Chapter One's discipline. The count of 658 pairs is
a claim as of writing, of exactly the kind Corollary 1.3.3
grades: it stands in this text as a number the reader is
instructed to replace. The pairs either fold to the claimed
state or they do not, and the reader's own replay, at the depth
their purpose requires under Rule 1.6.5, returns the count that
stands, which by the time of reading will exceed the printed one
if the economy is alive, the printed number's staleness being a
property of print, not an error of the record. The specimen is
evidence toward OPEN-5, replay preservation on a named surface at
a named span, of the strongest exercise kind: public, continuous,
and recomputable by strangers. It is not the general theorem, and
this chapter does not present it as one. What it establishes is
narrower and, for a construction, more useful: the mathematics
of §§3.0 to 3.4 is instantiated, running, and falsifiable in
public, and any reader who finds the fold departing from the
claim at some pair has found it at an address, which is all the
construction ever promised anyone.

---

## 3.6 What this chapter does not derive

The census follows the form of §§1.9 and 2.8. Inherited predicates
are listed first, with the exact places this chapter spends them;
then this chapter's own, in the order met.

**Inherited, OPEN-3: STEP_CLOSURE(Step).** The disposition
function of §3.1 is the named step rule's evaluation, composed
with Chapter Two's standing derivation. This chapter defines the
function's type, inputs, single-shot discipline, and the
semantics of its values; the complete case analysis over every
presentation that can arise is the rule's content, and the
production rule stands where the earlier chapters left it:
INITIAL EXECUTABLE SPECIFICATION, mathematical closure and
independent verification false by its own claims. Spent at:
Definition 3.1.2 (the values' full decision procedure),
Proposition 3.1.5 (single-shot as construction, with detection),
Remark 3.1.7 (FAIL_CLOSED's direction as a property of the
gate's construction), Definition 3.2.3 (a release standing
against the binding is a finding against the rule's
enforcement), and Proposition 3.4.4 (admission under an
insufficient budget as a transition the rule does not produce).
Every one of those statements is conditional in the same way:
the construction's outputs are as derived *if the rule is as
named*, and the rule's completeness is the open predicate.

**Inherited, OPEN-4: COMMIT_PATH_EXCLUSIVITY.** Spent twice in
this chapter, at the two places money and custody move. At
Remark 3.2.5: the sentence that a failed segment's payment never
moved requires that no release occur off the record. At
Non-claim 3.3.5: the non-custodial determination for any platform
requires that no custody be taken on a path outside the table.
Until exclusivity closes for the payment path and the custody
path specifically, both sentences stand in their conditional
forms, which this chapter was careful to state.

**Inherited, OPEN-8: SEAM_CLOSURE.** Spent at Remark 3.2.6.
Where a segment's destination act is an external commitment on a
receiving record, the completion receipt the payment binding
requires is a receipt about a commitment this system's
derivations do not govern (Proposition 2.6.2). The examiner's
direction stands as Chapter Two recorded it: structural
examination reaching the receiving boundary; no spend on finer
timing. The crossing chapter adds one observation and no more:
the destination act is the place the seam enters the crossing's
own construction, named in the presentation's `dest` before the
crossing is judged, so a reader can tell from the presentation
alone whether a given crossing's completion crosses the seam.
The seam is locatable from the record. It is not closed by being
locatable.

**Inherited, OPEN-2: PROVENANCE.** Spent at §3.3 and §3.5. A
destination receipt binds the payment because it is the
destination's act; that the receipt was issued by the destination
it names is a signature's act, not a derivation's (Remark
2.1.7's discipline applied to receipts). A forged destination
receipt in a well-formed record would release payment as smoothly
as a genuine one, and the defense lives in the signature and
anchor layer. The specimen's anchors (§3.5) are that layer at
work, graded as acts, not as replay outputs.

**Inherited, OPEN-1: COLLISION_RESISTANCE(sha256).** Spent at
Proposition 3.3.3 and Remark 3.3.4: the table's inability to
deliver the package rests in part on the digest's preimage
resistance, and the grade of a table compromise rests on it
entirely. If the assumption falls, the table's fingerprints
become a copy of the package at whatever fidelity the fall
permits, and the construction degrades to exactly that grade.

**Inherited, OPEN-5: REPLAY_PRESERVATION.** The derivations
assume the records as kept suffice for them: that no surface's
keeping of crossings, dispositions, tables, or manifests silently
omits a field the evaluation, the binding, or the subtraction
requires. The specimen of §3.5 is exercise evidence toward it on
one surface. The general candidate stands open, as the earlier
chapters recorded.

**Inherited, OPEN-10: coupled records at the boundary.** The
evaluation of Definition 3.1.1 reads two records at one point:
the act chain, to locate the crossing and its boundary, and the
authority chain, to derive standing at it. The disposition entry
carries the authority anchor of the prefix derived over
(Definition 3.1.1), which is the citation on which the claim of a
mutually consistent read rests. Chapter Two recorded the
in-system version as an assumption with an address, demonstrated
on the examined build and not proved in general; this chapter
inherits it at the crossing, where the coupled read is not an
occasional act but the definition of every evaluation. The entry
to ask for, from any gate, is the disposition entry, and the
authority anchor it carries. Spent also at Proposition 3.1.6:
the count bound folds the crossings under a grant over one act
chain, and where a grant's acts stand on more than one act
chain the fold undercounts by construction, until the count is
taken over the authority record or the chains are joined.

**Inherited, OPEN-6, OPEN-7, OPEN-9.** OPEN-6: the disposition
alphabet's six values are taken as the table's rows, as filed;
why those rows and no others is the Transition Table's
derivation, standing in the mixed states Chapter One recorded.
OPEN-7: GEN 03's clauses, no traditional runtime and no sinks,
are used as stated from a working draft of authority NONE;
Remark 3.1.8 and Proposition 1.3.2's use here are re-derivable
obligations if the Sandbox's process amends them. OPEN-9: the
gate's judging ancestry terminates at roots cited, not derived
(Remark 3.0.5); every crossing in this chapter therefore rests,
at the head of its judging chain, on a citation, and the chapter
pays that price in the open as Chapter Two did.

**OPEN-11 (new): SEGMENTATION_COMPLETENESS.** Proposition 3.2.4
localizes failure to the segment after the last good receipt,
*within the segmentation presented*. The derivation assumes the
segmentation covers the crossing: that the destination of
`s_m` is the destination act the payment is for, and that no
stretch of the journey stands between one segment's destination
and the next segment's origin uncovered by any segment, a hand
off that no receipt receipts. A failure in an unsegmented stretch
is invisible to the localization, not because the derivation
missed it but because the record contains no segment for it to
be the failure of; the loss would present as a segment that
never completes, and the address the derivation returns would be
the address of the gap's far edge, not of the gap. That a given
crossing's segmentation is complete, that its segments compose
to its destination act with nothing left between them, is a
property of the governing presentation's construction, checkable
against the presentation's terms where the terms enumerate the
route, and not derivable from the segments' receipts alone. The
chapter names it because Proposition 3.2.4 is the result
readers will lean on hardest, and its hypothesis deserves the
same visibility as its conclusion.

**OPEN-12 (new): NONCUSTODIAL_DEPLOYMENT, the determination's
standing for a named platform.** Non-claim 3.3.5 separates the
conditional, which is proved, from the deployment claim, which
is a determination. The determination's standing for any named
platform is: its table replays, at receipt depth, to the
restricted form of Definition 3.3.1 over its whole history, and
no custody path outside the table stands. The first half is
recomputable by the parties the table concerns; the second half
is OPEN-4 at the custody path. Until both stand for a named
platform, "non-custodial" is, for that platform, a determination
in good standing or a determination in poor standing, graded by
the replay, and never an observed fact in the sense this set
reserves for measurements. The chapter records the predicate so
that the reader set's strongest commercial sentence carries its
grade on its face in the mathematics as it does in the prose.

---

## Notation index (additions to Chapters One and Two's)

- `p = (τ, g, dest, terms)`: a presentation (Definition 3.0.1).
- `Disp(p, k_b)`: the disposition function at a crossing's
  boundary point (Definition 3.1.1).
- Executed crossing: a pair whose disposition is ALLOW with its
  destination act receipted (Definitions 3.0.2, 3.1.4).
- `s_1, ..., s_m`: the segments of a segmented crossing
  (Definition 3.2.1).
- Completion receipt of a segment: its disposition entry and
  destination receipt, standing together (Definition 3.2.1).
- `P_j`: the payment obligation of segment `s_j`; a release is
  its movement transition, ancestry-bound to the completion
  receipt (Definition 3.2.3).
- Table: a chain whose entry bodies are only hashes, references,
  and states (Definition 3.3.1). Package: the thing itself, held
  by a holder, never a table entry (Definition 3.3.2).
- `M`, `spent(M)`, `rem(M) = B − spent(M)`: a manifest, its
  derived spend, and its derived remainder (Definitions 3.4.1,
  3.4.2).
- OPEN-11, OPEN-12: this chapter's named open predicates (§3.6),
  continuing the census of Chapters One and Two.

Chapter One derived the receipt and Chapter Two derived the
standing, and both left the act unaccomplished at their edges.
This chapter derived the accomplishment: a crossing as three
parties binding, of which two make an attestation and the third,
the gate's disposition, makes an execution; the disposition
returned once, for that crossing, under an authorization the
record counts as it spends; the long crossing built from short
ones so that payment waits for the destination act and failure
keeps an address in the one segment after the last good receipt;
a table that administers things of value while holding only
their fingerprints, their addresses, and their states, and so
cannot be made to hand over what it never held; budgets that end
by subtraction any reader can redo; and all of it running, at
machine prices, on a public chain whose count the reader is
invited to replace with their own. What the chapter could not
derive is printed where it stands: the segmentation's
completeness, the deployment grade of the non-custodial
determination, and the inherited seam where the destination act
commits on a record this one does not fold. A pile of settled
crossings, however, is not yet knowledge. Which questions remain
open, which determinations stand, and what a system does with
what it has not settled: that is the Chamber's machinery, and
Chapter Four takes it up.

---

*(Mathematical Set, Chapter Three, amendment generation 01.)*

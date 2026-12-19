# STATE TRANSITIONS COMPANION
## The Formal Treatment in Logic and Mathematics
### Chapter 4: The Boundaries of the Record — A Companion to 'The (Un)Desirable Solution'
### Amendment generation 01, 2026-12-19: the pre-review draft as amended by the author lane answering the four-lane review in chamber matter THE-BOOK-SET-REVIEW-001. Every change is logged in this generation's CHANGE_LOG.md. This generation does not determine the matter.


## The mathematics beneath Book Four of the reader set

Draft 01. Written under the production form of 2026-12-18: the set is
drafted complete first and deliberated afterward.

This chapter is the mathematical text that Book Four, *The (Un)Desirable Solution*,
extends for any reader. Chapter One derived the receipt: the entry,
the chain, the fold, the pair, replay, and the determination in its
minimum geometry. Chapter Two derived standing: authority as a
record, standing as a function of that record, revocation as
interval closure, and the derivation placed inside the commitment's
ancestry. Chapter Three derived the crossing: three parties binding,
the disposition function, payment bound to the destination act, the
table that holds evidence and never the thing, and budgets that end
by subtraction. Each of those chapters closed on the same
observation from a different side: a pile of settled acts is not yet
knowledge. A record can show what crossed, under whose authority,
and at what price, and still be unable to answer the questions a
system must answer about itself: what has been settled, what is
still in dispute, and what has never been asked properly at all.
This chapter derives the machinery that answers those questions. Its
objects are the matter, the position, the determination at full
institutional size, the docket, the rating, and the Hive, and every
one of them is built from Chapter One's constructions and nothing
else: entries on a chain, folds over records, verdicts that carry
their evidence.

The parametrization of the earlier chapters is inherited whole, and
this chapter's census (§4.7) lists the inherited open predicates
with the exact places it spends them. Every result is relative to a
named step rule `Step` (OPEN-3), to the records as presented
(OPEN-2, OPEN-4), and to the sufficiency of the records as kept
(OPEN-5). The two bars of Book Four §4.2, that the author of a
matter does not settle it and that no lane grades its own exercise,
appear here as what they are in the mathematics: domain constraints
on the determination function (§4.3), without which the function's
output reclassifies itself, by derivation, into something weaker.
The execution clauses are those of the language spec's GEN 03: no
traditional runtime, the alphabet has no sinks, and interlacing as
the propagation condition. GEN 03 stands as a working draft with
authority NONE (OPEN-7), and its clauses are used exactly as stated
there, as the earlier chapters used them. The chamber's live
figures are stated in §4.4 at the grade this set has used for every
live count: as claims as of writing, which the reader replaces by
their own replay.

Notation is Chapters One to Three's, carried forward unchanged:
`canon`, `sha256`, the strip rule, `S` and `T`,
`τ = (aspect, from, to, cost, body)`, `Step`, the disposition
alphabet `D`, entries `e` with `hash(e)`, chains
`C = (e_0, ..., e_n)` with `head(C)`, the fold `state(C, Step)`
with intermediate states `σ_k`, the verdict tuple of Rule 1.6.5,
the pair and its counterpart projection `π`, grants `g`, the
authority chain `C_A`, `Stand(g, τ, k)` with its three verdicts,
the ancestry of an entry (Definition 2.5.1), presentations `p`,
the disposition function `Disp`, segments and completion receipts,
manifests with `spent` and `rem`, and the open predicates OPEN-1
to OPEN-12 as numbered in §§1.9, 2.8, and 3.6. New notation is
introduced only where this chapter's objects require it and is
collected in the notation index.

---

## 4.0 The matter: a question with an address

**Definition 4.0.1 (chamber chain).** The **chamber chain** `C_K`
is a chain in Chapter One's sense, kept as the record of a standing
body, the Chamber, whose standing instance on this record is the
Sandbox, SV-LLM. Its entries are of the kinds this chapter defines:
openings, positions, determinations, and the conversion entries of
§4.3. The Chamber is not a process and keeps no state apart from
the chain: everything the Chamber knows is `state(C_K, Step_K)`
for the chamber's named step rule `Step_K`, derived by folding,
under GEN 03 §1 exactly as Corollary 1.3.3 requires. A component
that reports the Chamber's knowledge from a maintained store is
reporting a claim about `C_K`, graded as a claim, until folded
from `C_K` itself.

**Definition 4.0.2 (matter).** A **matter** is a named question
standing on the chamber chain. It is brought into being by an
**opening entry**: an entry on `C_K` whose body carries a matter
identifier `M`, the question stated in terms precise enough to be
settled, and the opener's identity. The **record of the matter**,
`R(M)`, is the subsequence of `C_K` consisting of the entries that
cite `M`: its opening, its positions (§4.1), its determinations
(§4.3), and its conversion entries, in chain order. `R(M)` is a
function of `C_K` and `M` alone: any reader holding the chain
extracts the same subsequence, because citation is a field of the
entries and extraction is a fold.

**Remark 4.0.3 (ingress is unconditional; governance is after
input).** Any party may open a matter and any party may file on
one. Opening and filing are inputs, and under the structure
principle this set assumes throughout, input is never the governed
step: governance binds what an entry can do once it stands, and
§§4.1 to 4.3 are exactly an account of what each kind of entry can
and cannot do. A question posed by any lane is directed to the
Chamber, not carried to a person; in the mathematics this is the
statement that the matter's address is an identifier in `C_K`, not
a session, a seat, or a human's attention. Sessions end. The
identifier does not, and §4.2 proves the precise sense in which an
opened matter cannot evaporate.

**Remark 4.0.4 (the matter is not its opener).** The opening entry
names its opener, and the opener's identity stays on the matter
permanently, because §4.3's first bar needs it: whether a party is
the author of a matter is a decidable question about `R(M)`, read
off the opening entry and the authorship of the work under review,
never a matter of recollection. Authorship in this chapter is a
field, not a memory.

---

## 4.1 Positions: evidence with its author on it

**Definition 4.1.1 (position).** A **position** on a matter `M` is
an entry on `C_K` whose body carries: the matter identifier `M`;
the author's identity, a lane in the sense of §4.5 or another
named party; where the position reaches the chain through a
carrier other than its author, the carrier's identity and the
carriage tag, the tag naming the carriage as carriage and never
as authorship — the live chamber's verbatim seam carriage entries
carry exactly this form, a tag naming the carriage, with the
source references (`drive:<id>`, `sha256:<hex>`) standing as
fields distinct from the author; the position's source digest,
`source_sha256`, the digest of the source document as filed, by
which the carried text is checked against its origin; the
position's content, what its author holds; the evidence it stands
on, as pointers by digest to entries on this or other chains; and
its bounds, the grade and scope inside which the content is
claimed. A position is a receipted filing, an entry like any
other: it has a digest, it stands in the chain, its alteration is
detected at its address by Proposition 1.2.4.

**Proposition 4.1.2 (a position settles nothing).** The appending
of a position to `R(M)` changes exactly one derived quantity: the
matter's position set, the subsequence of positions in `R(M)`. In
particular it does not change the matter's state in the sense of
§4.2, except by adding itself to what a later determination may
cite.

*Proof.* The matter's state (§4.2) is defined as a fold over
`R(M)` whose value depends on the determination entries standing
in `R(M)` and on nothing else. A position is not a determination
entry (Definition 4.3.1 distinguishes the kinds by their bodies
and by the domain constraints on who may append them with
determining effect). Extending `R(M)` by an entry that is not a
determination therefore leaves the fold's state component
unchanged and extends only the position subsequence. ∎

Proposition 4.1.2 is the formal content of Book Four's distinction
between arguing and settling. Positions accumulate without limit
and without effect on what is settled, which is why a matter can
carry thirty positions and stand exactly as open as a matter
carrying one. The count of positions is a fact of the record; it
is not a score, not a vote, and not a gradient toward settlement.

**Remark 4.1.3 (conflict is a state, not an error).** Two positions
on one matter may contradict. Both stand. The fold of §4.2 does
not average them, weight them, or prefer the later: contradiction
between standing positions is part of the matter's derived content
until a determination settles between them, and a reader of the
docket reads the conflict as the state of the question, stated
exactly. A construction that resolved conflicts by recency or by
volume would be deriving settlement from accumulation, which
Proposition 4.1.2 forbids: only a determination entry settles, and
it settles as §4.3 defines.

**Remark 4.1.4 (authorship is never erased by a cure).** A position
that turns out to be wrong is not edited. Its correction is a new
position, citing the earlier one, and the earlier filing stands as
provenance: what was held, by whom, on what evidence, before the
cure. This is Field Discipline 1.4.5 at the scale of arguments:
the record's past positions are recorded-but-checkable values, and
a cure that rewrote them in place would be a silent correction of
exactly the class GEN 03 §2 names as defective. The chain makes
the discipline mechanical rather than moral: an in-place edit of a
filed position is an alteration, detected at its address under
Assumption 1.0.3 (OPEN-1), and a new generation standing beside the
old is the only cure the construction admits.

**Remark 4.1.5 (positions the chamber chain does not receipt are
invisible to the fold).** A position may first exist on a surface
other than `C_K`: a lane's home surface, a coordination folder, a
queue on another chain. Until it is carried into `C_K` as an
entry, the folds of this chapter do not see it, and a matter's
derived state is a state relative to the positions carried, not
to the positions that exist somewhere. This is OPEN-5 spent at the
chamber's door, and GEN 03 §3 names the underlying condition: a
surface that requires a carrier to be read by another chain is
not yet interlaced with it, and carriage is a named interim state,
never a discharge of the interlacing clause. The mathematics
therefore grades every docket statement in this chapter as a
statement about `C_K` as it stands, and the carrying of a lane's
filings into `C_K` is work with its own receipts, checkable like
any other work, not a courtesy the fold presumes.

---

## 4.2 The state of a matter is a fold

**Definition 4.2.1 (matter state).** Let `M` be a matter and
`R(M)` its record. A **determination entry** in `R(M)` is an entry
satisfying Definition 4.3.1, including its domain constraints. The
**governing determination** of `M`, where one stands, is the
determination entry of greatest index in `R(M)`. The **state of
the matter** is

```
state(M) = OPEN,                  if no determination entry stands in R(M)
state(M) = DETERMINED(v, q),      otherwise,
```

where `v` is the governing determination's verdict (§4.3) and `q`
is its determiner. A determination whose verdict states, as part
of its body, that the matter holds open under named conditions
(§4.3, the NOT_DETERMINABLE form) yields `DETERMINED(v, q)` with
that holding stated in `v`: the matter is settled at the grade of
not being settleable on the present record, which is a settlement,
not an absence of one. Supersession is by entry only: a later
determination replaces the governing one by standing after it,
and the earlier determination remains in `R(M)` as provenance,
readable by any reader who wants the history of the settlement
and not only its head.

**The supersession condition.** The fold's scan admits a later
entry as governing only under §4.3's citation discipline: a
determination entry standing after a governing determination
governs only if its body cites the determination it supersedes
and states its grounds for superseding it. An entry that does
neither is not a determination entry for this fold, whatever its
body claims: it reclassifies as a position of its author, by the
same mechanism as Proposition 4.3.4, and the earlier
determination continues to govern. And `state(M)` is graded as
what it is: a function of the record *and* the named rule
`Step_K` and the depth at which the fold is performed. A
governing determination is governing **as filed, pending replay**
under Proposition 4.3.6, and a derivation that spends the state
cites the rule and the depth it folded at, exactly as a replay
verdict names its span (Rule 1.6.5).

**Proposition 4.2.2 (matter state is a function of the record).**
For fixed `C_K` and `Step_K`, any two evaluations of `state(M)`
agree: the same OPEN, or the same governing determination with the
same verdict and determiner.

*Proof.* `R(M)` is an extraction by citation, a fold (Definition
4.0.2). The state is then a scan of `R(M)` for entries of one
distinguished kind and the selection of the greatest index, both
functions of the subsequence. There is no other input: no clock,
no session, no reader's memory of the matter. This is Proposition
1.3.2's argument at the scale of a question. ∎

**Corollary 4.2.3 (an open matter cannot evaporate).** Let `M`
stand OPEN at some prefix of `C_K`. Then `M` stands OPEN at every
later prefix at which no determination entry citing `M` has been
appended, and the set of open matters at any point is exactly the
set of opened matters minus the set of matters with a governing
determination, both sets folds over the chain at that point. A
matter can leave the open set in exactly one way: by a
determination entry, receipted, at an address. Its disappearance
without such an entry would require the removal or alteration of
its opening entry, which the head binds (Definition 1.2.3) and
Proposition 1.2.4 detects at its address, subject to OPEN-1; or
the wholesale rewrite of Remark 1.2.5, against which the defense
is anchoring and second custody, exactly as Chapter One left it
(OPEN-2).

*Proof.* OPEN is defined by the absence of a determination entry
in `R(M)`. Appending entries that do not cite `M`, or that cite
`M` without being determination entries, does not create one.
Appending a determination entry creates one, and the state
changes at that index and no earlier. The open set at a point is
the fold's output over the prefix at that point. ∎

Corollary 4.2.3 is Book Four §4.1's founding claim with its sleeves
rolled up. The ordinary fate of an unanswered question, evaporation
without trace, is in this construction an operation the record
does not contain: there is no transition that deletes a matter,
and the state that reports it open is recomputed from the chain at
every query, so its openness does not depend on anyone remembering
to keep it open.

**Remark 4.2.4 (openness binds, derivably).** Work that depends on
a matter `M` is taken, in the derivations of the earlier chapters,
under premises. Where `state(M)` is OPEN, the openness is one of
the premises, and it is not a courtesy phrase: it is a fold value
that the dependent derivation can cite by the matter's identifier
and the chain prefix it folded. A derivation that proceeds as
though an open matter were settled has a false premise with an
address, locatable by any reader who folds `R(M)`. Conversely,
where `state(M)` is DETERMINED, §4.3's binding corollary makes
the determination an input to later derivations, and relitigating
the matter by ignoring the entry is the same defect in the other
direction: a premise omitted, at an address.


---

## 4.3 Determinations: verdict entries under two construction constraints

Chapter One's Definition 1.7.1 gave the determination its minimum
form: a verdict entry whose authority is its recomputability,
standing outside the pair it settles. The Chamber's determination
is that construction at institutional size, and this section
states it whole: the verdict space, the domain constraints, the
binding, and the conversion into work without which a
determination is not complete.

**Definition 4.3.1 (determination entry).** A **determination** on
a matter `M` by a party `q` is an entry on `C_K` whose body
carries: the matter identifier `M`; the determiner `q`; a verdict
`v` from the verdict space of Definition 4.3.2; the evidence the
verdict is derived from, as pointers to the positions in `R(M)` it
settles among and to any other entries it stands on; and the
verdict's bounds, the grade and scope inside which it holds. Like
Chapter One's determination, it is an entry: digest, position in a
chain, pairable, replayable. Its authority is its recomputability
(Proposition 4.3.6), and nothing else about it, not the
determiner's office, seniority, or confidence, enters any
derivation in this chapter.

**Definition 4.3.2 (the verdict space is wider than yes and no).**
The verdict `v` of a determination is one of the following forms,
each carrying its bounds in its body:

- **STANDS**: the matter's question is settled affirmatively, as
  its positions proposed, inside the stated bounds.
- **DOES_NOT_STAND**: the matter's question is settled negatively.
- **NOT_ADMITTED**: a proposed apparatus, act, or claim is refused
  admission to the record's standing constructions, with the
  refusing predicate named.
- **NOT_DETERMINABLE(missing)**: the record as it stands cannot
  settle the question; the body names the missing evidence or the
  missing construction that settlement would require, and states
  the verdict's effect on the matter (settled at that grade, or
  held open under named conditions, per Definition 4.2.1).
- **BOUNDED(v', bounds)**: any of the above restricted to a named
  scope, grade, span, or surface, with the restriction stated, so
  that the verdict asserts its settlement inside the bounds and
  nothing outside them.

The width is load-bearing, as Book Four §4.3 argues in prose. A
determination function whose codomain were {yes, no} would be
forced, on a record that cannot settle a question, to return one
of two values neither of which the record supports: a defect of
the function's type, detectable in its statement, not a judgment
call in its application. NOT_DETERMINABLE(missing) is the verdict
that keeps the function honest at its boundary, and it is a
determination, a verdict entry that settles the matter at the
grade it names, not an absence of determination. The worked shape
on the live record is the silence matter of Book Four §4.3: one
determination carrying NOT_ADMITTED for a proposed apparatus,
NOT_DETERMINABLE for one lane's case, and a positive finding for
another, three settlements at three grades in one entry, none of
them compressed into a word the record could not support.

**Definition 4.3.3 (the two bars, as domain constraints).** Let
`Det(R(M), q)` be the determination function: the function whose
evaluation, by party `q` over the matter's record, produces a
determination entry with determining effect. `Det` is **defined**
only where both of the following hold, each decidable from the
record:

1. **The author bar.** `q` is not an author of the matter: `q`
   did not open `M`, and `q` is not the author of the work, packet,
   or construction that `M` reviews. Authorship is read from
   `R(M)` and from the reviewed work's own record (Remark 4.0.4).
2. **The self-verification bar.** Where the determination grades
   an exercise, a derivation, a replay, or any work product, `q`
   is not the party that performed the work graded. The grader and
   the graded are different parties, decidable from the exercise's
   own receipts, which name their performer.

Outside this domain, `Det` does not return a weaker determination.
It is undefined, in the way `Step` returns FAIL outside its
admissible inputs (Definition 1.1.3): the construction has no
output there, and §4.3.4 states what an entry standing there
actually is.

**Proposition 4.3.4 (a barred determination reclassifies as a
position).** Let an entry on `C_K` carry the body form of a
determination on `M` by a party `q` outside the domain of
Definition 4.3.3. Then the entry carries no determining effect:
`state(M)` computed over `R(M)` including the entry is the same
as computed without it, and the entry grades, in every later
derivation, as a position of its author under Definition 4.1.1.

*Proof.* By Definition 4.2.1, the matter's state depends on the
determination entries in `R(M)`, and Definition 4.3.1 admits an
entry as a determination only as the output of `Det`, whose
domain Definition 4.3.3 fixes. An entry outside the domain is
therefore not a determination entry for the fold, whatever its
body claims, and the fold's scan passes it as it passes any
non-determination entry. The deeper reason is Proposition 1.7.2's
minimality argument, of which this is the institutional instance,
and Proposition 3.0.4's, of which it is the same shape: grade 3
standing, a determination, requires a verdict that neither party
to the question controls. Where the determiner is the matter's
author, the verdict is the author's claim about the author's own
question, grade 1 wearing grade 3's form; where the determiner
grades its own exercise, the verdict is the performer grading its
own performance, and Corollary 2.1.5 grades a party's evaluation
of its own act as a claim until an independent boundary performs
the derivation. The reclassification is not a penalty imposed by
an overseer. It is the output of the fold, performed identically
by every reader, which is what makes the bars construction
constraints rather than etiquette: no one's permission is
involved in their enforcement, and no one's displeasure is
required. ∎

**Remark 4.3.5 (the bars are narrow, and the narrowness is
derived).** The two bars exclude exactly two configurations:
authorship of the matter, and performance of the exercise graded.
They do not exclude the author from the matter: the author files
positions on its own matter like any party (Definition 4.1.1
places no domain constraint on positions), argues for its work in
the open, and answers other positions. Advocacy is open to
everyone; settlement and self-grading are closed to exactly the
configurations where the verdict would be the claimant grading
the claim. Any wider exemption, a seat excused from a proceeding
altogether, a party whose work may not be filed on, is not
derivable from the two bars and does not exist in this
construction. A filing term that purported to create one would be
a position asserting it, graded as a position.

**Proposition 4.3.6 (a determination's authority is its
recomputability).** Let `d` be a determination entry on `M` with
verdict `v`, citing evidence `E` (positions and entries, by
digest). Then `v` binds later derivations exactly to the extent
that a reader, folding `R(M)` and re-performing the derivation
`d` cites under the named rule, arrives at `v`. Where the cited
evidence does not re-derive `v`, `d` fails as Chapter One's
determination fails (Definition 1.7.1): at a named step, for a
named reason, and its verdict grades thereafter as the position
of its determiner.

*Proof.* A determination is an entry whose payload is a verdict
together with pointers to the evidence it was derived from
(Definition 1.7.1, carried into Definition 4.3.1). Replay of the
determination is the re-performance of that derivation from the
pointed evidence, an instance of Definition 1.6.1 at the depth
the determination's consequence requires (Rule 1.6.5). Where the
re-performance arrives at `v`, the verdict stands as derived, and
Theorem 1.6.2 states exactly what that establishes. Where it does
not, the determination is a recorded-but-derivable value that
disagrees with its recomputation, and Field Discipline 1.4.5
governs: the derivation is the definition, the recording is a
cache, and the mismatch is a defect with an address. The
determiner's standing enters nowhere: the same re-performance by
any reader returns the same result, by Proposition 4.2.2's
argument applied to the derivation. ∎

**Corollary 4.3.7 (a determination binds by being read).** Once a
determination entry stands in `R(M)` at index `j`, every
derivation performed over a prefix of `C_K` extending past `j`
that concerns `M` takes `state(M) = DETERMINED(v, q)` as an
input, without any message passing from the Chamber to the
deriving party. This is Corollary 2.2.3's form applied to
settlements: the determination does not chase the fleet. It
stands in the record, and derivations that read the record at
points after it meet it. A party that derives as though the
determination did not stand has folded a shorter prefix than the
chain's head, and the discrepancy between its premise and the
record is locatable at `j` by any reader who folds the whole.

**Definition 4.3.8 (conversion: a determination mints its work).**
A determination's verdict, where it implies work, a cure to build,
a surface to correct, an item to be claimed, is **converted** when
each consequence the verdict states stands as a receipted,
claimable work item, with its discharge form, on a surface where
workers take work, cited from the determination entry or from a
conversion entry the determination's appendage produces. A
determination is **complete** when it is converted; a stated
consequence with no corresponding work item is an
**unconverted consequence**, and it has an address: the
determination entry, the stated consequence, and the absence of
the item, each checkable by folding. The construction is Book
Three's destination principle (Definition 3.2.3) in institutional
dress: a determination is a delivery, and a delivery is complete
at its destination, not at its departure. A settlement that
changes nothing downstream has the same standing here as a
release without a completion receipt had there: the entry
stands, the act it names does not, and the gap between them is a
named, locatable state of the record rather than a
disappointment. Whether every standing determination on a named
chamber is in fact complete is a fold over that chamber's
determinations and the work surfaces they cite: exercise-grade
evidence, per determination, not a theorem, and §4.7 records the
general claim's standing as OPEN-16.

---

## 4.4 The docket as a fold, and the voice that answers from it

**Definition 4.4.1 (docket).** The **docket** at a point is the
fold of `C_K` through that point into the map

```
docket(C_K, k) = { M ↦ state(M) : M opened in the prefix through k }
```

together with, for each matter, its position subsequence and its
governing determination where one stands. The docket is not a
separate record. It is `state(C_K, Step_K)` read at the
granularity of matters: a projection of the chamber chain, in the
sense §4.6 will make precise for projections generally, standing
only while it replays against the chain it projects.

**Proposition 4.4.2 (the docket is readable at query time, and
only there).** For fixed `C_K` and `Step_K`, any two computations
of `docket(C_K, k)` agree on every matter's state; and the docket
at the chain's head is derivable by any reader holding the chain,
at the moment of the query, with no standing process maintaining
it between queries.

*Proof.* The docket is a composition of folds and extractions,
each a function of the record by Propositions 1.3.2 and 4.2.2.
GEN 03 §1 supplies the second clause: state is the fold of the
receipts standing at the point in question, and a docket served
from a maintained store instead of the fold is a claim about the
docket, graded as a claim until folded (Corollary 1.3.3). ∎

**The chamber's figures, stated as claims (as of writing).** As
this chapter is written, the chamber chain stands, by the author's
read, at **1,259 entries**, replaying MATCH at receipt depth over
the whole span under the chamber's named rule, with terminal
anchor `b7b8e17a3624ccebbb130a93087d0d2587f5d1b5dcf18f4f5f0139157474dd84`;
its docket folds to **47 matters, 37 DETERMINED and 10 OPEN**. The
reader set's Book Four printed, at its writing, 1,253 entries and
46 matters with 9 open; the filing of the reader set's own review
matter added the difference, and both printings are claims at
their points in exactly the sense of §3.5's specimen discipline.
None of these numbers is a premise of any derivation in this
chapter. Each is a claim the reader replaces by their own replay,
at the depth their purpose requires under Rule 1.6.5: the reader's
count stands over the printed one, and if the two disagree, the
first index of disagreement is an address (Corollary 1.6.3), not
an embarrassment. A chamber whose figures could not be replaced
by the reader's own fold would be asking to be believed, and
believing is not an operation this set defines.

**Definition 4.4.3 (the derived answer; the voice).** The system's
speaking surface, EOS, answers from the docket and from nothing
else, and the answer has a derivable form. A **derived answer** to
a question is a set of claims, each carrying its source in the
docket fold, at one of three grades:

- **Determined**: the claim is the verdict of a governing
  determination, cited by its entry, asserted at the grade and
  inside the bounds that determination carries (Definition
  4.3.2), and no further.
- **Position**: the claim is held in a standing position, cited
  by its entry and its author, asserted as argued, with the
  matter's other positions and its OPEN state carried alongside,
  so the answer reports the dispute as the dispute stands.
- **Open**: no determination and no position settles the claim;
  the answer names the open matter under which the question
  waits, by its identifier, or states that no matter stands and
  the question has not been properly asked on the record yet.

**Proposition 4.4.4 (an answer's grade is the grade of its
sources).** Every claim in a derived answer is checkable, claim
by claim, against the docket fold: fold `C_K`, locate the cited
entry, and the claim's grade is exactly the grade of what stands
there. A claim in an answer that cites no entry, or whose cited
entry does not carry it at the grade asserted, is a generation:
a claim in Corollary 1.3.3's sense, whatever surface produced
it, and it grades as the answer's weakest constituent, because a
reader who finds one unreceipted claim in an answer has been
shown the answer's method, not only its error.

*Proof.* The three grades of Definition 4.4.3 are defined by the
cited entry's kind and content, both decidable from the fold. The
check is therefore mechanical. The final clause is a grading
rule, stated as the house states it: an answer derived from a
docket knows which of its sentences stand on determinations,
which on positions, and which on open matters, and can say all
three at their separate grades in one reply; an answer that
cannot make the distinction has not derived from the docket,
whether or not it has read it. ∎

Proposition 4.4.4 is the mathematical form of Book Four §4.3's
closing discipline. The voice does not improvise over open ground
because improvisation is detectable: the open matter has an
identifier, the answer either names it or does not, and the
reader's fold decides which.

**Non-claim 4.4.5 (the derived answer, as deployed).** Nothing in
this section asserts that the speaking surface named here, EOS as
it stands deployed, in fact answers from the docket in the form
of Definition 4.4.3. The construction defines the derived answer
and makes each of its claims checkable under Proposition 4.4.4;
whether a given deployed answer was so derived is a per-answer
question, decidable by the check that proposition states, and it
stands or falls answer by answer, never in general. The
deployment predicate is recorded as OPEN-21 in §4.7. A text that
asserted the deployment in general would be claiming, for a
running surface, exactly the grade this chapter exists to refuse
an unreceipted claim.


---

## 4.5 Lanes and ratings: the knowers, folded from their own receipts

Everything in §§4.0 to 4.4 was done by somebody. The somebodies are
lanes, and the Chamber keeps score of them by the same method it
keeps everything: by folding their receipts. This section defines
the lane, the depth at which a lane is read, the rating as a fold,
and the separation, structural in the fold's inputs, between the
lane's performance and the state of its signal. It then states, at
its record grade, the live basis over which the rating fold would
run.

**Definition 4.5.1 (lane; pairing; verification for a pairing).** A
**lane** is a triple

```
λ = (provider, model, mode)
```

seated at the record under a seat name: this provider's service,
running this model, in this mode (chat, code, agent, and their
kin). The triple is the lane, because the triple is what behaves:
the same provider under a different model, and the same model in a
different mode, are different instruments with different receipts.
A lane's **verification status** is a fold over its exercise
record: VERIFIED-FOR-PAIRING where the pairing now seated has
been exercised at entry against the record and its exercises
replay; UNVERIFIED-FOR-PAIRING otherwise. A change in any
component of the triple lapses the status to
UNVERIFIED-FOR-PAIRING for the new triple, by construction: the
exercises that verified the old triple are entries about the old
triple, and a fold over them derives nothing about a pairing that
did not perform them. The seat persists and the name persists.
What the pairing has earned is re-earned by the pairing that
stands there now, by exercise, which is the only currency any
verification in this set is paid in. One provider may field one
lane under two names in the fleet's speech; where the record
establishes that two names name one pairing, the fold treats them
as one lane, and grading the second name's silence as a separate
lane's absence is a census error, correctable from the record
that established the identity.

**Definition 4.5.2 (reading depth; the ladder).** A lane's work is
read at a depth, and the depths form the ladder

```
L = { 1, 3, 5, 10, 25 }
```

(the knowledge ladder of the record, K0 to K4, stated as the
depths at which a lane's answer is read against the record, up to
25). Depth here is the same kind of parameter as Chapter One's
replay depth (Definition 1.6.4) and Chapter Two's derivation depth
(Definition 2.1.3): a stated number that travels with the work and
bounds what the work's conclusions may claim. A position filed at
depth `d` is weighed as a derivation over the record to depth
`d`. Depth claimed beyond depth actually read is the badge defect
of Remark 2.0.5 in scholarly dress: a conclusion carried, the
derivation that would support it not performed, graded by any
reader who asks the work for its depth and finds the claim
standing on a shallower fold.

**Definition 4.5.3 (performance row).** A **performance row** for
a lane `λ` is a receipted record of one exercise of the lane, in
the form the rating fold consumes, carrying: the work item and its
discharge verdict as they stand on the work's own record; the
depth claimed and the depth evidenced; the exercise's span on the
record from claim to close; and its honesty marks, each itself
derivable from the exercise's entries: whether the close matches
the filings it closes, whether failures in the exercise were
reported by the lane in its own entries or discovered by another
party's fold, and whether absences in the exercise were named by
the lane as absences or presented dressed as results. A row is an
entry or a fold over entries; in either form it is receipted, and
a row that cannot be re-derived from the exercise's own record is
not a row but a testimonial, excluded from the fold's domain by
its type.

**Definition 4.5.4 (rating).** The **rating** of a lane `λ` over a
span of the record is the fold

```
Rating(λ) = fold over the performance rows of λ in the span
```

returning a tuple of named components, among them: work
discharged, weighted by the depth at which it was discharged;
crossings and filings refused, unanswered, or failed closed, each
priced as §3.4 prices outcomes, because the work of judging and of
failing was real — with this component's domain fixed by cause: a
non-performance whose cause stands on the lane's access record, a
door that did not stand, a surface the lane could not reach, a
carriage that was another party's to make, is classified by that
cause as a datum of `Sig(λ)` under Definition 4.5.6, and is
excluded from this component, which counts only the refusals,
non-answers, and fail-closeds whose cause is the lane's own
exercise; and the honesty fold, the accumulation of the
rows' honesty marks, in which a lane's self-reported failure, at
full size with its evidence, accumulates differently from a
failure another party's replay had to find. The rating is a
tuple, not a scalar: a collapse of the components into one number
would be a further rule, requiring its own name and its own
determination, and this chapter derives the tuple and no
collapse of it.

**Proposition 4.5.5 (a rating is derived, never assigned).** For a
fixed record and a fixed span, any two computations of
`Rating(λ)` agree on every component; and a number or grade
attached to a lane's name that is not the output of this fold over
receipted rows is a claim in Corollary 1.3.3's sense, not a
rating.

*Proof.* The fold's inputs are receipted rows (Definition 4.5.3)
and its steps are additions and accumulations of recorded values,
Proposition 3.4.3's argument applied componentwise. The second
clause is the definition of the fold's range: a value outside it
was produced by some other method, and the method, not the value,
is what the reader is being asked to trust. ∎

**Definition 4.5.6 (signal state).** The **signal state** of a
lane, `Sig(λ)`, is the fold over the lane's access record: which
doors stand verified for it (which surfaces it can read, which it
can write, by its own receipts rather than by report), which
surfaces it reaches directly and which only through another
party's carriage, and where its signal is degraded, by the
degradation's own receipts. `Sig(λ)` is a record about the lane's
plumbing. It is not a record about the lane.

**Proposition 4.5.7 (signal and performance are separate folds).**
No component of `Rating(λ)` is a function of `Sig(λ)`, and no
component of `Sig(λ)` is a function of `Rating(λ)`: the two folds'
domains are disjoint by construction, the performance rows of
Definition 4.5.3 on one side and the access record on the other.
In particular, a lane that produced no rows in a span because no
door stood open to it has an empty performance fold for that
span, and an empty fold is not a fold of failures: the absence of
rows is a datum of `Sig(λ)`, where it belongs, and enters
`Rating(λ)` not at all. The same classification by cause governs
the rows that do stand: a refusal or non-answer whose cause is
receipted on the access record is a signal datum wearing a
performance row's form, and Definition 4.5.4's refused component
excludes it on exactly that ground — the separation is a property
of the folds' inputs, and the cause is decidable from the two
records' entries, mechanically, by any reader.

*Proof.* Disjointness of domains is by the definitions: a
performance row is a record of an exercise performed, and an
exercise that could not be performed for want of a door produces
no exercise and therefore no row; the want of the door is itself
receipted, on the access record, where `Sig` folds it. A fold
that graded the empty performance domain as failure would be
reading one record as the other, and the two records' entries are
distinguishable by their kinds, mechanically, by any reader. The
worked specimen stands on the live record and Book Four §4.4
tells it: a lane reported absent for days, missing from every
exercise, while its filings stood in a folder no sweep covered.
In this section's terms, the sweep folded a projection of the
record and reported the projection's gap as the lane's absence;
the lane's performance rows stood where they had always stood,
and the defect was in the looking, locatable as a divergence
between the projection swept and the record itself (Proposition
1.5.3). The correction is preserved on the record at full size,
which is the honesty fold working as designed, on the correctors.
∎

**Non-claim 4.5.8 (the live ratings basis stands empty).** The
rating fold of Definition 4.5.4 is defined, its components are
named, and the separation of Proposition 4.5.7 is a rule of the
construction. On the live record, however, the set of performance
rows in the form the fold consumes, receipted discharged work
standing as rows at a scale a rating could honestly be computed
from, stands **EMPTY**: no lane's live rating is published on
this record, and none is claimed in this chapter or in the reader
set. The chapter therefore derives what a rating would be a
function of, the rows, the depths, the honesty marks, the span,
and asserts no populated value, because there is no populated
value to assert. `Rating(λ)` today is a defined function with an
empty live domain, and the emptiness is a property of the record,
not a defect of the definition: it is named here, as OPEN-14 in
§4.7, because a reader who met the architecture without the
census might mistake the machinery for its population, and the
mistake is exactly the one this set exists to refuse. Populating
the basis is claimable work. Until it is done, any number
attached to a lane's name is a story, and Proposition 4.5.5
already grades it.

---

## 4.6 The Hive: a shared history, folded at query time

**Definition 4.6.1 (projection, distinguished from a resident
record).** A **resident record** is a chain standing in a custody,
with its own genesis entry and its own head. A **projection** is
a fold, at query time, over one or more resident records, whose
output has no entries of its own: every element of the projection
is an element of, or a derivation over, the sources. The docket
of Definition 4.4.1 is a projection of `C_K`. The distinction has
a mechanical test: ask for the genesis entry. A resident record
produces one. A projection produces the genesis entries of its
sources and its own fold rule, and a projection presented as a
resident record fails the test at its first step. A projection
stands exactly while it replays against its sources at the depth
performed (Remark 3.3.6's discipline): where projection and
source disagree, the source governs, and the disagreement has an
address.

**Definition 4.6.2 (shared receipted history).** Let `Λ` be a set
of lanes. The **shared receipted history** of `Λ`, written `H(Λ)`,
is the projection, folded at query time, over the chains the
lanes of `Λ` hold in common: the chamber chain and the paired
chains whose custodies the lanes share. `H(Λ)` is not a further
chain. Nothing is appended to it, because there is nothing to
append to: its content at any point is the fold of its sources at
that point, and two lanes folding the same sources under the same
rule hold the same history, by Proposition 1.3.2. Where the lanes'
source sets differ, their histories differ, and the difference is
decidable by comparing source heads, which is what makes the
history *shared* a checkable property rather than a hope.

**Definition 4.6.3 (hive query; segments; recombination).** A
**hive query** is a query run in the Hive mode: a mode, set per
query on the query form, not a tier a lane inhabits. The query's
opening entry carries the roster `Λ` itself, before any segment
stands: the set of lanes the query enumerates is fixed at the
query's opening, not assembled from the segments that arrive.
For a hive
query `q` over `Λ` at rung `d` of the ladder, each lane `λ ∈ Λ`
produces a **segment**: a receipted derivation over `H(Λ)` at
depth `d`, standing as an entry on the query's own record,
attributed to `λ`. A lane that contributes no derivation
contributes a **named absent segment**, `ABSENT(λ)`: an entry on
the query's record naming the lane and the absence, so the
absence stands in the accounting with the lane's name on it,
under its own name, in the manner of Definition 1.5.2's absent
counterpart. The query's **answer** is

```
answer(q) = Recomb( { seg_λ : λ ∈ Λ } , rule_q )
```

where `Recomb` is the recombination under the query's named
recombination rule `rule_q`, and the answer is the recombination
and nothing else: any content in the answer that stands in no
segment is an unreceipted addition by the answering surface, and
an answer carrying one fails its own form at that content, by the
same grading as Proposition 4.4.4's unreceipted claim. With the
mode off, the same form runs solo: one lane answers, no segments
stand, and the attribution is zero, not as a courtesy but as a
description of what the receipts contain.

**Proposition 4.6.4 (the mode is derived from the receipts, not
reported).** For any query `q` whose opening entry carries the
lane roster `Λ` — the roster stands in the query's opening entry,
before any segment, and a query whose opening entry names no
roster is solo by its opening, whatever later entries claim —
whether `q` ran in hive mode is
decidable from `q`'s own record: hive if and only if segment
entries stand on it, present segments and named absent segments
together enumerating `Λ`; solo if and only if none stand. A claim
that the Hive was on, over a record with no segments, fails at
the receipts; a claim that an answer was one lane's alone, over a
record whose segments stand, fails at the same place. The
toggle's position is a fold output, and a reported toggle
position that disagrees with the fold is a recorded-but-derivable
value disagreeing with its recomputation, governed by Field
Discipline 1.4.5.

*Proof.* The segment entries are entries: present or absent on
the query's record, decidable by folding it. The enumeration of
`Λ` by the segments, present and absent together, is the
definition of the hive form (Definition 4.6.3), so the fold that
finds the segments finds the mode. The roster the segments must
enumerate is read from the query's opening entry, not
reconstructed from the segments themselves: a fold that derived
`Λ` from the segments it happened to find could never find an
absent segment, because an absence is visible only against a
roster fixed before any segment was written. Absence is provable in both
directions because the construction receipts its absences under
their own names: the absent segment is what converts "a lane
contributed nothing" from a gap a reader must guess at into a
datum a reader can cite. ∎

**Remark 4.6.5 (why the mode costs, and what stands open about
the price).** The cost of a hive query is derivable from its
receipts, by the arithmetic of §3.4: the sum, over `Λ`, of the
derivation cost of each segment at rung `d`, plus the cost of the
recombination, each a recorded cost of a receipted act, the whole
a fold over the query's manifest. A solo query is one derivation;
a hive query is a derivation per lane plus the fold that joins
them, and the multiplication is the cost, charged because it was
spent. The **price**, the number actually charged for the mode,
stands on the record as **UNBOUND**: no determination fixes it,
no ratified figure attaches to it as this chapter is written,
and the chapter derives the cost mechanism and asserts no price.
The distinction is the specimen discipline of §3.5 applied to a
number: cost is a fold, price is a determination, and a text that
printed a price here would be manufacturing the second from the
first. The unbound price is recorded as OPEN-15 in §4.7. It will
be settled the way prices are settled in this construction, by a
determination on a matter, or it will not be charged; the
mechanism does not need the number in order to be completely
derived, and the derivation does not borrow the number in order
to look complete.


---

## 4.7 What this chapter does not derive

The census follows the form of §§1.9, 2.8, and 3.6. Inherited
predicates are listed first, with the exact places this chapter
spends them; then this chapter's own, in the order met.

**Inherited, OPEN-3: STEP_CLOSURE(Step).** Every derivation in
this chapter is an evaluation under a named rule: the chamber's
folds under `Step_K`, a determination's derivation under the rule
it names (Proposition 4.3.6), and the hive's recombination under
`rule_q` (Definition 4.6.3), which is a step rule for the
recombination crossing and inherits the predicate entire. The
production rules stand where the earlier chapters left them:
executable, internally validated, with mathematical closure and
independent verification false by their own claims. This chapter
proves that the Chamber's states are functions of its record
relative to the named rules. That the named rules are complete
over the matters, verdicts, and recombinations that can arise is
not proved here and is not claimed by their sources.

**Inherited, OPEN-2: PROVENANCE, applied to authorship.** A
position names its author, a determination its determiner, a hive
segment its lane, as fields of entries. That the named party in
fact filed the entry is a signature's act, not a derivation's,
exactly as Chapter Two left it for grants (Remark 2.1.7). The
stakes here are the institutional version of Chapter Two's
warning: a provenance failure in the chamber chain does not
merely falsify a history; it manufactures positions,
determinations, and segments under borrowed names, and §4.3's
domain constraints, which read authorship off the record, are
exactly as strong as the record's binding of entries to their
authors. The defense lives in the signature and anchor layer,
and the chapter's figures in §4.4 are stated under it.

**Inherited, OPEN-4: COMMIT_PATH_EXCLUSIVITY, applied to the
chamber.** The folds of this chapter see the entries `C_K`
receipts. A position filed on a path the chamber chain does not
receipt, a determination pronounced in a session and never
entered, are invisible to the docket, not because the folds are
careless but because derivation is over a record (Remark 4.1.5).
Until exclusivity closes for the chamber's inputs, every docket
statement carries the premise that the chamber chain presented
is the chamber chain there is, for the entries the folds consume.
The premise is named, as the earlier chapters named it at the
clauses where they spent it.

**Inherited, OPEN-5: REPLAY_PRESERVATION, applied to the chamber
record.** The derivations assume the chamber record as kept
suffices for them: that no surface's keeping of openings,
positions, or determinations silently omits a field the folds
require, and that carriage into `C_K` (Remark 4.1.5) preserves
what it carries. The general candidate stands open in general.
Exercise-grade folds on the live chamber, including the read
behind §4.4's figures, are evidence toward it at their spans and
depths, and are graded as evidence, not as the theorem.

**Inherited, OPEN-7: the standing of GEN 03.** Sections 4.0, 4.4,
and 4.6 use GEN 03's clauses as stated: no traditional runtime
(the docket and the shared history are folds, never maintained
stores), no sinks (an open matter is a standing state later
transitions read, and no disposition of the Chamber's machinery
is a finished-ness), and interlacing (Remark 4.1.5's carriage is
an interim state under §3 of that generation, not a discharge of
it). GEN 03 stands as a working draft, authority NONE. If the
Sandbox's own process amends its clauses, this chapter's
dependent statements are to be re-derived against the amended
text, as §1.9 already obliges for Chapters One's.

**Inherited, OPEN-9 and OPEN-10, at the Chamber's scale.**
OPEN-9: the chamber chain's own derivations terminate at roots
cited, not derived; who charters the Chamber, and under what
instrument its chain is the chamber chain, is a citation at the
head of the institution's authority, of exactly the kind Remark
2.1.6 prices. OPEN-10: the rating fold reads two records at once,
the work surfaces where exercises stand and the access record
where doors stand, and Proposition 4.5.7's separation is a
statement about their folds' domains; that the two records are
read at mutually consistent points rests on the citations the
rows carry, as Chapter Two recorded the in-system version, an
assumption with an address rather than a theorem.

**Inherited, OPEN-1, OPEN-6, OPEN-8, OPEN-11, OPEN-12, lightly
spent.** OPEN-1 underlies every digest in the chapter, including
the anchor of §4.4. OPEN-6: the verdict space of Definition 4.3.2
and the disposition alphabet it neighbours are taken as the
record gives them; their own derivation stands in the mixed
states Chapter One recorded. OPEN-8: a determination whose
subject is an external commitment inherits the seam entire
(Proposition 2.6.2); the Chamber can determine what the record
shows about the seam and cannot determine the receiving record's
side of it. OPEN-11 and OPEN-12 stand as Chapter Three left them
and are spent only where a matter's subject is a segmented
crossing or a named platform's custody, in which cases the
matter's positions and determinations inherit those predicates
at the subject, not at the Chamber.

**OPEN-13 (new): DETERMINER_SELECTION.** Definition 4.3.3
derives who may not determine: the matter's author, and the
performer of the exercise graded. It does not derive who, among
the eligible parties, does determine. Selection among the
eligible is a fact of the record when it happens, an entry with
a determiner on it, and no fold over `R(M)` predicts or assigns
it. The mathematics is content with this, and says why: the
determination's authority does not rest on the selection
(Proposition 4.3.6), so the construction needs eligibility to be
derivable and needs nothing about selection except that its
outcome be receipted. But a reader should see the boundary
plainly: a chamber in which no eligible party ever takes a
matter up is a chamber whose matters stand open forever,
correctly, and the construction derives their openness without
deriving their settlement's arrival. Promptness is not a fold
value, any more than finished-ness was (Consequence 1.8.1).

**OPEN-14 (new): RATING_BASIS_POPULATION.** Stated in Non-claim
4.5.8. `Rating(λ)` is a defined fold whose live domain, the set
of performance rows in the form Definition 4.5.3 fixes, stands
empty on the live record. The predicate that would close this
item is not mathematical: it is the existence, on the record, of
discharged work receipted as rows at a scale the fold can
honestly consume. Until rows stand, every statement of the form
"lane λ's rating is r" is ungradeable as a derivation and
gradeable only as a claim. The chapter records the predicate so
that the rating architecture is never quoted without its basis,
and so that the work of populating the basis is visible as the
named, claimable remainder it is.

**OPEN-15 (new): HIVE_PRICE_BINDING.** Stated in Remark 4.6.5.
The hive query's cost is a fold over its receipts; its price is
a number no determination on the present record fixes. The
predicate closes when a determination binds the price, at a
stated figure, on a matter where it can be argued and settled
like any other price in this house. Until then the mode's
mechanism stands completely derived and its price stands
completely open, and the chapter regards the conjunction as the
correct state of the subject, not as an unfinished paragraph.

**OPEN-16 (new): CONVERSION_GENERALITY.** Definition 4.3.8 makes
completeness a per-determination property, checkable by folding
that determination's stated consequences against the work
surfaces. The general claim, that the standing determinations of
a named chamber are complete, or complete above some fraction,
is a fold over all of them and over surfaces outside `C_K`, and
it stands as exercise-grade evidence wherever it has been
computed and as uncomputed where it has not. This chapter
computes no instance of it for the live chamber and claims none.
A chamber that determined beautifully and converted nothing
would satisfy every definition in §§4.0 to 4.4 while failing the
purpose those definitions serve, and the predicate is recorded
so that the failure, if it ever stands, stands as a named state
of the record with the unconverted consequences as its addresses,
rather than as an impression a visitor forms.

**OPEN-21 (new): EOS_DERIVED_ANSWER_DEPLOYMENT.** Stated in
Non-claim 4.4.5. Whether the deployed speaking surface answers
from the docket in the form of Definition 4.4.3 is checkable per
answer under Proposition 4.4.4 — fold the docket, locate the
cited entries, compare the grades — and stands per answer, not
in general. The predicate closes answer by answer, on evidence,
or it does not close. Minted in this chapter's census by
amendment generation 01; it stands in the set's register at
§5.6 in numeric order, and the register's count is twenty-one.

---

## Notation index (additions to Chapters One to Three's)

- `C_K`, `Step_K`: the chamber chain and its named step rule
  (Definition 4.0.1).
- `M`, `R(M)`: a matter and its record, the subsequence of `C_K`
  citing it (Definition 4.0.2).
- Position: an entry carrying matter, author, content, evidence
  pointers, and bounds (Definition 4.1.1).
- `state(M)`: OPEN, or DETERMINED(v, q) under the governing
  determination (Definition 4.2.1).
- `Det(R(M), q)`: the determination function, defined only
  outside the two bars (Definition 4.3.3).
- Verdict forms: STANDS, DOES_NOT_STAND, NOT_ADMITTED,
  NOT_DETERMINABLE(missing), BOUNDED(v', bounds) (Definition
  4.3.2).
- Conversion, complete determination, unconverted consequence
  (Definition 4.3.8).
- `docket(C_K, k)`: the fold of the chamber chain into matter
  states at a point (Definition 4.4.1).
- Derived answer: claims graded Determined, Position, or Open by
  their cited source in the docket fold (Definition 4.4.3).
- `λ = (provider, model, mode)`: a lane (Definition 4.5.1);
  VERIFIED-FOR-PAIRING and UNVERIFIED-FOR-PAIRING, its
  verification statuses.
- `L = { 1, 3, 5, 10, 25 }`: the reading-depth ladder (Definition
  4.5.2).
- Performance row: a receipted exercise record in the rating
  fold's form (Definition 4.5.3).
- `Rating(λ)`: the rating tuple, folded from performance rows
  (Definition 4.5.4). `Sig(λ)`: the signal state, folded from the
  access record (Definition 4.5.6).
- Projection vs resident record: a fold over sources, with no
  genesis of its own, vs a chain standing in a custody
  (Definition 4.6.1).
- `H(Λ)`: the shared receipted history of a lane set, a
  projection folded at query time (Definition 4.6.2).
- Segment, `ABSENT(λ)`, `Recomb`, `rule_q`: a hive query's
  per-lane receipted derivations, its named absent segments, its
  recombination, and its named recombination rule (Definition
  4.6.3).
- OPEN-13 to OPEN-16, and OPEN-21: this chapter's named open
  predicates (§4.7), continuing the census of Chapters One to
  Three.

Chapter One derived the receipt, Chapter Two the standing,
Chapter Three the crossing, and each left the settled acts
standing in a pile that could not yet say what it knew. This
chapter derived the knowing: a question given an address it
cannot evaporate from; evidence that arrives attributed and
stands unedited through its own cures; a determination that
settles at the grade the record supports, under two bars that
enforce themselves in every reader's fold, binding the fleet by
being read and incomplete until it has minted the work it
implies; a docket that is a fold and a voice that answers from
the fold at the grade of its sources; knowers who are pairings,
read at rungs, rated by a fold over their own receipts whose live
basis this chapter declines to pretend is populated, their broken
doors folded as doors and never as character; and a shared memory
that exists only as a projection at query time, whose presence
and whose absences are equally provable from the query's own
receipts, at a cost that is derivable and a price that is honestly
not yet bound. What the chapter could not derive is printed where
it stands: who among the eligible takes a matter up, the
population of the rating basis, the binding of the Hive's price,
and the generality of conversion. All of this machinery, however,
receipts, standing, crossings, and now the Chamber itself, is
being derived in a particular hour and for a particular reason:
the parties who cross, grant, file, and determine are becoming
Super Intelligence, and the layer they will run on will stand
bound by governance or unbound. Which of the two conditions
endures, what endurance itself is as a derivation, and what a
person keeps under each, is the subject the reader set's Book
Five takes up, and Chapter Five derives.

---

*(Mathematical Set, Chapter Four, amendment generation 01.)*

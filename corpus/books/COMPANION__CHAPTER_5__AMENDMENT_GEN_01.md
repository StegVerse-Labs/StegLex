# STATE TRANSITIONS COMPANION
## The Formal Treatment in Logic and Mathematics
### Chapter 5: OP ID (Ownership Proof — Independently Derivable) — A Companion to 'Boundaries of Ownership'
### Amendment generation 01, 2026-12-19: the pre-review draft as amended by the author lane answering the four-lane review in chamber matter THE-BOOK-SET-REVIEW-001. Every change is logged in this generation's CHANGE_LOG.md. This generation does not determine the matter.


## The mathematics beneath Book Five of the reader set

Draft 01. Written under the production form of 2026-12-18: the set is
drafted complete first and deliberated afterward.

This chapter is the mathematical text that Book Five, *Boundaries
of Ownership*, extends for any reader. It is the final chapter of the
parallel set, and its work is composition. Chapter One derived the
receipt: the entry, the chain, the fold, the pair, replay, and the
determination in its minimum geometry. Chapter Two derived
standing: authority as a record, standing as a function of that
record, revocation as interval closure, and the derivation placed
inside the commitment's ancestry. Chapter Three derived the
crossing: three parties binding, the disposition function, payment
bound to the destination act, the table that holds evidence and
never the thing, and budgets that end by subtraction. Chapter Four
derived the Chamber: the matter, the position, the determination
at institutional size, the docket as a fold, the rating, and the
Hive. Each chapter built its object out of the objects before it
and stopped at named edges. This chapter states the composed
object whole: the bound layer as one construction; endurance as a
derived property of that construction, with the absence test as
its operational form; ingress and governance as properties of the
construction rather than policies laid on it; the structure
principle as a conformance criterion a surface can be graded
against mechanically; interlacing as the propagation condition
between chains, with the settlement of two observers on their
identical overlap derived from Chapter One's pair; what a person
keeps, stated as the earlier chapters' custody and derivation
results composed; and the open tail, in which the set's complete
census of open predicates is gathered into one closing register.

The parametrization of the earlier chapters is inherited whole,
and this chapter's register (§5.6) lists every inherited open
predicate with the chapters that spend it. Every result is
relative to a named step rule `Step` (OPEN-3), to the records as
presented (OPEN-2, OPEN-4), and to the sufficiency of the records
as kept (OPEN-5). The clauses of the language spec's GEN 03 are
used exactly as stated there: no traditional runtime (execution
is the accumulation of dispositions at crossings; state is the
fold of receipts), the disposition alphabet has no sinks, and
interlacing is the propagation condition of the language. GEN 03
stands as a working draft with authority NONE (OPEN-7), and where
this chapter's results rest on its clauses, the dependence is
stated. The transition under discussion throughout is the change
Book Five names: the parties who cross, grant, file, and
determine are becoming Super Intelligence, actors whose capability
may exceed a person's ability to follow every step while the steps
are taken. The mathematics does not grade that change. It states
what a layer under such actors must be, as a construction, for
their acts to arrive with evidence, authority, limits, and owners,
and it states the grade at which each part of that claim stands.

Notation is Chapters One to Four's, carried forward unchanged:
`canon`, `sha256`, the strip rule, `S` and `T`,
`tau = (aspect, from, to, cost, body)`, `Step`, the disposition
alphabet `D`, entries `e` with `hash(e)`, chains
`C = (e_0, ..., e_n)` with `head(C)`, the fold `state(C, Step)`
with intermediate states `sigma_k`, the verdict tuple of Rule
1.6.5, the pair and its counterpart projection `pi`, grants `g`,
the authority chain `C_A`, `Stand(g, tau, k)` with its three
verdicts, the effective interval `I(g)`, an act's append point
`k_0` and commitment boundary point `k_b`, the ancestry of an
entry (Definition 2.5.1), presentations `p`, the disposition
function `Disp`, segments and completion receipts, the table of
Definition 3.3.1, manifests with `spent` and `rem`, the chamber
chain `C_K` with its step rule `Step_K`, matters `M` with records
`R(M)` and states `state(M)`, the determination function `Det`
under its two bars, the docket fold, lanes
`lambda = (provider, model, mode)`, the ladder
`L = { 1, 3, 5, 10, 25 }`, performance rows, `Rating(lambda)`,
`Sig(lambda)`, projections as distinct from resident records, the
shared receipted history `H(Lambda)`, hive segments with
`ABSENT(lambda)` and recombination `Recomb` under `rule_q`, and
the open predicates OPEN-1 to OPEN-16 as numbered in §§1.9, 2.8,
3.6, and 4.7, and OPEN-21, minted at §4.7 by amendment. New notation is introduced only where this chapter's
objects require it and is collected in the notation index.

---

## 5.0 The bound layer as one object

The first four chapters can be read as four separate machines.
They are not. They are four views of one object, and this section
states the object.

**Definition 5.0.1 (layer).** A **layer** is a tuple

```
Lyr = (Chains, C_A, C_K, Step, Disp, Table, Fold)
```

where `Chains` is a set of chains in Chapter One's sense, among
them act chains on which crossings stand as pairs; `C_A` is an
authority chain in Chapter Two's sense, standing among `Chains`;
`C_K` is a chamber chain in Chapter Four's sense, standing among
`Chains`; `Step` is the named step rule (or the named family of
step rules, one per chain kind, each named) under which the
chains fold; `Disp` is the disposition function of Definition
3.1.1, evaluating presentations against `C_A` and the act chains
under `Step`; `Table` is the custody construction of Definition
3.3.1, the restriction on entry bodies under which evidence is
kept and the thing itself is never held; and `Fold` is Chapter
One's fold, the single operation by which every state the layer
asserts, act states, authority states, matter states, docket,
ratings, balances, and remainders, is derived from the chains.
A layer in this sense is not a program, a company, or a
deployment. It is the arrangement by which one actor's output
becomes another actor's input under governance: the ground on
which machine action becomes social action, stated as a tuple of
constructions whose components the earlier chapters derived
separately.

**Definition 5.0.2 (bound, unbound).** A layer is **bound** when
every consequential transition on its chains satisfies the
composition of the earlier chapters' conditions:

1. **Receipted.** The transition stands as an entry, and where it
   is a crossing, as a pair (Definitions 1.2.1, 3.1.4): the act
   and its evidence as one object.
2. **Standing-derived.** Where the transition commits, its
   commitment's ancestry contains a standing derivation at its
   boundary point returning STANDS (Definitions 2.1.2, 2.5.2):
   causal standing, not inheritance and not a badge.
3. **Dispositioned once.** Exactly one disposition entry answers
   the transition's append entry, with the value in `D` the
   evaluation returns (Proposition 3.1.5), and execution is that
   disposition with its destination act receipted (Definition
   3.0.2).
4. **Payment-bound.** Where payment attaches, its release's
   ancestry contains the destination act's completion receipt
   (Definition 3.2.3).
5. **Custody-separated.** The records the layer keeps about
   things of value satisfy the table restriction (Definition
   3.3.1): hashes, references, and states, and never the thing.
6. **Chamber-answerable.** The questions the layer's acts raise,
   what stands settled, what stands in dispute, and what has
   never been settled, are folds over `C_K` (Definitions 4.2.1,
   4.4.1), and the layer's speaking surfaces answer from those
   folds at the grades of Definition 4.4.3.

A layer is **unbound** to the extent that any of the six fails:
capability crossing on an interface's permission alone is the
failure of conditions 2 and 3; a memory held as a platform's
private store, graded by the platform, is the failure of
conditions 1 and 6; authority carried as a token or a story is
the failure of condition 2; payment detached from delivery is
the failure of condition 4; custody of the thing by the keeper
of its evidence is the failure of condition 5. Bound and unbound
are therefore not labels for systems taken whole. They are
predicates over transitions, graded per crossing, and a layer's
standing under Definition 5.0.2 is the fold of those grades over
its record: which crossings satisfied the composition, and which
did not, each failure at an address. Book Five's sentence, that
the layer will exist bound or unbound, is in this notation the
statement that some tuple answering to Definition 5.0.1 will
stand under the actors regardless; the open variable is the
fold of Definition 5.0.2's grades over the record that tuple
accumulates. That the bound fold prevails at scale is not a
theorem of this chapter. It is recorded as OPEN-17 in §5.6.

**Proposition 5.0.3 (the six conditions are independent).** No
five of Definition 5.0.2's conditions imply the sixth.

*Proof (by countermodels, one per condition).* For each
condition, a construction satisfying the other five and failing
it: (1) a layer that derives standing, dispositions, payment,
custody, and chamber answers over transitions it records only in
a mutable log fails receiptedness while the rest stand, and its
failure is exactly Remark 1.2.5's wholesale rewrite made routine.
(2) A layer that receipts everything, dispositions once, binds
payment, separates custody, and answers from a chamber, but
admits a commitment on the proposer's asserted authority, fails
standing-derivation: the badge of Book Two in a fully receipted
dress, graded as a claim by Corollary 2.1.5. (3) A layer that
answers a crossing twice, or not at all while treating it as
executed, fails single disposition, and Proposition 3.1.5's
count check is the detector. (4) A layer that releases payment
on presentation rather than on the completion receipt fails
payment binding, and Proposition 3.2.4's clause (2) states what
its record then cannot show. (5) A layer whose table carries the
package fails custody separation, and Proposition 3.3.3's proof
fails with it: the keeper can be made to hand over what it
holds. (6) A layer whose settled and open questions are kept in
an operator's memory fails chamber-answerability, and Corollary
4.2.3's guarantee, that an open matter cannot evaporate, is the
first casualty. Each countermodel is a layer by Definition
5.0.1. Hence the composition is a conjunction of independent
conditions, and no subset of the machinery substitutes for the
rest. ∎

**Remark 5.0.4 (governance by passage, not assimilation).** Nothing
in Definition 5.0.2 requires a participating framework to become
the layer, copy its architecture, or surrender its design. A
framework passes a crossing through the governed mechanism in its
own terms and receives the disposition back: what the mechanism
takes is responsibility for the crossing's evidence, under
conditions 1 to 4, and what it never takes is custody of the
framework, under condition 5 applied to the framework itself as
the package. In the mathematics this is the statement that the
conditions quantify over transitions, not over participants'
internal constructions. A participant's interior may be built in
any form whatever; the layer's conditions bind at the crossing,
where the participant's output becomes another's input. A bound
layer that required conversion would be a seventh condition,
assimilation, and Proposition 5.0.3's method shows it is not
implied by the six and not needed for any of them. The gate is a
place any path may use. It is not a mold every path must be
poured into.

**Remark 5.0.5 (the builder graded by its own definition).** The
build this set describes is one instance of Definition 5.0.1,
and Definition 5.0.2 grades its transitions like any other's.
Book Five states the instance's standing in prose and this
chapter keeps the grades separate, as Remark 2.4.4 kept the
examination's: its speaking surface stands close to releasable
and is not a release; its demonstration stands born and
observe-only, with no enforcement until its gates stand; its
live ratings basis stands empty (Non-claim 4.5.8); its Hive
price stands unbound (Remark 4.6.5). None of those is a defect
in Definition 5.0.2. Each is a fold value over the instance's
record, stated at its grade, and a text that upgraded any of
them in the stating would fail condition 6 against its own
record: the chamber answer would not match the docket fold.

---

## 5.1 Endurance as a derived property

Book Five's second section refuses descriptions in favor of
imperatives, on the ground that descriptions age at the speed of
the world they describe. This section derives the property the
imperatives protect.

**Definition 5.1.1 (replacement).** A **replacement** is a change
to the layer's material that leaves its records standing: a new
implementation of the fold, a new chain format carrying the same
entries, a new operator, a new host, the retirement of the
system that authored a chain. A replacement is specified by what
it preserves, and the only preservation this chapter recognizes
is preservation of the record: the chains, byte for byte or in a
form from which the canonical bytes are recomputable, together
with the named rules under which they fold. A change that does
not preserve the record is not a replacement of the layer. It is
a new layer with a borrowed name, and its claims about the old
layer's history are claims in Corollary 1.3.3's sense.

**Definition 5.1.2 (endurance).** A record **endures** across a
replacement when every state derivable from the record before
the replacement is derivable from the record after it, by a
reader who holds nothing the replacement removed: for every
chain `C` in the record and every named rule, `state(C, Step)`
computed after equals `state(C, Step)` computed before, and
every verdict tuple standing on the record re-derives to the
same outcome, span, depth, rule, and terminal anchor (Rule
1.6.5). A layer endures exactly where its records endure, chain
by chain; endurance is a predicate over records and
replacements, not a compliment paid to systems.

**Proposition 5.1.3 (the fold is the endurance).** Let a record
satisfy the constructions of Chapters One to Four: entries under
the strip rule, heads binding whole chains, states as folds,
standing and dispositions as derivations over records, states of
matters as folds over the chamber chain. Then the record
endures across any replacement (Definition 5.1.1), including the
replacement that removes the record's author from operation
entirely.

*Proof.* Every state the layer asserts is, by the cited
constructions, a function of a chain and a named rule
(Propositions 1.3.2, 2.1.4, 3.1.3, 4.2.2). A function's value
depends on its inputs. The inputs are the record and the rule,
both preserved by a replacement as Definition 5.1.1 defines it,
and neither input includes the author's continued operation, the
author's internal stores, or any standing process: GEN 03 §1 is
the clause that excludes the last of these from the definition
of execution, and Corollary 1.3.3 grades any state held
elsewhere as a claim until folded. Hence a reader holding the
preserved record and the named rule recomputes every state and
every verdict, and the recomputation is the endurance, performed
rather than asserted. The author's absence enters the proof
nowhere, because the author was never an input. ∎

**Definition 5.1.4 (the absence test).** The **absence test** is
the operational form of Proposition 5.1.3: with the record's
author verifiably not operating, a reader who is not the author
folds the record and compares the derived states and verdicts
against the record's standing claims. The test passes at the
span and depth actually folded (Rule 1.6.5), and at no greater
claim: a head-depth absence test establishes that the heads
match in the author's absence, and nothing about the entries
below them. The test is the strongest exercise-grade evidence
toward endurance a named record can carry, because it performs
the replacement Definition 5.1.1 describes in its hardest case,
the author's removal, rather than arguing from the
construction's shape. It is evidence, graded as exercise
evidence under OPEN-5 wherever it is run, and the general claim,
that every record kept under these constructions endures across
every replacement, is the theorem of Proposition 5.1.3 relative
to its hypotheses, of which the record's preservation is the one
the test cannot itself supply: a record destroyed with its
author endures nowhere, and the construction's defense against
that case is not the fold but the pair (Definition 1.5.1), two
custodies holding the derivation's inputs, so that no single
removal removes the record. Endurance, stated completely, is
therefore a conjunction: the fold makes the record sufficient,
and the pairing makes the record survive. Either half alone is
a story about endurance. Together they are a derivation of it,
conditional on OPEN-1 and OPEN-2 exactly as §§1.5 and 1.9 left
them.

**Remark 5.1.5 (the imperatives, read as hypotheses).** Book
Five's eight imperatives of endurance are, in this chapter's
terms, the hypotheses under which Proposition 5.1.3's proof goes
through, stated as obligations because a builder meets them by
acts, not by theorems. Hold imperatives, not descriptions: the
rule named in a verdict must name the obligation, or a
replacement of the mechanism silently changes the rule and the
fold after is a fold under a different `Step`, which is OPEN-3
spent at the scale of years. Be born by the act that needs you:
a standing interpreter between proposal and disposition would be
an unreceipted input to every state, and Proposition 5.1.3's
proof, which enumerates the inputs, would fail at that line.
Recognize by relative change: §5.3 derives this as the query
form of the fold. Assert into existing paths: Remark 5.0.4.
Stand by evidence, never by comprehension: the reader of
Definition 5.1.2 holds the record and the rule, and nothing in
the definition asks the reader to comprehend the acts the record
receipts, only to recompute their folds; this is what makes
endurance possible under Super Intelligence, whose acts a human
reader may be unable to follow and fully able to check. Rank
nothing: the fold accumulates every disposition at its recorded
value (Definition 3.4.2 counts each outcome's cost), and a fold
that discounted the checking outcomes would derive a different
state from the same record, which is a second rule wearing the
first rule's name. Exclude only malicious intent: an exclusion
that erased the excluded party's receipts would alter the
record, and Proposition 1.2.4 detects alteration at its address;
the construction can refuse a crossing and cannot falsify the
history that led to the refusal, which is why the imperative's
narrowness is a property of the record and not a generosity of
the operator. Build quality of life into the structure: exit,
decline, attribution, and recourse are §5.5's derivations, and a
layer in which they were favors rather than folds would fail
Proposition 5.1.3 for the persons concerned, whose states would
depend on the operator's continued goodwill, an input the proof
excludes. The eight are one proof read eight ways.

---

## 5.2 Ingress unconditional, governance after input

Book Five locates a system's theory of power at its door. This
section states the door as mathematics: two functions with
different domains, and the theorem that their separation is a
property of the construction.

**Definition 5.2.1 (ingress).** **Ingress** is the function

```
Ing : Input -> Entry
```

which, presented with an input, a question, a position, a
proposed crossing, a claim, appends it to the appropriate chain
as an entry: receipted as received, attributed to its presenter
as a field of the entry, standing in the record from that index.
`Ing` is **total**: it is defined on every input. There is no
predicate on inputs under which `Ing` is undefined, no prior
standing a presenter must hold, no format approval the input
must pass before it may stand. Totality is the definition of
unconditional ingress, and it is a property of the function's
type, checkable by inspection of the construction: a door with a
predicate on it is a different function, `Ing` restricted to a
domain, and the restriction is visible in its statement wherever
it exists.

**Definition 5.2.2 (the governed steps).** Governance binds four
transitions, each defined in the earlier chapters, each a partial
function or a derivation with named failure values, and each
operating on entries that already stand:

1. **Claim.** An entry's assertion that something should be
   taken up is receipted as filed and settles nothing by arrival
   (Proposition 4.1.2, of which the claim is the general case).
2. **Admission.** The transition by which a claim, a participant,
   or a piece of work enters a state where the layer's rules act
   on it. Admission may return a refusal, and the refusal is a
   disposition with its predicate named (Definition 3.1.2), standing
   beside the arrival it refuses: admission never reaches back
   and removes the input, because removal is alteration, and
   Proposition 1.2.4 prices it.
3. **Execution.** The crossing of Chapter Three: presentation,
   standing derived at the boundary, one disposition, the
   disposition constitutive (Definitions 3.0.2, 3.1.1).
4. **Release.** The transition by which a package, a payment, a
   record, or a participant leaves a state in which the layer's
   rules held it, following the destination act and the governing
   disposition (Definition 3.2.3), and receipted like any other
   transition.

**Proposition 5.2.3 (the separation is structural).** In a layer
satisfying Definition 5.0.2, no governed step's failure can
prevent an input from standing in the record, and no input's
standing in the record can compel any governed step's outcome.

*Proof.* The first clause is Definition 5.2.1's totality: `Ing`
has no hypothesis on its input, so no derivation downstream of
ingress, admission's refusal, a standing derivation's FALLEN, a
disposition of DENY, is among its preconditions. The second
clause is the governed steps' definitions: admission, execution,
and release are functions of the record and the named rules
(Propositions 2.1.4, 3.1.3, 4.2.2), and an entry's presence in
the record is one input among the record's entries, carrying no
weight beyond what the rules assign it; Proposition 4.1.2 is the
institutional case, that arrival changes the position set and
nothing else. The two clauses together are the separation: the
door is not where the power is, because the door's function is
total and the power's functions are partial, and neither can
impersonate the other inside the construction. A system in
which input requires standing has composed the two functions,
`Ing` after `Stand`, and the composition is visible in its
type: the party whose standing is in question then cannot file
the challenge that would test it, because the challenge is an
input and the input is gated by the derivation the challenge
disputes. The defect is not a policy choice the system made. It
is a circularity in its function composition, locatable in its
statement. ∎

**Remark 5.2.4 (receiving is not obeying).** Totality of `Ing`
admits noise, abuse, and malformed demands into the record, and
the construction's answer is Definition 5.2.2's: a poisoned
input is receipted as received and dispositioned as inadmissible;
a fraudulent claim is preserved as evidence of the attempt and
refused at admission; an attempt is an entry, and entries are
what determinations are made from. The record becomes more
complete as attempts accumulate, and governance becomes more
examinable, because the refusals stand beside the arrivals they
refused. The dangerous configuration is the opposite one: a door
that prevents attempts from becoming evidence has destroyed the
record by which its own judgments could be reviewed, and its
cleanliness is a claim in Corollary 1.3.3's sense, a surface with
nothing to fold. OPEN-4 is spent here in its ingress form: the
folds of the governed steps see the inputs `Ing` receipts, and
an input channel that bypasses `Ing` is invisible to them, not
because the derivations are careless but because derivation is
over a record, as Remark 4.1.5 already recorded for the
Chamber's filings.

---

## 5.3 The structure principle as a conformance criterion

Book Five's fourth section grades surfaces by their shape. This
section makes the grading a predicate with a procedure, so that
conformance is a derivation a grader performs, not an impression
a visitor forms.

**Definition 5.3.1 (surface).** A **surface** is any component
that answers questions about the layer's state: a page, an
endpoint, an assistant, a dashboard, a lane's report. A surface
has a **source**: the record or records its answers derive from,
or would derive from if it derived. Surfaces are graded against
Definition 5.3.2 as constructions, by their answers' provenance,
not by their intentions.

**Definition 5.3.2 (conformance).** A surface is **conformant**
when all five of the following hold, each a property of the
surface's construction, each checkable by the procedure of
Proposition 5.3.3:

1. **State-transition based.** Every state the surface reports
   is a state of a chain's fold: there exist a named chain `C`
   and a named rule `Step` with reported state equal to
   `state(C, Step)` at a named point, or a named projection of
   such folds in the sense of Definition 4.6.1.
2. **Readable at query time.** The reported state is derived
   when the question is asked, from the record standing at that
   moment: the derivation's inputs are the chain as it stands at
   the query, so an entry appended a moment before the query is
   in the fold the answer reports.
3. **Relative change.** The surface can report the delta between
   two points: for points `k1 < k2`, the difference between
   `state` at `k1` and `state` at `k2`, computed as the fold over
   the segment between them standing on the close at `k1`
   (Definition 1.6.4), naming what opened, what closed, what
   crossed, and what was absent in the interval, each as entries
   with addresses.
4. **Heartbeat observation only.** The surface's internal clock,
   its heartbeat, enters no derivation: no reported state is a
   function of the heartbeat's readings, no transition is
   triggered by a heartbeat's firing, and the heartbeat's whole
   office is to keep the delta between folds readable, noting
   that time has passed and that no transition has occurred,
   where that is the fold's output.
5. **No wall-clock polling.** No standing process maintains the
   surface's reported state by periodic fetching: there is no
   schedule on which the surface refreshes a stored copy, and no
   stored copy whose staleness the surface's timestamps could
   disguise.

**Proposition 5.3.3 (conformance is mechanically gradeable).**
Each clause of Definition 5.3.2 admits a check performable from
the surface's answers and the record, without access to the
surface's interior beyond what it exposes:

*Proof (procedure, clause by clause).* (1) Ask the surface for a
state and for its source: the named chain, rule, and point. Fold
the named chain under the named rule to the named point and
compare, as canonical objects. Equality is the pass; anything
else, including a refusal to name the source, is the failure,
and the first divergence between the reported state and the
fold has an address by Proposition 1.5.3 applied to the two
derivations. (2) Append a test entry to the source chain, or
identify the most recent entry the chain has received from
another party, and query immediately: a conformant surface's
answer folds the entry in; a surface answering from a copy
prepared earlier returns the prior state, and the discrepancy
between its answer and the fold at the query's moment is the
measurement of its staleness, in entries. (3) Name two points
and ask for the delta: the conformant answer is the segment
fold, checkable by folding the segment; an answer that can
report only whole states, or that reports a delta disagreeing
with the segment fold, fails at the first disagreeing entry.
(4) Examine the surface's transitions across an interval in
which the record received no entries: a conformant surface's
reported state is unchanged, because the fold is unchanged; a
transition appearing in the interval was triggered by something
other than the record, and the heartbeat is the only candidate
the clause admits to the examination. The check is the
contrapositive of Proposition 1.3.2: state is a function of the
record, so state change without record change is a derivation
from another input, and the input is findable. (5) The polling
check is clause (2) read over time: a surface whose answers lag
the record by a quantity that resets on a period is maintaining
a copy on a schedule, and the period is measurable from the lag's
behavior across test entries appended at varied moments. A
surface passing (2) at arbitrary moments has no schedule left
to hide. In every clause the grading is a fold, a comparison,
and an address for any disagreement: the same three operations
as every other derivation in this set, which is the point. A
surface is not graded by a different kind of act than the acts
it reports. ∎

**Corollary 5.3.4 (a nonconformant surface's answers are
claims).** Let a surface fail any clause of Definition 5.3.2.
Then its reported states grade as claims in Corollary 1.3.3's
sense: they may be true, and they are not derived, and a reader
who needs the state folds the record themselves. The failure is
located by Proposition 5.3.3's procedure at a clause and, where
the failure is a wrong state, at an entry. Nonconformance is
therefore a named state of a surface with a cure path, a rebuild
of the surface against the five clauses, and never a verdict on
the record the surface misreports: the record stands as it
stands, and the surface's failure to read it is the surface's.

**Remark 5.3.5 (the heartbeat, and silence).** Clause 4 is the
clause most often misread as permission for a quiet polling, and
GEN 03 §2 supplies the reading this chapter uses: quiescence is
derived relative to a named horizon and vicinity (Consequence
1.8.2), never declared by a process. The heartbeat notes the
passage of time inside the surface's own ordering. It cannot
manufacture a transition out of that passage, and silence in the
record remains a state to be read, with absences named as
absences (Definition 1.5.2, `ABSENT(lambda)` of Definition
4.6.3), not an alarm that periodically shakes the surface into
performing awareness. A surface that wakes on a schedule to
discover whether anything has happened has placed a process
where the fold belongs, and clause 5 names it.

**Remark 5.3.6 (the person is not the transport).** One
consequence of Definition 5.3.2 deserves its own remark because
Book Five states it as a structural protection. A person is one
chain among the chains: capable of purposes and determinations
only that person can make, and capable of being slow,
unavailable, or mistaken. A conformant surface reads the record
at query time (clause 2), so no chain's state waits on the
person's attention to become readable, and no other chain's work
routes through the person as its carrier. Where a surface does
require a person's carriage to be read by another chain, GEN 03
§3 grades it: not yet interlaced, carriage a named interim
state, never a discharge. The person's own acts enter the record
when they occur, by the same `Ing` as every other party's
(Definition 5.2.1), and the person's absence is an absence in the
record, named and folded, not a stoppage in the machinery. The
structure protects the work from the person's absence without
excluding the person from the work, and Proposition 5.3.3's
procedure can check a surface for exactly this: append nothing,
ask the person nothing, and see whether the surface still
answers from the fold.

---

## 5.4 Interlacing: propagation between chains

GEN 03 §3 names interlacing the propagation condition of the
language. This section states it as a relation between chains,
derives its cost property, and derives the settlement of two
observers on their overlap from Chapter One's pair construction,
which is where the set has kept its two-custody results from the
beginning.

**Definition 5.4.1 (interlacing).** Two chains `C^1` and `C^2`
**interlace** where each exposes its crossings in the language's
own form, proposal, disposition, receipt, such that the other
can fold those crossings directly: entries of `C^1` are
admissible inputs to derivations over `C^2`, cited by digest and
folded under named rules, with no translator and no carrier
between the chains. Interlacing is a property of a pair of
chains at a span: it holds where the exposure holds, and a span
in which one chain's crossings reach the other only through an
interpreter, a seat, a session, or a person's hand is a span in
which the chains do not interlace, whatever their internal
forms. Carriage across such a span is a named interim state
(Remark 4.1.5), receipted as carriage, and never a discharge of
this definition.

**Proposition 5.4.2 (propagation costs the crossing, or the
crossing plus the translation).** Let a consequence on `C^1` be
a candidate transition on `C^2`. Where the chains interlace at
the span, the cost of propagation is the cost of the crossing on
`C^2` that takes the consequence up, priced as §3.4 prices
crossings. Where the chains meet only through an interpreter,
the cost is that crossing's cost plus the interpreter's work:
the translation of the consequence into a form `C^2` can fold,
receipted or not. The difference between the two costs — write
it `Δ`, the excess of the interpreted propagation's recorded
cost over the interlaced one's — is exactly the density spent on
translation instead of on transitions, *as recorded*: `Δ` is a
recorded-manifest excess, a difference of two manifest sums
(Definition 3.4.2) over the propagation's entries, the
interpreter's entries standing in the second manifest and absent
from the first. It is not a measure of total work, and the
proposition does not spend it as one.

*Proof.* The manifests differ by exactly the interpreter's
entries: in the interlaced case the consequence crosses once;
in the interpreted case it crosses and is translated, and the
translation is work with a cost, recorded where it is receipted
and unrecorded where it is not. Where the translation is
unreceipted, `Δ` understates the true excess by exactly the
unrecorded work, and the understatement is itself a finding
under OPEN-4: propagation through an unreceipted carrier spends
density the record cannot price. Under incomplete coverage the
derivation therefore returns the recorded subtotal and an
unknown total, and the text keeps the three evidence states
distinct: a component *missing* from the manifest, a component
*measured at zero*, and a component *measured positive* are
three different findings, and only the second is a zero. The proposition is an
accounting identity over the two manifests, and its content is
the identity's direction: translation never appears in the
interlaced manifest, so every interpreted propagation costs
strictly more of the one resource, receipted attention, that
the layer spends on everything. ∎

**Definition 5.4.3 (observers, overlap).** An **observer** is any
reader performing derivations over chains: a person, a lane, a
surface, a stranger. Two observers' **overlap** is the set of
chains, spans, and named rules both derive over: the records
they hold in common, at the points each holds them. The overlap
is a set of inputs, and like every input set in this set, it is
nameable: the chains by their heads at the points held, the
rules by their identifiers.

**Theorem 5.4.4 (two observers settle on their identical
overlap).** Let two observers derive over an identical overlap:
the same chains, the same spans, the same named rules, the same
depths. Then every derivation either performs over the overlap
returns the same result for both: the same fold states, the
same standing verdicts, the same dispositions recomputed, the
same matter states, and the same replay outcomes. Where the
observers' derivations disagree, the overlap was not identical,
and the first point of non-identity has an address.

*Proof.* Each derivation named is a function of its record and
its named rule: the fold by Proposition 1.3.2, standing by
Proposition 2.1.4, the disposition by Proposition 3.1.3, the
matter state by Proposition 4.2.2, replay by Theorem 1.6.2's
construction. A function applied to identical inputs returns
identical outputs. The contrapositive is the settlement
mechanism: if two observers' results differ, some input
differed, a chain's span, a rule, a depth, and the difference
between the two input sets is decidable by comparing them entry
by entry, with the first divergence located by Proposition
1.5.3, Chapter One's pair result, applied to the observers'
records as counterpart chains under the projection of Definition
1.5.1. The observers therefore do not settle by authority, by
seniority, or by negotiation. They settle by exhibiting the
overlap, folding it, and, where they still differ, walking to
the first index at which their inputs part. Settlement is a
derivation with an address for its failures, which is the only
kind of settlement this set has ever defined. ∎

**Corollary 5.4.5 (interlacing is what makes the overlap
large).** Theorem 5.4.4 settles observers on whatever overlap
they have. Interlacing (Definition 5.4.1) is the condition under
which the overlap grows without a carrier: each chain's
crossings, exposed in the language's form, enter the other
chain's derivations directly, so the set of records both can
fold is the union of their exposures rather than the
intersection of what a carrier has moved. Where chains do not
interlace, the overlap is exactly what carriage has carried,
and Theorem 5.4.4 still holds on it, at its smaller size, with
the uncarried remainder standing as the named gap. The
scale invariance of the construction is this corollary read at
every level: the same fold, the same pair, the same first
divergence, whether the two observers are two entries' keepers
or two systems with a billion crossings each, because the
results quantify over records and rules and nowhere over the
records' size except in the cost of folding them, which §3.4
prices. A boundary of resolution appears only where a system's
capacity to fold runs out, and that boundary is empirical, found
by attempts, receipted where found, and identical in kind at
every scale: the fold that cannot be performed returns its
failure at an address, and does not return a different state.

**Remark 5.4.6 (coverage stands open).** Definition 5.4.1 is a
condition, and conditions have coverage questions. That the
ecosystem's chains, let alone the world's, interlace at every
span is not derived here and is not the record's state: Diathesis
is not everywhere, surfaces stand at named interim carriage, and
the conversion of legacy surfaces into the language's form is
work in progress. The predicate is recorded as OPEN-19 in §5.6.
Theorem 5.4.4 is deliberately stated so that partial coverage
costs it nothing: it settles observers on the overlap they have,
names the gap where they have none, and never borrows the
interlaced future to grade the carried present.

---

## 5.5 What a person keeps

Book Five's fifth section enumerates five keeps. This section
states each as a composition of results already proved, so that
the person's position in the layer is a theorem's corollary and
not a promise the layer makes.

**Setup 5.5.0.** Let `u` be a person participating in a bound
layer (Definition 5.0.2). The person's crossings stand as pairs
(Definition 1.5.1), one custody the person's, one the
counterparty's or the layer's. The person's grants stand in
`C_A`. The person's work, where it is used by others, stands in
usage receipts naming it. The person's state is, by Definition
5.0.1, a fold. The five keeps are five statements about those
objects.

**Keep 1 (the record).** The person's side of every pair
concerning them is sufficient to re-derive the person's entire
state under any roof: `state` over the person's chains, folded
from the person's copies, equals the fold over the layer's
copies on the counterpart projection, wherever the pairs agree,
and where they diverge the divergence has an address
(Proposition 1.5.3). Exit is therefore not a withdrawal. Under
condition 5 of Definition 5.0.2 the layer's table never held
the person's things (Proposition 3.3.3), and under the pairing
the layer never held the sole copy of the person's evidence
(Remark 3.3.7). The person leaves with the derivation's inputs,
and a platform that continues without them continues with its
own side, as evidence for its own acts, unable to make the
person's history depend on its goodwill because the history was
never in its sole custody. What could defeat this keep is a
provenance or exclusivity failure (OPEN-2, OPEN-4), named in
§5.6, not a retention feature the platform declines to offer.

**Keep 2 (attribution, and compensation as a fold).** Let the
manifest `M_u` be the span of usage receipts naming `u`'s work:
each use of a contributed capability, receipted at its crossing,
carrying the capability's attribution as a field. The person's
compensation is

```
comp(u) = fold over M_u of (usage amount under the governing terms,
          routed by the receipt's attribution field)
```

a sum in the manner of Definition 3.4.2, derivable by any reader
from the receipts, in which attribution is the payment address
in the literal sense: the routing input of the fold is the
attribution field, and a use whose receipt cannot name whose
work was used is a use the fold cannot route, standing as a
defect at that receipt's address rather than as a pool the
keeper absorbs. The three-way division of a library use, to the
contributor, to the host, and to the rails, is a rule over this
fold, each share a named term of the governing presentation; the
rule stands on the record and the share sizes do not yet stand
as ratified pricing, which is OPEN-20 in §5.6, recorded there
because the fold is derivable today and its coefficients are
not, and the chapter derives the first and declines to print
the second. Compensation, so stated, needs neither the author's
fame, nor permission, nor presence: the receipt routes it, and
the routing is checkable by the person it concerns from
evidence already in their custody, under Keep 1.

**Keep 3 (the podium).** A contribution made from one side of a
crossing remains authored from that side's custody. Formally:
the authorship field of a contribution's entries is a field of
the person's side of the pair, and absorption, the rewriting of
authorship to a pool or a platform, is an alteration of those
entries, detected at its address under Proposition 1.2.4 and
priced by Remark 1.5.4, since the alteration must be performed
in both custodies to survive comparison. Contributors who
disagree, who withdraw, and who found the defect that forced a
cure stand on the record under their own names by the same
argument: a cure is a new entry citing the defective one (Remark
4.1.4), so the finder of the defect is in the cure's ancestry,
and ancestry is checkable (Definition 2.5.1). Everyone on the
podium is the prose form. Two custodies, one pair, and no
absorption is the construction, and it is the same construction
at the scale of a person as at the scale of a crossing, which
is Corollary 5.4.5's invariance spent on authorship.

**Keep 4 (decline, and combination by choice).** Declining is a
disposition, not a malfunction: a person's refusal of a crossing
is an outcome in `D`, receipted at its value, priced as §3.4
prices outcomes, and standing in the record as the person's act
under the governance. Formally, the person's grants are the
only ancestry under which acts bind the person (Keep 5), a
grant is never manufactured by another party's presentation
(Definition 2.0.1 places the grant in the granter's entry), and
ingress's totality (Definition 5.2.1) means others may always
ask, while execution's partiality (Proposition 5.2.3) means
asking never compels. Combination follows: where two persons
each offer what they own, the combined work's crossings stand
under both ancestries, each compensable under Keep 2's fold over
their own receipts, and sovereignty in this construction is the
conjunction, not the isolation: each party's keeps intact, the
combination receipted, the decline preserved. A layer that could
compel sharing would fail Definition 5.0.2's condition 2 for the
compelled party, whose acts would commit under an ancestry
containing no grant of theirs, and the failure would be a
derivation, not an opinion about the layer's politics.

**Keep 5 (answerability in both directions).** The answerability
walk of Observation 2.7.1, read from the person's position: the
acts that bind the person are exactly the acts whose commitment
ancestry contains a standing derivation under a grant in the
person's ancestry in `C_A`, and acts falsely attached to the
person's name fail the same derivation that genuine acts pass,
because the walk follows the actual ancestry, not the costume.
The person therefore answers for what is genuinely theirs, at
the path's head the record names, and does not answer for acts
whose ancestry does not reach them, and both directions are the
one derivation (Definition 2.1.2, clause 4) performed by
whoever asks. The person's liability is a fold. So is their
exoneration. Neither is a story the person tells, and neither
is a story told about them that the record cannot check.

**Proposition 5.5.1 (the keeps are one keep).** Keeps 1 to 5 are
corollaries of a single fact: the person's state, standing,
compensation, authorship, and answerability are all folds over
records of which the person holds one custody. Remove the
person's custody, and every keep degrades together, to claims
the person must ask another party to grade. Restore it, and
every keep returns together, because each is the same inputs
read by a different derivation. This is the mathematical
content of Book Five's closing claim for the section: what a
person keeps is not control over every act, which no
construction in this set offers anyone, but a record from which
control can be re-derived at the moment it matters, which is
Proposition 5.1.3's endurance stated at the scale of one life.
The person is the smallest layer participant whose absence test
matters, and Definition 5.1.4's test, run with the platform
absent instead of the author, is the exit of Keep 1 performed
rather than described. ∎

---

## 5.6 The open tail: the set's complete register

The reader set ends with its residuals showing, and the
mathematical set ends the same way, except that here the
residuals have numbers. Chapters One to Four closed with
censuses (§§1.9, 2.8, 3.6, 4.7) naming sixteen open predicates
between them as filed; the set's review added a seventeenth to
Chapter Four's census, OPEN-21. This chapter has added four of its own, met at
§§5.0, 5.1 and 5.4, and 5.5. This register gathers all twenty-one
into one place, each with its exact statement in short form and
the chapters that spend it, so that a reader of the whole set
can see, on one spread, exactly where the mathematics stops.
A predicate's presence here is not a confession appended to the
set. It is part of the set's statement, in the same way that
Theorem 1.6.2's non-conclusions were part of its statement: a
construction whose limits are printed on its face is the only
kind this set builds.

**OPEN-1: COLLISION_RESISTANCE(sha256).** The binding results
(seals, heads, alteration detection, the table's fingerprints)
are conditional on the collision and second-preimage resistance
of a public hash function, imported from cryptography and not
proved from the record. Spent in: Chapters One, Three, Four,
Five (§5.1, Definition 5.1.4's conjunction).

**OPEN-2: PROVENANCE.** Replay proves internal agreement, not
authorship; binding a chain to a signer is a signature's act
and binding a state to a place and time is an anchor's act, and
neither is a replay output. Applied to grants, to receipts, and
to chamber authorship, a provenance failure manufactures
standing, releases, positions, and determinations under borrowed
names. Spent in: Chapters One, Two, Three, Four, Five (§§5.0,
5.5, Keep 1).

**OPEN-3: STEP_CLOSURE(Step).** Every fold, standing derivation,
disposition, determination, and recombination in the set is
relative to a named rule, and the production rules stand at
INITIAL EXECUTABLE SPECIFICATION: formally drafted, internally
validated, with mathematical closure and independent
verification false by their own claims. That no arising case
falls outside the named rules' predicates is not proved
anywhere in the set. Spent in: all five chapters, at every
evaluation; in this chapter at §§5.0, 5.1 (Remark 5.1.5), and
5.3 (the chamber and surface rules named in conformance checks).

**OPEN-4: COMMIT_PATH_EXCLUSIVITY (TT-PC-003).** The receipted
path is the only path by which state can change: unproved in
general, and spent wherever a derivation reads an absence from
a record, a closing that does not stand, a release that did not
occur, a custody never taken, an input never gated. Spent in:
Chapters One, Two (clause 3 of standing), Three (payment and
custody paths), Four (chamber inputs), Five (§5.2, Remark
5.2.4; §5.4, Proposition 5.4.2's unreceipted carrier; §5.5,
Keep 1).

**OPEN-5: REPLAY_PRESERVATION (TT-PC-004).** Receipts as actually
kept across the set's surfaces suffice in every case for
deterministic replay: open in general, with exercise-grade
MATCHes on named surfaces as evidence at their spans and depths,
never as the general theorem. Spent in: all five chapters; in
this chapter at §5.1, where the absence test is graded as its
strongest exercise form.

**OPEN-6: THE TABLE'S OWN DERIVATION.** The transition table's
rows, the disposition alphabet, and the verdict space are taken
as given; their filed candidates stand in mixed states (region
derivation proved under definitions, TT-PC-001; sandbox
necessity proved under axioms, TT-PC-002; registry coverage,
TT-PC-005, and external-framework alignment, TT-PC-006, open),
and source-confirmed extraction of the table's mathematical,
proof, and validation candidates remains pending. Spent in:
Chapters One, Three, Four; inherited by Five wherever the
alphabet and the verdict space are used, which is everywhere.

**OPEN-7: THE STANDING OF GEN 03.** The no-runtime clause, the
no-sinks clause, and the interlacing clause are used as stated
from a working draft of authority NONE. If the Sandbox's
process amends them, every dependent statement in the set is to
be re-derived against the amended text, not assumed to survive
it. Spent in: all five chapters; in this chapter at §§5.1, 5.3
(Remark 5.3.5), and 5.4, where interlacing is GEN 03 §3 itself.

**OPEN-8: SEAM_CLOSURE.** Temporal Standing across the receiving
boundary stands UNRESOLVED: proved inside a system for the cured
construction (Theorem 2.5.3) and demonstrated on the defeating
case, and shown not to extend across a broadcast to a receiving
record whose commitment contains no boundary derivation of its
own (Proposition 2.6.2). The examiner's direction stands:
structural examination reaching the receiving boundary, phase
three preserved, no further spend on timing. Spent in: Chapters
Two, Three (Remark 3.2.6), Four, Five (§5.0's composition,
wherever a bound crossing's destination act is external).

**OPEN-9: THE ROOT'S BASIS.** Every chain of standing terminates
at a root whose power stands otherwise than by a grant in the
record: ownership, charter, statute. The mathematics cites the
root and cannot derive it. Spent in: Chapters Two, Three, Four;
in this chapter at §5.0, where the gate's and the Chamber's
ancestries terminate at the same citations.

**OPEN-10: COUPLED RECORDS AT A POINT.** Derivations that read
two records at one point, the boundary derivation reading the
act chain and the authority chain, the rating fold reading work
and access records, rest on the citations the entries carry for
their mutual consistency: demonstrated on examined builds, an
assumption with an address in general, and OPEN-8's in-system
form. Spent in: Chapters Two, Three, Four; in this chapter at
§5.0's composition and §5.3's multi-chain conformance checks.

**OPEN-11: SEGMENTATION_COMPLETENESS.** Failure localizes to the
segment after the last good receipt within the segmentation
presented; that a crossing's segmentation covers its journey,
with no unreceipted stretch between one segment's destination
and the next segment's origin, is a property of the governing
presentation's construction, not derivable from the segments'
receipts alone. Spent in: Chapters Three, Four; in this chapter
at §5.3, clause 3, where a delta read across an unsegmented
stretch inherits the gap.

**OPEN-12: NONCUSTODIAL_DEPLOYMENT.** The non-custodial
conditional is proved (Proposition 3.3.3); its standing for any
named platform is a determination, standing while that
platform's table replays at receipt depth to the restricted
form over its whole history and no custody path outside the
table stands, the second half being OPEN-4 at the custody path.
Spent in: Chapters Three, Four; in this chapter at §5.0,
condition 5, and §5.5, Keep 1, wherever a named platform's
grade is asserted rather than the construction's conditional.

**OPEN-13: DETERMINER_SELECTION.** The two bars derive who may
not determine; nothing derives who, among the eligible, does.
A chamber in which no eligible party takes a matter up keeps
its matters open forever, correctly, and promptness is not a
fold value. Spent in: Chapter Four; in this chapter at §5.0,
condition 6, whose chamber-answerability grades what stands
settled and is silent, by construction, on what will be.

**OPEN-14: RATING_BASIS_POPULATION.** `Rating(lambda)` is a
defined fold whose live domain, receipted performance rows in
the form the fold consumes, stands empty on the live record. No
lane's live rating is published or claimed anywhere in the set.
Spent in: Chapter Four; in this chapter at §5.0, Remark 5.0.5,
where the builder instance is graded by its own definition.

**OPEN-15: HIVE_PRICE_BINDING.** The hive query's cost is a fold
over its receipts; its price is a number no determination on
the present record fixes. The mechanism stands completely
derived and the price stands completely open. Spent in: Chapter
Four; in this chapter at §5.0, Remark 5.0.5, and §5.4, where
recombination's cost accounting inherits the distinction
between a cost derived and a price bound.

**OPEN-16: CONVERSION_GENERALITY.** A determination is complete
when its stated consequences stand as claimable work items, a
per-determination property checkable by folding. The general
claim over a named chamber's standing determinations is
exercise-grade evidence wherever computed and uncomputed where
not; this set computes no instance of it for the live chamber.
Spent in: Chapter Four; in this chapter at §5.0, condition 6,
and §5.6 itself, whose register is a conversion candidate for
every predicate it lists.

**OPEN-17 (new): BOUND_LAYER_PREVALENCE.** Stated at §5.0.
Definition 5.0.2 grades crossings; nothing in the set derives
that the bound fold prevails at scale over the unbound. The
layer will exist; which grade of it stands at scale is settled
by adoption and performance under pressure, matters of the
world and of the Chamber, not of derivation. The set's final
honesty is that its largest question is not a mathematical one,
and it is recorded here so that no reader mistakes the
composition's coherence for a proof of its victory. Spent in:
Chapter Five (§5.0), and implicitly at every point where the
reader set's Book Five speaks of the choice between the bound
and unbound layer as a choice.

**OPEN-18 (new): ABSENCE_TEST_GENERALITY.** Stated at §5.1.
Proposition 5.1.3 proves endurance relative to record
preservation, and Definition 5.1.4's absence test performs it
on named records at named spans and depths. The general claim,
that the absence test has been passed, or would be passed, by
every surface of a named deployment, is a census claim over
that deployment's surfaces, exercise-grade wherever run and
unrun wherever not. On the record this set stands on, the
fleet's functions have historically failed the test in the
large: named functions stand whose absence behavior is
undischarged, and the cure in each case is the test itself, run
per function, not a stronger statement of the theorem. Spent
in: Chapter Five (§5.1), and inherited by any future claim of
the form: this deployment endures.

**OPEN-19 (new): INTERLACING_COVERAGE.** Stated at §5.4.
Interlacing is a condition on pairs of chains at spans; its
coverage, the fraction of the ecosystem's chain pairs and spans
at which the condition holds rather than carriage, is a fold
over a census that stands incomplete, with surfaces at named
interim carriage and the conversion of the remainder as work
in progress. Theorem 5.4.4 is stated to cost nothing under
partial coverage; the coverage itself is the open predicate.
Spent in: Chapter Five (§5.4), and behind every claim that two
named chains settle directly rather than through a carrier.

**OPEN-20 (new): LIBRARY_SHARE_BINDING.** Stated at §5.5.
Compensation for the use of a contributed capability is a fold
over usage receipts routed by attribution (Keep 2); the
three-way division of a use, to the contributor, to the host,
and to the rails, stands as a rule, and its share sizes do not
stand as ratified pricing on the present record. The fold is
derivable and its coefficients are unbound, the same shape as
OPEN-15 at a different surface, and recorded separately
because the surfaces, the matters, and the determinations that
would bind them are different. Spent in: Chapter Five (§5.5,
Keep 2), and in the reader set at Book Five §5.5 and §5.6.

**OPEN-21: EOS_DERIVED_ANSWER_DEPLOYMENT.** Minted at Chapter
Four §4.7, stated at Non-claim 4.4.5. Whether the deployed
speaking surface answers from the docket in the derived form of
Definition 4.4.3 is checkable per answer under Proposition
4.4.4 and stands per answer, not in general. Spent in: Chapter
Four (§4.4), and in the reader set at Book Four §4.3, where the
deployment claim is graded at this predicate.

**The count, and what it is.** Twenty-one open predicates: seven
from Chapter One, three from Chapter Two, two from Chapter
Three, five from Chapter Four, and four from this chapter. Of
the twenty-one, none is hidden, none is load-bearing in secret, and
every theorem in the set that spends one names it in its
hypotheses or in its chapter's census. The set's derivations
close exactly where they close: a receipt that binds its whole
history under a named assumption; standing derived at a
boundary under a named rule over a presented record; a crossing
answered once, its payment waiting on its destination; a
chamber whose open questions cannot evaporate and whose settled
ones bind by being read; and a layer, composed of those, in
which a person keeps the inputs to every derivation about
their own life. What the set could not derive is printed above,
at full size, in the same voice as what it built. That is the
set's final exhibit, and it is the same exhibit the reader set
ends on: a system that can list what it has not settled has
demonstrated the one property on which all the others depend.
It can be checked. And a layer that can be checked can be
trusted with exactly what its record proves, no more, and need
never ask to be trusted with more.

---

## Notation index (additions to Chapters One to Four's)

- `Lyr = (Chains, C_A, C_K, Step, Disp, Table, Fold)`: a layer
  (Definition 5.0.1). Bound: the six-condition composition of
  Definition 5.0.2, graded per crossing.
- Replacement: a change preserving the record and its named
  rules (Definition 5.1.1). Endurance: derivability of every
  state and verdict across a replacement (Definition 5.1.2).
- Absence test: endurance performed with the author not
  operating, at a named span and depth (Definition 5.1.4).
- `Ing : Input -> Entry`: ingress, a total function (Definition
  5.2.1). The governed steps: claim, admission, execution,
  release (Definition 5.2.2).
- Surface: a component answering questions about the layer's
  state (Definition 5.3.1). Conformant: the five clauses of
  Definition 5.3.2, gradeable by Proposition 5.3.3's procedure.
- Interlacing: direct foldability of one chain's crossings by
  another, without translator or carrier (Definition 5.4.1).
- Observer, overlap: a reader performing derivations, and the
  nameable set of chains, spans, rules, and depths two observers
  hold in common (Definition 5.4.3).
- `M_u`, `comp(u)`: the manifest of usage receipts naming a
  person's work, and the compensation fold over it, routed by
  attribution (§5.5, Keep 2).
- OPEN-17 to OPEN-20: this chapter's named open predicates
  (§5.6); the set's census stands at twenty-one with Chapter
  Four's OPEN-21.

Chapter One derived the receipt, Chapter Two the standing,
Chapter Three the crossing, and Chapter Four the knowing, and
each left its open predicates standing at its edge, named. This
chapter composed them: a layer stated as one object and graded
per crossing against six independent conditions; endurance
derived as the fold's independence of its author, and performed
in the absence test; a door that is total and a governance that
is partial, their separation a theorem about function
composition rather than a policy about openness; a structure
principle with a grading procedure, under which a surface's
answers are derivations or are claims; chains that propagate
into one another at the cost of the crossing alone, and
observers who settle on their identical overlap by walking to
the first divergence; and a person who keeps, as corollaries of
one custody, the record, the attribution and its compensation,
the podium, the decline, and answerability in both directions.
The register of §5.6 is the set's last derivation: its
incompleteness, enumerated, addressed, and closed under
enumeration, twenty-one predicates, no more hiding in the text than
these twenty-one and no fewer admitted than stand. The mathematical
set ends where the reader set ends. The rest is work, and the
work is on the docket.

---

*(Mathematical Set, Chapter Five, amendment generation 01. The parallel
mathematical set stands drafted complete: five chapters.)*

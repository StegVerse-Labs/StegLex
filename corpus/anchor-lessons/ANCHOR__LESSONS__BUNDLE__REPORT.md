# Anchor lessons bundle (A1 to A7): build report

Staging only, as directed: nothing in this build touches the live
StegLearn face, the site chain, serve.py, or any payment rail. The
seven lessons stand in ~/workspace/steglearn-staging/anchor-lessons/
in the series' established form, each as manuscript + HTML page +
JSON companion (44 strings each, English), built by
build_anchor_lessons.py in the build_phase3_lessons.py pattern.
Every page carries exactly one counterpart table with one genuine
ABSENT_NAMED row and exactly one gate panel; no manuscript or page
contains an em-dash (asserted in the builder and re-verified after
the build).

Source verification, before any writing: the live anchor chain was
replayed from ~/workspace/anchor-service/state/ and matched the
figures this build was tasked on exactly: chain 257 entries,
terminal anchor 49d8be412ce5b97da7beb098bf91db9b6909b8be2c3613554a7
dcdb7571de03c, verdict MATCH; refusals 26 entries, terminal anchor
87f263a8b8b40ba7a511a6e42f425a7082a554cd7f641b19c17e6e7bef801054,
verdict MATCH; verify_fork_join MATCH (21 forks, 18 rejoins);
verify_refusals_anchors MATCH (2 anchors). After the build the
live chain was replayed again: still 257 entries, MATCH, same
terminal anchor. No governed fork was re-run on the live chain to
generate any figure; the live record is read as the specimen and
every lesson act runs on a scratch instance of the lesson's own
miniature form.

Content discipline, held throughout: every lesson teaches the form
as demonstrated in its build's spec and demo record; bounds are
named on the faces (demonstration scale throughout; sole-instance
versus carriage-copy declared, Fork A sole instance and Fork B
carriage copy in Lesson A3; the lost-key forks P at entry 174 and
C at entry 175 standing unterminated permanently in Lesson A6,
exactly as recorded, with grandchild G completed at 176 to 183;
historical refusals 1 to 26 standing as recorded, with GEN 02
redaction an export act, in Lesson A7). The keyed-interior
formulation of Lesson A2 is presented as new work on this record;
no lesson presents any of this material as a claim of the as-filed
PAT-003 text, which the 2026-12-17 check found carries no
keyed-interior or entropy content. Lesson A7's lab value is
synthetic; no refused value from the live record is reproduced in
any lesson.

## Grouping

One lesson per build, in build order:

- A1 Fork and Rejoin (W-8): a fork declaring two or more segments,
  closes carrying generation_ref, one rejoin whose digest recomputes
  from exactly the declared closes, no partial rejoin. Live specimen
  entries 81 to 84.
- A2 Keyed Segments (runs 001 and 002): keyed interiors, generation
  cost against reconstruction cost, derived key lifetimes, retirement
  leaving KEY_ABSENT interiors under still-verifying closes. Live
  entries 87 to 96 (run 001 SHA-256 interiors, fork 87, rejoin 91;
  run 002 SHA-512 interiors, fork 92, rejoin 96).
- A3 The Governed Rejoin (W-9, SPEC__GOVERNED__REJOIN__01): six
  segments dealt the complete disposition set, derived exhaustion,
  the FAIL_CLOSED segment as governor, three terminal forms only.
  Live Fork A 97 to 104 ALLOW (budget 19), Fork B 105 to 112 DENY
  (budget 16), Fork C 113 to 120 FAIL_CLOSED (required 21 against
  budget 17).
- A4 Distributed Solving (W-10): values arriving as SEGMENT_VALUE
  receipts from separate custodies, no key ever presented, the
  terminal reading only the record, FAIL_CLOSED determinable from
  the closes alone over a partial set. Live Fork D 121 to 134 ALLOW
  (budget 19), Fork E 135 to 148 DENY (budget 16), Fork F 149 to
  158 FAIL_CLOSED naming not_submitted govF-deny, govF-notdeny,
  govF-nonce, govF-failclosed.
- A5 Custody Issuance and the Refusals Anchor (W-11): keys generated
  inside custody, contributions of (segment, key_id, commitment)
  only, a wrong key determined at solving not issuance, and the
  REFUSALS_ANCHOR entry pinning a refusals prefix. Live Fork G 159
  to 172 ALLOW (budget 19, custody-generated, distributed,
  authenticated seal); first refusals anchor at 173 binding 20
  refusals; second at 257 binding all 26.
- A6 Nested Governed Forks (W-12, SPEC__NESTED__GOVERNED__FORK__01):
  a segment whose value is a child fork's terminal, the span
  identity (declared span equals child full work minus one), the
  carrier and governor never nested, depth bound 32, propagation of
  a FAIL_CLOSED child to a parent DENY. Live: P 174 and C 175
  unterminated permanently (issuer keys lost with the crashed first
  driver), G 176 to 183 DENY work 17; Q 188 to 211 ALLOW over R 189
  to 204 NONCE work 31 over S 190 to 197 DENY work 17; C2 219 to
  226 FAIL_CLOSED work 27, P2 227 to 234 DENY; C3 235 to 242 NONCE
  work 14, P3 243 to 256 ALLOW. Package composition across levels
  is named on the face as not defined in this form.
- A7 What a Refusal May Carry (the AC-13 cure): refusal 18's
  retained value hashing to the govF-deny commitment on entry 149
  (8aaeb20b4efa87720c572ebd02a1c728892205b12993e562c7e1fb8b05dcc55f)
  against entry 158 listing govF-deny not_submitted; the sanitizer
  rule (value-bearing keys value, key, seed, secret; strings of 32
  or more characters recorded only as REJECTED_VALUE_WITHHELD with
  commitment and byte count); GEN 02 witness redaction of refusals
  17, 18, 26 in the export only, recorded hashes standing, verifier
  reporting REDACTED. GEN 01's circulation was lane-facing only; no
  public placement of either generation has occurred.

## Lessons built (manuscript / page; sizes in bytes, SHA-256 first 16)

- A1 Fork and Rejoin: LESSON__A1__FORK__AND__REJOIN.md
  (9,678 B, c63f2aeb9809d311) / fork-and-rejoin.html
  (10,143 B, 5d0204fbede1f25a) + fork-and-rejoin.json
  (10,391 B, 016d2be4b51985b6). Fixture SHA-256 30558fee52bfe8eb...
- A2 Keyed Segments: LESSON__A2__KEYED__SEGMENTS.md
  (10,150 B, 1462d0e16e957455) / keyed-segments.html
  (10,556 B, db44d08c114a56ed) + keyed-segments.json
  (10,763 B, b77460d5a108812d). Fixture SHA-256 9214a744ff0b056e...
- A3 The Governed Rejoin: LESSON__A3__GOVERNED__REJOIN.md
  (10,469 B, 9e780f1376561c3c) / governed-rejoin.html
  (10,901 B, 374d5f3d1264adb2) + governed-rejoin.json
  (11,059 B, 14a8d4711a15f6ee). Fixture SHA-256 7ea2b366daf3f33b...
- A4 Distributed Solving: LESSON__A4__DISTRIBUTED__SOLVING.md
  (9,994 B, 87838e8abf88e83f) / distributed-solving.html
  (10,464 B, 26e058b2d2195bba) + distributed-solving.json
  (10,686 B, 1a8f92e812597f46). Fixture SHA-256 8975fb1fd654788e...
- A5 Custody Issuance: LESSON__A5__CUSTODY__ISSUANCE.md
  (10,428 B, 11ff84842733d72c) / custody-issuance.html
  (10,899 B, 65ee2902eebf979e) + custody-issuance.json
  (11,108 B, 684b584670f9872a). Fixture SHA-256 d85f9639f1f23670...
- A6 Nested Governed Forks: LESSON__A6__NESTED__GOVERNED__FORKS.md
  (10,616 B, 68cd5a0094bdf8c7) / nested-governed-forks.html
  (11,071 B, f856acf685ba5ab5) + nested-governed-forks.json
  (11,270 B, 21d483799b3ec9cf). Fixture SHA-256 9e6b95ef951704ff...
- A7 What a Refusal May Carry:
  LESSON__A7__WHAT__A__REFUSAL__MAY__CARRY.md
  (10,987 B, f55b2aff56f72d41) / what-a-refusal-may-carry.html
  (11,399 B, a7bb8e4779abd3a2) + what-a-refusal-may-carry.json
  (11,631 B, dcb664d98dee7785). Fixture SHA-256 2b5d89982eb6c68a...

Machinery: build_anchor_lessons.py (68,217 B, 281966501a1abdee);
stegvm/anchor_acts.py (31,229 B, 091866cf47a868a5), the act texts
(composed by its write helper into the exact command strings);
stegvm/scratch_anchor.py (2,479 B, b43097415a374b0c), the
scratch-test runner; stegvm/measure_anchor.py (2,274 B,
84f70849513d7389); stegvm/ANCHOR__MEASUREMENTS.md (764 B,
e46986d964d30e9e); stegvm/provision.py unmodified, copied from the
series stegvm folder (10,042 B, e119503abdf5162d).

## Derived stacks and measured compute (per lesson)

Every lesson's gate stack is identical in its receipted term:
14 crossings x 0.0005 + 1 full evaluation x 0.015 = 0.0220, plus
the lesson's measured compute, plus MARGIN_TERM (a percentage of
the derived stack, value unstated). Compute measured per lesson by
measure_anchor.py (bench chains bench-a1 to bench-a7 grown to the
14 receipts a completed lesson stands at; three trials each;
ANCHOR__MEASUREMENTS.md):

- A1: spin-up with replay 0.052 to 0.055 s; full cycle 0.94 to 1.00 s.
- A2: spin-up 0.054 to 0.110 s; cycle 0.93 to 1.37 s.
- A3: spin-up 0.054 to 0.064 s; cycle 1.02 to 1.40 s.
- A4: spin-up 0.053 to 0.086 s; cycle 0.96 to 1.06 s.
- A5: spin-up 0.054 to 0.080 s; cycle 0.95 to 1.36 s.
- A6: spin-up 0.055 to 0.140 s; cycle 1.06 to 1.67 s.
- A7: spin-up 0.053 to 0.123 s; cycle 1.07 to 1.21 s.

(The bench chains were deleted after measurement.)

## Acts testing

All 84 acts (7 lessons x 12) were scratch-tested in order under
throwaway Node IDs via provision.py (stegvm/scratch_anchor.py):
every act exit 0, every chain verify MATCH. Because provision
receipts carry only a stdout tail, the runner also re-ran each
lesson's four run-acts in subshells, captured their full output to
a workspace file, and checked each lesson's headline figures
against it (the EXPECT sets in anchor_acts.py); all figure checks
passed. One defect was found and cured during testing: Lesson
A5's solving script first compared custody values against the
joint form's commitments and read DENY; it now compares against
the custody commitments, and the lesson reads ALLOW as the live
Fork G does. The scratch chains were deleted after verification;
the scratch verification chains stand at 15 entries (the twelve
acts, the output-capture act, spin-up, teardown) and the measure
chains at exactly 14.

## Datasets and figure provenance

Each lesson's fixture is a reading of the live record, written and
hash-named inside the instance by its first two acts: the W-8
specimen's seqs and digests (A1); both keyed runs' costs and
lifetimes (A2); Fork A's manifest and the three governed terminals
(A3); the three distributed forks and Fork F's unsubmitted set
(A4); Fork G's six contributions as filed in its demo record (A5);
the nested record entire, P and C first (A6); and the AC-13
finding's figures (A7). All other figures on the faces are the
demo records' own: budgets 19, 16, and 17 (governed) and 19, 16,
17 (distributed); Fork C's required 21; keyed costs 11/16/26
against 11/16/26 (run 001) and 10/14/22 against 9/13/21 (run 002),
lifetimes 64.4, 96.1, 160.9 microseconds (run 001) and 69.1, 98.2,
154.3 (run 002, upper bounds, each run's own segments block; the
consolidated sheet's warning stands, that run 002's internal
run001_comparison block keys run 001's lifetimes under run 002
segment names, and it is not used here); nested works 17, 31, 17,
27, and 14. Every workstation figure was produced by running the
lesson's own scripts and was recomputed by an independent path
inside the same lesson (each lesson's verify.py), the agreement
printed by the verification act and checked by the scratch runner:

- A1: closes 2, rejoin digest recomputed from the closes alone,
  refusals 3 with the missing segment named; live seqs 81 to 84.
- A2: lab costs 4, 7, 16 generation and reconstruction equal,
  wrong key NON_MATCH, post-retirement interior KEY_ABSENT with
  the closes fold MATCH; live run figures as above.
- A3: budget derived 19 from the fixture's spans, spend equals
  budget, package recovered, ALLOW; DENY naming govA-deny;
  FAIL_CLOSED at required 21 against budget 17.
- A4: submissions 6 as receipts, early terminal refused naming
  three unsubmitted, terminal read from the chain alone ALLOW, no
  key presented; partial case FAIL_CLOSED naming the four live
  not_submitted segments.
- A5: contributions 6, issuance custody_generated, no key material
  on the assembler record; solving ALLOW with package recovered;
  wrong key determined at solving; refusals anchor binding 20 with
  the prefix still pinned after extension, verify MATCH.
- A6: child work 15, declared span 14 by the span identity, parent
  ALLOW over the child as declared; FAIL_CLOSED child propagating
  to parent DENY naming the segment; span mismatch refused; P and
  C read from the fixture as unterminated permanently.
- A7: old form retains the lab value and its hash is the
  commitment; sanitized form withholds it, commitment matching,
  32 bytes; miniature export REDACTED with seqs 17, 18, 26 named
  and entry hashes standing as recorded, fold MATCH.

## Undetermined choices, named

- MARGIN_TERM's percentage: unstated, as everywhere in the series;
  the company's to state. No price in this build depends on
  inventing it.
- Lesson numbering: this set is numbered A1 to A7, its own line,
  not series Lessons 46 onward. Whether the anchor lessons join the
  pay-as-you-go series numbering, stand as their own catalog line,
  or both, is a placement decision, not taken here.
- The labs are miniature re-implementations of each form in the
  StegVM, not the anchor module itself: the module's own code is
  the specimen's, and a learner's instance does not hold it.
  Whether placement offers the module itself as a reading is a
  placement decision, not taken here.
- No demonstration file (DEMO number) was taken for this set: the
  scratch runs and the measure runs are its demonstrations, each
  chain deleted after verification, and the live demo records
  (W-8 specimen, keyed runs 001 and 002, DEMO records for W-9 to
  W-12) stand as the set's specimens on the live record.
- Translations: none. The set stands in English only, as Phase 3
  did at build; translation is a placement remainder.

## Updated remainders

- Face placement of the whole set (routes, catalog, index, site
  chain entries), with the numbering decision above. Nothing in
  staging is live.
- Payment-act wiring to the 8374 rail in the face; badges feed for
  the set once per-lesson receipted completion stands for it.
- Full receipted runs of A1 to A7 under learner Node IDs (the
  scratch and measure runs stand as the build's evidence; no
  DEMO-numbered run stands for this set).
- The carriage remainder of the underlying builds stands as it
  stood: HTTP routes for fork, close, rejoin, and the governed
  forms ride the kv-workspace-app repo carriage (filing held at
  the principal's word), and the GEN 02 witness package's public
  placement waits on the AC-14 identifier review inside that
  build. The lessons teach the forms from the record; they do not
  discharge those builds.
- Phase 3's placement decision (Lessons 33 to 45, built in
  staging in the series folder) is untouched by this build and
  still stands as the principal's.

# Anchor lesson A8: addendum report

This addendum covers one lesson only: A8, Package Composition
Across Levels (W-13). It does not rewrite the bundle report for
A1 to A7 (ANCHOR__LESSONS__BUNDLE__REPORT.md), which stands as
filed. With A8 the anchor lessons set is complete at eight
lessons, A1 to A8. Staging only, as with the original build:
nothing here touches the live StegLearn face, serve.py, the site
chain, any payment rail, or the live anchor chain (read only,
verified below).

## Source verification, before any writing

The live anchor chain was replayed read-only from
~/workspace/anchor-service/state/ and matched the brief and the
W-13 demo record (DEMO__PACKAGE__COMPOSITION__001.json) exactly:
chain 291 entries, terminal anchor
f6b6bd376e5f7c0a947c9c05520d772d46779b3ddaa0693e7502d4b46b092a41,
verdict MATCH; refusals 30 entries, terminal anchor
0f69cfaac964e8e76867cd10a888ceb4c636a9e6068ee710cff6e3032360005f,
verdict MATCH; verify_fork_join MATCH (25 forks, 22 rejoins,
1 composition, no problems); verify_refusals_anchors MATCH
(3 anchors). After the build the live chain was replayed again:
still 291 entries, MATCH, same terminal anchors. The demo
record's figures stand as the lesson teaches them: child C fork
258, terminal 265 NONCE, package recovered, package digest
18f11af37347d776...; parent P fork 266, terminal 273 ALLOW, own
package digest 8bf1b4893f045f5e...; composition act at seq 274
presenting only composed SHA-256 digest
b39aa3c153b391ca34e76d65b84f1b5afd70bece0fbd77ce18199cbd2c558e0f
over 203 composed bytes, authenticated seal roundtrip true;
child F fork 275, terminal 282 FAIL_CLOSED, package not
recovered; parent PF fork 283, terminal 290 DENY naming
w13pf-nonce; composition refused at refusal 30,
PACKAGE_COMPOSITION_CONTRIBUTION_ABSENT; refusals 27 and 28 the
declaration door refusals (GOVERNED_COMPOSE_NOT_NESTED,
GOVERNED_COMPOSE_MALFORMED); refusal 29
PACKAGE_COMPOSITION_STANDS; third refusals anchor at seq 291
binding all 30 refusals.

One figure provenance note: the depth-3 scratch proof (fifty
checks in fifty, including depth-3 composition) is carried from
the main conversation's record of the W-13 scratch proof; it
does not appear in DEMO__PACKAGE__COMPOSITION__001.json, whose
live runs are depth 2. The lesson face states it as the form's
scratch proof, and the A8 workstation lab independently runs
the composition rule to depth 3 in miniature and verifies it
(act 6), so the depth claim does not rest on the brief alone.
No other discrepancy between the brief, the spec, the demo
record, and the live chain was found.

## The lesson built

- A8 Package Composition Across Levels (W-13,
  SPEC__PACKAGE__COMPOSITION__01): composition declared per
  nested segment as compose: true on the parent face at
  issuance, nothing decided at recovery time; a child
  contributes exactly when its own terminal recovered its
  package; contributions bound by the child's package digest
  plus its effective (composed) digest, so depth composes
  recursively; declaration order governs; framed concatenation
  with 8-byte big-endian length prefixes assembled in custody,
  bytes never crossing the chain; composition a separate
  PACKAGE_COMPOSITION act after the terminal presenting only
  SHA-256; no partial composition, an absent declared
  contribution refusing and naming the segment while the parent
  disposition stands; the authenticated seal governing composed
  package sealing.

Files (sizes in bytes, SHA-256 first 16):

- LESSON__A8__PACKAGE__COMPOSITION.md (13,151 B,
  a77cd779cd9b58b4) / package-composition.html (13,607 B,
  d8bec3b78fb3dd00) + package-composition.json (13,719 B,
  3831ad5ae3d0feae). JSON companion: 44 strings, English,
  matching the A1 to A7 convention exactly. Fixture SHA-256
  dca97c55df387f54... . Exactly one counterpart table with one
  ABSENT_NAMED row and exactly one gate panel; no em-dash in
  the manuscript, the page, or the act texts (asserted in the
  build and re-verified after).
- Machinery extended in place: build_anchor_lessons.py
  (79,229 B, 0e22281458e19518) now carries the A8 lesson in
  the same LESSONS form; stegvm/anchor_acts.py (37,006 B,
  b378b92ab73c8006) carries the twelve A8 acts and their
  EXPECT figure set. The A1 to A7 files were not rewritten by
  this build (their timestamps and contents stand as the
  bundle report records them); A8 was rendered through the
  builder's own lesson_strings / render_html / render_md
  functions so its format is the set's format by construction.

## Derived stack and measured compute (A8)

The gate stack is identical in its receipted term to the rest
of the set: 14 crossings x 0.0005 + 1 full evaluation x 0.015
= 0.0220, plus measured compute, plus MARGIN_TERM (a percentage
of the derived stack, value unstated, the company's to state).
Compute measured for A8 in the measure_anchor.py form (bench
chain bench-a8 grown to the 14 receipts a completed lesson
stands at; three trials; appended to
stegvm/ANCHOR__MEASUREMENTS.md, 835 B, 18b7b8b6b30e1371):

- A8: spin-up with replay 0.052 to 0.056 s; full cycle 0.92
  to 0.98 s.

(The bench chain was deleted after measurement.)

## Acts testing

All 96 acts (8 lessons x 12) were scratch-tested in order
under throwaway Node IDs via stegvm/scratch_anchor.py: every
act exit 0, every chain verify MATCH, and every lesson's
EXPECT figure checks passed against captured act output,
including A8's: contributions 1 with package and effective
digests bound equal and composition_ref null; declaration
order governing the composed digest; depth-3 recursion with
the child's effective digest its composed digest; the absent
contribution refused PACKAGE_COMPOSITION_CONTRIBUTION_ABSENT
naming w13pf-nonce with the parent terminal standing DENY;
the live fixture read back at composition seq 274. The
scratch chains were deleted after verification (the stegvm
state folder stands empty); the scratch verification chains
stood at 15 entries, as in the original build.

## Remainders

- Face placement of A8 with the rest of the set (routes,
  catalog, index, site chain entries), under the same open
  numbering decision the bundle report names. Nothing in
  staging is live.
- Translations: none, as with the set at build.
- The W-13 build's own carriage remainders stand as they
  stood; this lesson teaches the form from the record and
  discharges none of them.

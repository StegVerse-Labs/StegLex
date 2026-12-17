# StegLex

StegVerse Lexicon: a bounded first-form proof-of-concept implementation of
[`docs/SPEC__STEGLEX__FIRST__FORM__01.md`](docs/SPEC__STEGLEX__FIRST__FORM__01.md).
Requires Python 3; no third-party packages.

```sh
python -m steglex
python -m unittest discover -s tests -v
```

The demonstration prints JSON: seed-admission receipts, both pinned index
folds, searches, the single Vibe entity, canonical mint and variant refusal,
the vocabulary change, corpus hashes and resolution receipts. The fold is
recomputed, not stored or edited. The two corpus hashes include the hash of
the specification file's bytes. `steglex.seed.corpus()` is a named
transcription of the forms and scoped references in section 7 of the supplied
specification, not a copy of or a claim to have searched the underlying live
filings. The reported historical acts cite the specification; their original
receipt identifiers and any unspecified times are not invented. Demonstration
receipts are local evidence of the demonstration, not production governance.

`SI` is the primary canonical label and `Super Intelligence` its synonym;
the historical forms retain the reported transition date and an unknown start.
The specification does not identify a proper-name exception to seed, so none
is invented. In-scope names are matched exactly, with explicit scope and a
permitted purpose; this prototype does not infer a proposed use's meaning from
arbitrary prose. Unknown, ambiguous, out-of-scope, disallowed and reserved
crossings remain named refusals. Minting uses the registry's canonical bytes;
aliases remain searchable but cannot mint.

This is not ecosystem-wide ingress, a production minting surface, or a
standing vocabulary-change authority. Independent non-author determination
of this proof of concept is still required; none is claimed by this build.

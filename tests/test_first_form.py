import copy
import json
import subprocess
import sys
import unittest

from steglex.core import Registry, admission, definition, digest, fold, mint, receipt, search
from steglex.seed import corpus, seeds


class FirstFormTest(unittest.TestCase):
    def setUp(self):
        self.registry = Registry(seeds())
        self.sources = corpus()
        self.index = fold(self.registry, self.sources)

    def test_legacy_search_has_full_closure_and_rule(self):
        result = search(self.registry, self.index, "AI", "ecosystem")
        self.assertEqual(result["resolution"]["canonical_label"], "SI")
        refs = [r for group in result["groups"].values() for r in group]
        self.assertEqual({r["surface_form"] for r in refs},
                         {"AI", "Artificial Intelligence", "SI", "Super Intelligence"})
        old = result["groups"]["historical_label"][0]["alias"]
        self.assertEqual(old["transition_receipt"]["at"], "2026-12-03")
        self.assertFalse(old["mint"])
        self.assertEqual(mint(self.registry, result["resolution"]["term_id"],
                              "ecosystem", "AI")["disposition"], "NON_CANONICAL")

    def test_same_as_one_lane(self):
        result = search(self.registry, self.index, "Mistral", "ecosystem")
        self.assertEqual(result["relations"][0]["type"], "same_as")
        self.assertEqual(result["groups"]["provider_name"][0]["alias"]["relation"], "same_as")
        self.assertEqual({r["resolution"]["term_id"] for group in result["groups"].values()
                          for r in group}, {result["resolution"]["term_id"]})

    def test_canonical_mint_and_noncanonical_refusal(self):
        canonical = "stegverse.dual-scope-seal/v1"
        variant = "stegverse.dualscope-seal/v1"
        term_id = self.registry.resolve(canonical, "ecosystem")["term_id"]
        self.assertEqual(self.registry.by_id(term_id)["kind"], "schema_constant")
        self.assertEqual(mint(self.registry, term_id, "ecosystem")["value"], canonical)
        refused = mint(self.registry, term_id, "ecosystem", variant)
        self.assertEqual(refused["disposition"], "NON_CANONICAL")
        self.assertEqual(refused["canonical_label"], canonical)
        self.assertEqual(search(self.registry, self.index, variant, "ecosystem")
                         ["resolution"]["term_id"], term_id)

    def test_unknown_scope_coherence_and_reserved(self):
        r = self.registry
        self.assertEqual(r.resolve("not registered", "ecosystem")["disposition"], "UNKNOWN")
        self.assertEqual(r.resolve("SOL", "lane:Gemini")["disposition"], "INCOHERENT")
        self.assertEqual(r.resolve("SI", "ecosystem", "contradictory")["disposition"],
                         "INCOHERENT")
        self.assertEqual(r.resolve("Kimi", "lane:Kimi")["disposition"], "UNRESOLVED_RESERVED")
        self.assertEqual(len([e for e in self.index["entries"]
                              if e["resolution"]["disposition"] == "UNRESOLVED_RESERVED"]), 2)

    def test_scoped_names_and_ambiguity_never_guess(self):
        self.assertNotEqual(self.registry.resolve("Chat", "lane:Gemini")["term_id"],
                            self.registry.resolve("Chat", "lane:Claude")["term_id"])
        duplicate = admission("SI", "ecosystem", definition(["read", "search", "mint"],
                              ["contradiction"], "another meaning"),
                              "2026-12-18", "test evidence")
        registry = Registry(seeds() + [duplicate])
        result = registry.resolve("SI", "ecosystem")
        self.assertEqual(result["disposition"], "UNRESOLVED_AMBIGUOUS")
        self.assertEqual(len(result["competing_term_ids"]), 2)
        self.assertEqual(mint(registry, duplicate["term_id"], "ecosystem")["disposition"],
                         "REFUSED")

    def test_incomplete_binding_refused(self):
        items = seeds()
        del items[0]["definition"]
        with self.assertRaises(ValueError):
            Registry(items)
        items = seeds()
        items[0]["admitting_receipt"]["evidence"] = "tampered"
        with self.assertRaises(ValueError):
            Registry(items)

    def test_bad_relation_receipt_and_unknown_term_id_are_refused(self):
        items = seeds()
        vibe = next(b for b in items if b["canonical_label"] == "Vibe")
        vibe["relations"][0]["receipt"]["evidence"] = "tampered"
        with self.assertRaises(ValueError):
            Registry(items)
        self.assertEqual(mint(self.registry, "term:unknown", "ecosystem")["disposition"],
                         "UNKNOWN_TERM_ID")
        with self.assertRaisesRegex(ValueError, "UNKNOWN_TERM_ID"):
            self.registry.transition("term:unknown", "old", "new", {})

    def test_fold_recomputes_pins_and_preserves_unresolved(self):
        sources = copy.deepcopy(self.sources)
        sources[0]["occurrences"].append({"form": "unknown", "scope": "ecosystem",
                                           "locator": "test"})
        result = fold(self.registry, sources)
        self.assertEqual(result, fold(self.registry, sources))
        self.assertEqual(result["receipt"]["registry_head"], self.registry.head())
        self.assertEqual(result["receipt"]["source_heads"][sources[0]["name"]], digest(sources[0]))
        self.assertEqual(result["entries"][-1]["resolution"]["disposition"], "UNKNOWN")

    def test_transition_preserves_identity_sources_and_reference_intervals(self):
        before = copy.deepcopy(self.sources)
        target = self.registry.resolve("Task", "lane:Gemini")["term_id"]
        change = receipt("vocabulary_change", "2026-12-19", "test evidence",
                         governance="test", term_id=target, outgoing="Task", incoming="Task mode")
        self.registry.transition(target, "Task", "Task mode", change)
        self.assertEqual(self.sources, before)
        with self.assertRaises(ValueError):
            search(self.registry, self.index, "Task", "lane:Gemini")
        current = fold(self.registry, self.sources)
        old = search(self.registry, current, "Task", "lane:Gemini")
        new = search(self.registry, current, "Task mode", "lane:Gemini")
        self.assertEqual(old["groups"], new["groups"])
        self.assertEqual(new["resolution"]["term_id"], target)
        self.assertEqual(new["resolution"]["effective_interval"]["from"], "2026-12-19")
        self.assertEqual(old["groups"]["historical_label"][0]["alias"]
                         ["effective_interval"]["until"], "2026-12-19")
        self.assertEqual(mint(self.registry, target, "lane:Gemini", "Task")["disposition"],
                         "NON_CANONICAL")

    def test_transition_requires_correct_receipt(self):
        target = self.registry.resolve("Task", "lane:Gemini")["term_id"]
        act = receipt("vocabulary_change", "2026-12-19", "evidence", governance="test",
                      term_id=target, outgoing="Task", incoming="Task mode")
        act["incoming"] = "forged"
        with self.assertRaises(ValueError):
            self.registry.transition(target, "Task", "Task mode", act)

    def test_demo_runs(self):
        result = subprocess.run([sys.executable, "-m", "steglex"], check=True,
                                capture_output=True, text=True)
        output = json.loads(result.stdout)
        self.assertEqual(output["corpus_head_before"], output["corpus_head_after"])
        self.assertEqual(len(output["derived_lane_entities"]), 1)
        self.assertTrue(output["resolution_receipts"])
        self.assertIn("pending", output["bounds"])


if __name__ == "__main__":
    unittest.main()

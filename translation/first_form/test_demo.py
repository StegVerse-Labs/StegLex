import json
import unittest
from unittest.mock import patch

from demo import HERE, TranslationError, restore, run_pipeline, translate_protected, verify_placeholders


class TranslationDemoTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.source_table = json.loads((HERE / "demo_input.json").read_bytes())
        cls.registry = json.loads((HERE / "registry.json").read_bytes())

    def test_demonstration_outputs_and_receipt(self):
        result = run_pipeline(self.source_table, self.registry)
        strings = result["artifact"]["strings"]
        receipt = result["receipt"]
        self.assertEqual(result["artifact"]["receipt_id"], receipt["receipt_id"])
        self.assertEqual(strings["a1_prose_si_disposition"], "SI guía la decisión cuando FAIL_CLOSED se devuelve.")
        self.assertEqual(strings["a1_prose_disposition_si"], "Elige ALLOW antes de probar SI.")
        self.assertEqual(strings["a1_prose_si_expansion"], "Superinteligencia ayuda a explicar la decisión.")
        self.assertEqual(strings["a1_record_schema"], "stegverse.dual-scope-seal/v1")
        self.assertNotIn("a1_unknown_fork", strings)
        self.assertEqual(
            receipt["strings"][-1]["disposition"],
            "UNKNOWN: fork",
        )
        self.assertEqual(
            receipt["language_form_admission_receipts"][0]["surface_form"],
            "Superinteligencia",
        )
        expansion_restore = next(
            item["restore_forms"][0]
            for item in receipt["strings"]
            if item["key"] == "a1_prose_si_expansion"
        )
        self.assertEqual(expansion_restore["restore_basis"], "admitted_language_form")
        si_census = next(
            item["governed_term_census"]
            for item in receipt["strings"]
            if item["key"] == "a1_prose_si_disposition"
        )
        si_entry = next(item for item in si_census if item["term_id"] == "TERM-SI")
        self.assertEqual(si_entry["source_occurrences"], 1)
        self.assertEqual(si_entry["restored_occurrences"], 1)
        self.assertTrue(all(receipt["verification"].values()))
        self.assertEqual(receipt["translator_identity"], "building lane (English-to-Spanish first-form pairing)")

    def test_record_is_receipted_byte_identical(self):
        result = run_pipeline(self.source_table, self.registry)
        record = next(item for item in result["receipt"]["strings"] if item["class"] == "RECORD")
        self.assertTrue(record["byte_identical"])
        self.assertEqual(record["source_digest"], record["output_digest"])

    def test_unknown_aborts_string_without_translation(self):
        result = run_pipeline(self.source_table, self.registry)
        unknown = next(item for item in result["receipt"]["strings"] if item["key"] == "a1_unknown_fork")
        self.assertEqual(unknown["disposition"], "UNKNOWN: fork")
        self.assertNotIn("a1_unknown_fork", result["artifact"]["strings"])

    def test_placeholder_tampering_is_refused(self):
        with self.assertRaises(TranslationError):
            verify_placeholders(
                "texto __STEGLEX_TERM-SI_0001__",
                [{"placeholder": "__STEGLEX_TERM-SI_0000__"}],
            )

    def test_translator_receives_and_preserves_only_placeholders(self):
        protected = "texto __STEGLEX_TERM-SI_0000__ cuando"
        translated = translate_protected(protected)
        self.assertEqual(translated, "texto __STEGLEX_TERM-SI_0000__ cuando")
        verify_placeholders(translated, [{"placeholder": "__STEGLEX_TERM-SI_0000__"}])

    def test_ambiguous_surface_fails_closed(self):
        registry = json.loads(json.dumps(self.registry))
        registry["bindings"][1]["aliases"].append("SI")
        source = {
            "source_language": "en",
            "target_language": "es",
            "strings": {"ambiguous": {"class": "PROSE", "source": "SI"}},
        }
        result = run_pipeline(source, registry)
        self.assertEqual(result["receipt"]["strings"][0]["disposition"], "AMBIGUOUS: SI")
        self.assertNotIn("ambiguous", result["artifact"]["strings"])

    def test_longest_surface_form_is_protected_first(self):
        registry = json.loads(json.dumps(self.registry))
        registry["bindings"].append({
            "term_id": "TERM-ALPHA",
            "canonical_label": "Alpha",
            "aliases": ["Alpha Beta"],
        })
        source = {
            "source_language": "en",
            "target_language": "es",
            "strings": {"longest": {"class": "PROSE", "source": "Alpha Beta"}},
        }
        result = run_pipeline(source, registry)
        resolution = result["receipt"]["strings"][0]["resolutions"][0]
        self.assertEqual(resolution["surface_form"], "Alpha Beta")
        self.assertEqual(resolution["term_id"], "TERM-ALPHA")

    def test_protected_pattern_requires_classification_review(self):
        source = {
            "source_language": "en",
            "target_language": "es",
            "strings": {"term_id": {"class": "PROSE", "source": "TERM-SI"}},
        }
        result = run_pipeline(source, self.registry)
        self.assertEqual(result["receipt"]["strings"][0]["disposition"], "CLASSIFICATION_REVIEW")

    def test_repeated_and_mixed_forms_are_counted_once_per_output_span(self):
        source = {
            "source_language": "en", "target_language": "es",
            "strings": {
                "repeated": {"class": "PROSE", "source": "SI guides SI."},
                "mixed": {"class": "PROSE", "source": "AI and SI and Super Intelligence."},
                "constants": {"class": "PROSE", "source": "ALLOW before ALLOW."},
            },
        }
        result = run_pipeline(source, self.registry)
        self.assertEqual(result["artifact"]["strings"]["repeated"], "SI guía SI.")
        self.assertEqual(result["artifact"]["strings"]["mixed"],
                         "SI and SI and Superinteligencia.")
        self.assertEqual(result["artifact"]["strings"]["constants"], "ALLOW antes de ALLOW.")
        for item, count in zip(result["receipt"]["strings"], (2, 3, 2)):
            self.assertEqual(item["governed_term_census"][0]["source_occurrences"], count)
            self.assertEqual(item["governed_term_census"][0]["restored_occurrences"], count)

    def test_case_sensitive_governed_forms_do_not_capture_prose(self):
        source = {
            "source_language": "en", "target_language": "es",
            "strings": {"case": {"class": "PROSE", "source": "allow and deny; ALLOW and DENY."}},
        }
        result = run_pipeline(source, self.registry)
        self.assertEqual(result["artifact"]["strings"]["case"], "allow and deny; ALLOW and DENY.")
        self.assertEqual([r["surface_form"] for r in result["receipt"]["strings"][0]["resolutions"]],
                         ["ALLOW", "DENY"])

    def test_historical_forms_restore_canonical_si(self):
        source = {
            "source_language": "en", "target_language": "es",
            "strings": {"history": {"class": "PROSE", "source": "AI and Artificial Intelligence."}},
        }
        result = run_pipeline(source, self.registry)
        self.assertEqual(result["artifact"]["strings"]["history"], "SI and SI.")
        self.assertEqual([r["restore_basis"] for r in result["receipt"]["strings"][0]["restore_forms"]],
                         ["canonical_label", "canonical_label"])

    def test_census_uses_nonoverlapping_longest_forms(self):
        registry = json.loads(json.dumps(self.registry))
        registry["bindings"].extend([
            {"term_id": "TERM-ALPHA", "canonical_label": "Alpha", "aliases": []},
            {"term_id": "TERM-ALPHA-BETA", "canonical_label": "Alpha Beta", "aliases": []},
        ])
        source = {"source_language": "en", "target_language": "es",
                  "strings": {"overlap": {"class": "PROSE", "source": "Alpha Beta and Alpha."}}}
        result = run_pipeline(source, registry)
        self.assertEqual(result["artifact"]["strings"]["overlap"], "Alpha Beta and Alpha.")
        self.assertTrue(all(item["restored_occurrences"] == 1
                            for item in result["receipt"]["strings"][0]["governed_term_census"]))

    def test_census_rejects_missing_restored_occurrence(self):
        source = {"source_language": "en", "target_language": "es",
                  "strings": {"missing": {"class": "PROSE", "source": "SI guides SI."}}}

        def drop_occurrence(*args):
            output, forms = restore(*args)
            return output.replace("SI", "", 1), forms

        with patch("demo.restore", side_effect=drop_occurrence):
            result = run_pipeline(source, self.registry)
        self.assertNotIn("missing", result["artifact"]["strings"])
        self.assertEqual(result["receipt"]["strings"][0]["disposition"], "VERIFICATION_FAILED")
        self.assertEqual(result["receipt"]["strings"][0]["governed_term_census"][0]
                         ["restored_occurrences"], 1)

    def test_seal_spellings_require_classification_review(self):
        for spelling in ("stegverse.dual-scope-seal/v1", "stegverse.dualscope-seal/v1",
                         "stegverse.goal-scope-seal/v1"):
            with self.subTest(spelling=spelling):
                source = {"source_language": "en", "target_language": "es",
                          "strings": {"seal": {"class": "PROSE", "source": spelling}}}
                result = run_pipeline(source, self.registry)
                self.assertEqual(result["receipt"]["strings"][0]["disposition"],
                                 "CLASSIFICATION_REVIEW")


if __name__ == "__main__":
    unittest.main()

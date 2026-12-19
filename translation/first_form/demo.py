#!/usr/bin/env python3
"""Run the bounded StegLex first-form translation demonstration."""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from pathlib import Path
from typing import Any


HERE = Path(__file__).resolve().parent
TRANSLATOR = "building lane (English-to-Spanish first-form pairing)"
TOKEN_PATTERN = re.compile(r"\b(?:TERM[-_][A-Z0-9_-]+|[0-9a-fA-F]{64})\b")
SEAL_PATTERN = re.compile(r"\bstegverse\.(?:dual-?scope|goal-scope)-seal/v1\b", re.IGNORECASE)
PLACEHOLDER_PATTERN = re.compile(r"__STEGLEX_TERM-[A-Z0-9_-]+_\d{4}__")
WORD_TRANSLATIONS = {
    "the decision": "la decisión",
    "is returned": "se devuelve",
    "guides": "guía",
    "the": "el",
    "decision": "decisión",
    "when": "cuando",
    "choose": "elige",
    "before": "antes de",
    "testing": "probar",
    "helps": "ayuda a",
    "explain": "explicar",
}


class TranslationError(Exception):
    """A string could not safely pass through the governed pipeline."""


def digest(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def canonical_json(value: Any) -> bytes:
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode("utf-8")


def load_json(path: Path) -> Any:
    return json.loads(path.read_bytes())


def compile_registry(registry: dict[str, Any]) -> tuple[list[dict[str, str]], dict[str, dict[str, Any]]]:
    forms: list[dict[str, str]] = []
    term_ids: dict[str, dict[str, Any]] = {}
    for binding in registry["bindings"]:
        term_id = binding["term_id"]
        if term_id in term_ids:
            raise ValueError(f"duplicate TermID: {term_id}")
        term_ids[term_id] = binding
        for surface in [binding["canonical_label"], *binding.get("aliases", [])]:
            forms.append({"surface": surface, "term_id": term_id})
    forms.sort(key=lambda item: (-len(item["surface"]), item["surface"].casefold()))
    return forms, term_ids


def protect(
    source: str,
    forms: list[dict[str, str]],
    unbound_surfaces: list[str],
    resolutions: list[dict[str, Any]],
) -> tuple[str, list[dict[str, Any]]]:
    matches: list[tuple[int, int, str, str | None]] = []
    for form in forms:
        for match in re.finditer(rf"(?<!\w){re.escape(form['surface'])}(?!\w)", source):
            matches.append((match.start(), match.end(), form["surface"], form["term_id"]))
    for surface in unbound_surfaces:
        for match in re.finditer(rf"(?<!\w){re.escape(surface)}(?!\w)", source, re.IGNORECASE):
            matches.append((match.start(), match.end(), surface, None))
    selected: list[tuple[int, int, str, str | None]] = []
    by_start: dict[int, list[tuple[int, int, str, str | None]]] = {}
    for item in matches:
        by_start.setdefault(item[0], []).append(item)
    cursor = 0
    while cursor < len(source):
        candidates = by_start.get(cursor, [])
        if not candidates:
            cursor += 1
            continue
        longest = max(end - start for start, end, _, _ in candidates)
        candidates = [item for item in candidates if item[1] - item[0] == longest]
        term_ids = {term_id for _, _, _, term_id in candidates}
        if len(term_ids) > 1:
            raise TranslationError("AMBIGUOUS: " + source[cursor:cursor + longest])
        selected.append(candidates[0])
        cursor += longest

    chunks: list[str] = []
    placeholders: list[dict[str, Any]] = []
    cursor = 0
    for index, (start, end, surface, term_id) in enumerate(selected):
        chunks.append(source[cursor:start])
        resolution = {"surface_form": source[start:end], "term_id": term_id}
        resolutions.append(resolution)
        if term_id is None:
            raise TranslationError(f"UNKNOWN: {source[start:end]}")
        placeholder = f"__STEGLEX_{term_id}_{index:04d}__"
        chunks.append(placeholder)
        placeholders.append({**resolution, "placeholder": placeholder})
        cursor = end
    chunks.append(source[cursor:])
    return "".join(chunks), placeholders


def translate_protected(text: str) -> str:
    alternatives = "|".join(
        re.escape(value) for value in sorted(WORD_TRANSLATIONS, key=len, reverse=True)
    )
    pattern = re.compile(
        rf"(?<!\w)(?:{alternatives})(?!\w)|{PLACEHOLDER_PATTERN.pattern}",
        re.IGNORECASE,
    )

    def replace(match: re.Match[str]) -> str:
        word = match.group(0)
        if word.startswith("__STEGLEX_"):
            return word
        translated = WORD_TRANSLATIONS[word.casefold()]
        return translated.capitalize() if word[0].isupper() else translated

    return pattern.sub(replace, text)


def verify_placeholders(translated: str, placeholders: list[dict[str, Any]]) -> None:
    expected = [item["placeholder"] for item in placeholders]
    actual = PLACEHOLDER_PATTERN.findall(translated)
    if actual != expected:
        raise TranslationError("PLACEHOLDER_SURVIVAL_FAILED")


def restore(
    translated: str,
    placeholders: list[dict[str, Any]],
    bindings: dict[str, dict[str, Any]],
    target_language: str,
) -> tuple[str, list[dict[str, Any]]]:
    restored_forms: list[dict[str, Any]] = []
    output = translated
    for item in placeholders:
        binding = bindings[item["term_id"]]
        admitted = next(
            (
                form for form in binding.get("language_forms", [])
                if form["language"] == target_language
                and form["source_surface_form"] == item["surface_form"]
            ),
            None,
        )
        surface = admitted["surface_form"] if admitted else binding["canonical_label"]
        output = output.replace(item["placeholder"], surface, 1)
        restored_forms.append({
            "placeholder": item["placeholder"],
            "term_id": item["term_id"],
            "surface_form": surface,
            "source_surface_form": item["surface_form"],
            "restore_basis": "admitted_language_form" if admitted else "canonical_label",
            "admitting_receipt": admitted["admitting_receipt"] if admitted else None,
        })
    return output, restored_forms


def run_pipeline(source_table: dict[str, Any], registry: dict[str, Any]) -> dict[str, Any]:
    forms, bindings = compile_registry(registry)
    original_table = canonical_json(source_table)
    source_digest = digest(original_table)
    output_strings: dict[str, str] = {}
    string_receipts: list[dict[str, Any]] = []
    record_checks: list[bool] = []
    census_checks: list[bool] = []

    for key, entry in source_table["strings"].items():
        source = entry["source"]
        source_hash = digest(source.encode("utf-8"))
        item_receipt: dict[str, Any] = {
            "key": key,
            "class": entry["class"],
            "source_digest": source_hash,
            "resolutions": [],
            "restore_forms": [],
        }
        try:
            if entry["class"] not in {"PROSE", "RECORD"}:
                raise TranslationError("INVALID_CLASS")
            if entry["class"] == "RECORD":
                output = source
                record_equal = source.encode("utf-8") == output.encode("utf-8")
                record_checks.append(record_equal)
                item_receipt["byte_identical"] = record_equal
                item_receipt["output_digest"] = digest(output.encode("utf-8"))
                item_receipt["verification"] = {"record_byte_identical": record_equal}
                output_strings[key] = output
            else:
                if TOKEN_PATTERN.search(source) or SEAL_PATTERN.search(source):
                    raise TranslationError("CLASSIFICATION_REVIEW")
                protected, placeholders = protect(
                    source, forms, registry.get("unbound_surfaces", []), item_receipt["resolutions"]
                )
                translated = translate_protected(protected)
                verify_placeholders(translated, placeholders)
                output, restored_forms = restore(
                    translated, placeholders, bindings, source_table["target_language"]
                )
                item_receipt["restore_forms"] = restored_forms
                source_counts: dict[str, int] = {}
                output_counts: dict[str, int] = {}
                for resolution in item_receipt["resolutions"]:
                    term_id = resolution["term_id"]
                    source_counts[term_id] = source_counts.get(term_id, 0) + 1
                output_forms = [
                    {"surface": surface, "term_id": term_id}
                    for surface, term_id in {
                        (item["surface_form"], item["term_id"]) for item in restored_forms
                    }
                ]
                output_resolutions: list[dict[str, Any]] = []
                protect(output, output_forms, [], output_resolutions)
                for resolution in output_resolutions:
                    term_id = resolution["term_id"]
                    output_counts[term_id] = output_counts.get(term_id, 0) + 1
                census_passed = all(
                    source_counts[term_id] == output_counts.get(term_id, 0)
                    for term_id in source_counts
                )
                item_receipt["governed_term_census"] = [
                    {
                        "term_id": term_id,
                        "source_occurrences": source_counts[term_id],
                        "restored_occurrences": output_counts.get(term_id, 0),
                    }
                    for term_id in sorted(source_counts)
                ]
                item_receipt["output_digest"] = digest(output.encode("utf-8"))
                item_receipt["verification"] = {
                    "placeholders_survived_verbatim": True,
                    "no_placeholder_remains": not PLACEHOLDER_PATTERN.search(output),
                    "governed_term_census_count_equal": census_passed,
                }
                census_checks.append(census_passed)
                if not all(item_receipt["verification"].values()):
                    raise TranslationError("VERIFICATION_FAILED")
                output_strings[key] = output
        except TranslationError as error:
            item_receipt["disposition"] = str(error)
            item_receipt["output_digest"] = None
            item_receipt["verification"] = {"passed": False}
        string_receipts.append(item_receipt)

    unchanged_source_digest = digest(canonical_json(source_table)) == source_digest
    predicates = {
        "no_placeholder_remains": all(not PLACEHOLDER_PATTERN.search(output) for output in output_strings.values()),
        "governed_term_census_count_equal": all(census_checks),
        "record_strings_byte_identical": all(record_checks),
        "source_digest_unchanged": unchanged_source_digest,
    }
    receipt = {
        "receipt_id": "DEMO-TRANSLATION-A1-EN-ES-001",
        "source_digest": source_digest,
        "source_language": source_table["source_language"],
        "target_language": source_table["target_language"],
        "corpus": source_table.get("corpus"),
        "translator_identity": TRANSLATOR,
        "scope": "Proof of concept over the demonstration string set; not live ingress.",
        "language_form_admission_receipts": registry.get("admission_receipts", []),
        "strings": string_receipts,
        "verification": predicates,
    }
    return {
        "artifact": {
            "artifact_id": "DEMO-OUTPUT-A1-EN-ES-001",
            "receipt_id": receipt["receipt_id"],
            "language": source_table["target_language"],
            "strings": output_strings,
        },
        "receipt": receipt,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, default=HERE / "demo_input.json")
    parser.add_argument("--registry", type=Path, default=HERE / "registry.json")
    args = parser.parse_args(argv)
    try:
        source_table = load_json(args.input)
        registry = load_json(args.registry)
        result = run_pipeline(source_table, registry)
    except (OSError, json.JSONDecodeError, KeyError, ValueError) as error:
        print(f"translation demonstration failed: {error}", file=sys.stderr)
        return 1
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

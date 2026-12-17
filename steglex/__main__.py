"""Run the bounded first-form demonstration: python -m steglex."""

import json

from .core import Registry, digest, fold, mint, receipt, search
from .seed import corpus, seeds


def main():
    registry = Registry(seeds())
    sources = corpus()
    before = digest(sources)
    index = fold(registry, sources)
    acts = []
    resolution_at = "2026-12-17T23:01:00Z"

    def record_resolution(result, purpose):
        acts.append(receipt("resolution", resolution_at,
                            "first-form demonstration", governance="demonstration",
                            purpose=purpose, binding_state=result,
                            registry_head=registry.head()))

    for entry in index["entries"]:
        record_resolution(entry["resolution"], "index fold: " + entry["locator"])

    def query(form, scope, current_index):
        result = search(registry, current_index, form, scope)
        record_resolution(result["resolution"], "search")
        return result

    legacy = query("AI", "ecosystem", index)
    vibe = query("Mistral", "ecosystem", index)
    vibe_id = vibe["resolution"]["term_id"]
    lane_entities = sorted({entry["resolution"]["term_id"] for entry in index["entries"]
                            if entry["surface_form"] in ("Vibe", "Mistral")
                            and entry["resolution"]["disposition"] == "RESOLVED"})
    assert lane_entities == [vibe_id]
    seal_id = registry.resolve("stegverse.dualscope-seal/v1", "ecosystem")["term_id"]
    minted = mint(registry, seal_id, "ecosystem")
    refused = mint(registry, seal_id, "ecosystem", "stegverse.dual-scope-seal/v1")
    record_resolution(minted["resolution"], "canonical mint")
    record_resolution(refused["resolution"], "variant mint refusal")
    assert minted["value"] == "stegverse.dualscope-seal/v1"
    assert refused["disposition"] == "NON_CANONICAL"
    assert {"canonical", "historical_label"} <= set(legacy["groups"])

    target = registry.resolve("Task", "lane:Gemini")
    record_resolution(target, "select transition binding")
    change = receipt("vocabulary_change", "2026-12-17T23:02:00Z",
                     "demonstration-only rename of the seed mode",
                     governance="first-form demonstration", proposer="demonstration",
                     term_id=target["term_id"], outgoing="Task", incoming="Task mode")
    registry.transition(target["term_id"], "Task", "Task mode", change)
    after = digest(corpus())
    assert before == after
    resolution_at = "2026-12-17T23:03:00Z"
    new_index = fold(registry, sources, resolution_at)
    for entry in new_index["entries"]:
        record_resolution(entry["resolution"], "post-transition index fold: " + entry["locator"])
    old_search = query("Task", "lane:Gemini", new_index)
    new_search = query("Task mode", "lane:Gemini", new_index)
    assert old_search["groups"] == new_search["groups"]
    assert old_search["groups"]["historical_label"]

    output = {
        "bounds": ("Proof-of-concept demonstration only: specification §7 transcription; "
                   "not live ecosystem ingress or production minting. Independent "
                   "non-author determination remains pending."),
        "seed_admissions": [{"term_id": b["term_id"], "receipt": b["admitting_receipt"]}
                            for b in registry.bindings],
        "fold_before": index["receipt"],
        "legacy_label_search": legacy,
        "same_as_search": vibe,
        "derived_lane_entities": lane_entities,
        "canonical_mint": minted,
        "variant_mint_refusal": refused,
        "vocabulary_change": change,
        "corpus_head_before": before,
        "corpus_head_after": after,
        "fold_after": new_index["receipt"],
        "old_label_search_after": old_search,
        "new_label_search_after": new_search,
        "unresolved_occurrences": [e for e in new_index["entries"]
                                   if e["resolution"]["disposition"] != "RESOLVED"],
        "resolution_receipts": acts,
    }
    print(json.dumps(output, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()

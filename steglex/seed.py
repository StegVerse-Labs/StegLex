"""Seed data transcribed from the first-form specification, not live filings."""

import hashlib
from pathlib import Path

from .core import admission, alias, definition, receipt

AT = "2026-12-17T23:00:00Z"
SPEC = "docs/SPEC__STEGLEX__FIRST__FORM__01.md"
USES = ["read", "search", "mint"]


def seeds():
    bindings = []

    def add(label, scope, meaning, section, **kwargs):
        b = admission(label, scope, definition(USES, ["outside scope", "contradictory use"],
                                             meaning), AT, SPEC + section, **kwargs)
        bindings.append(b)
        return b

    rule = receipt("reported_terminology_transition", "2026-12-03",
                   SPEC + "#7.1 (date only; time not specified)",
                   governance="terminology rule reported in specification",
                   outgoing="AI / Artificial Intelligence", incoming="SI / Super Intelligence")
    prior = {"from": None, "until": "2026-12-03"}
    si = add("SI", "ecosystem", "Use SI for the governed terminology.", "#7.1",
             aliases=[alias("Super Intelligence", "synonym"),
                      alias("AI", "historical_label", effective_interval=prior,
                            transition_receipt=rule, mint=False),
                      alias("Artificial Intelligence", "historical_label",
                            effective_interval=prior, transition_receipt=rule, mint=False)])
    si["history"] = [{"label": a["label"], "effective_interval": prior,
                      "transition_receipt": rule} for a in si["aliases"]
                     if a["class"] == "historical_label"]
    # The specification supplies the date, not the original receipt's time or identifier.
    si["effective_interval"] = {"from": "2026-12-03", "until": None}

    same = receipt("reported_same_as", AT, SPEC + "#7.2",
                   governance="correction reported in specification",
                   labels=["Vibe", "Mistral"])
    vibe = add("Vibe", "ecosystem", "One lane; its provider name is not another lane.",
               "#7.2", aliases=[alias("Mistral", "provider_name",
                                      relation="same_as", relation_receipt=same)])
    vibe["relations"].append({"type": "same_as", "target": vibe["term_id"],
                              "receipt": same, "labels": ["Vibe", "Mistral"]})
    vibe["standing"] = {"verified_access": "reported", "determinations": "outstanding"}
    add("stegverse.dualscope-seal/v1", "ecosystem",
        "Mint the exact canonical seal schema bytes.", "#7.3",
        aliases=[alias("stegverse.dual-scope-seal/v1", "surface_variant", mint=False)])

    lanes = {
        "Gemini": [("Chat", "mode"), ("Task", "mode"), ("Agent", "mode")],
        "ChatGPT": [("Dot", "surface"), ("Chat", "mode"), ("Work", "mode"),
                    ("SOL", "model"), ("Astra", "model")],
        "Claude": [("Chat", "mode"), ("Code", "mode"), ("OPUS", "model"),
                   ("FABLE", "model")],
        "Grok": [("Chat", "mode"), ("Agent", "mode")],
        "Vibe": [("single mode", "mode")],
    }
    for lane, names in lanes.items():
        for label, kind in names:
            suffix = " Model slot remains open." if lane == "Vibe" else ""
            if lane == "Claude":
                suffix = " Either mode may run either model."
            b = add(label, "lane:" + lane, f"{kind} scoped to {lane}." + suffix, "#7.4")
            b["kind"] = kind
    for lane in ("Kimi", "Perplexity"):
        add(lane, "lane:" + lane, "Reserved pending surface availability.",
            "#7.4", reserved=True)
    for label in ("ALLOW", "NON_ALLOW", "NOT_ALLOW", "NOT_DENY", "DENY",
                  "NONCE", "FAIL_CLOSED"):
        effects = {
            "ALLOW": "Permit the crossing.",
            "NON_ALLOW": "Do not permit the crossing.",
            "NOT_ALLOW": "Do not assert permission.",
            "NOT_DENY": "Do not assert denial.",
            "DENY": "Deny the crossing.",
            "NONCE": "Treat the crossing as a nonce disposition.",
            "FAIL_CLOSED": "Refuse the crossing on failure.",
        }
        b = add(label, "ecosystem", effects[label], "#7.5")
        b["kind"] = "schema_constant"
    return bindings


def corpus():
    """Named, bounded transcription of forms in §7; no upstream filing is invented."""
    observations = [
        ("#7.1", "SI", "ecosystem"), ("#7.1", "Super Intelligence", "ecosystem"),
        ("#7.1", "AI", "ecosystem"), ("#7.1", "Artificial Intelligence", "ecosystem"),
        ("#7.2", "Vibe", "ecosystem"), ("#7.2", "Mistral", "ecosystem"),
        ("#7.3", "stegverse.dualscope-seal/v1", "ecosystem"),
        ("#7.3", "stegverse.dual-scope-seal/v1", "ecosystem"),
    ]
    for lane, forms in {
        "Gemini": ["Chat", "Task", "Agent"],
        "ChatGPT": ["Dot", "Chat", "Work", "SOL", "Astra"],
        "Claude": ["Chat", "Code", "OPUS", "FABLE"],
        "Grok": ["Chat", "Agent"],
        "Vibe": ["single mode"],
        "Kimi": ["Kimi"], "Perplexity": ["Perplexity"],
    }.items():
        observations.extend(("#7.4/" + lane, form, "lane:" + lane) for form in forms)
    observations.extend(("#7.5", form, "ecosystem") for form in
                        ("ALLOW", "NON_ALLOW", "NOT_ALLOW", "NOT_DENY",
                         "DENY", "NONCE", "FAIL_CLOSED"))
    return [{"name": "first-form-spec-section-7-transcription",
             "surface": "specification transcription",
             "source": SPEC,
             "source_file_head": "sha256:" + hashlib.sha256(
                 (Path(__file__).resolve().parent.parent / SPEC).read_bytes()).hexdigest(),
             "occurrences": [{"locator": SPEC + location, "form": form, "scope": scope}
                             for location, form, scope in observations]}]

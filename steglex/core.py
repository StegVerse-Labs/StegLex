"""Binding registry and recomputable occurrence fold for the first form."""

import copy
import hashlib
import json


def digest(value):
    data = json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False)
    return "sha256:" + hashlib.sha256(data.encode("utf-8")).hexdigest()


def receipt(kind, at, evidence, **fields):
    if not at or not evidence or not fields.get("governance"):
        raise ValueError("a receipt requires time, governance and evidence")
    body = {"kind": kind, "at": at, "evidence": evidence, **fields}
    return {"id": digest(body), **body}


def valid_receipt(act):
    return (isinstance(act, dict) and bool(act.get("id")) and bool(act.get("kind"))
            and bool(act.get("at")) and bool(act.get("governance")) and bool(act.get("evidence"))
            and act["id"] == digest({k: v for k, v in act.items() if k != "id"}))


def admission(label, scope, definition, at, evidence, aliases=(), version="1",
              reserved=False, history=()):
    """Create an admission-derived identity; later label changes cannot alter it."""
    act = receipt("seed_admission", at, evidence, governance="first-form demonstration",
                  proposer="first-form seed", label=label, scope=scope)
    content = {
        "canonical_label": label, "scope": scope, "definition": definition,
        "aliases": list(aliases), "version": version, "reserved": reserved,
        "history": list(history), "admitting_receipt": act,
    }
    return {
        "term_id": "term:" + digest(content),
        "admission_content": copy.deepcopy(content),
        **content,
        "relations": [],
        "effective_interval": {"from": at, "until": None},
        "provenance": {"first_filed_occurrence": evidence,
                       "introduced_by": act["id"], "predecessor": None},
    }


def alias(label, alias_class, **extra):
    return {"label": label, "class": alias_class, **extra}


def definition(permits, refuses, produces):
    return {"permits": permits, "refuses": refuses, "produces": produces}


class Registry:
    def __init__(self, bindings):
        self.bindings = copy.deepcopy(bindings)
        for b in self.bindings:
            required = ("term_id", "admission_content", "canonical_label", "definition", "aliases", "relations",
                        "scope", "effective_interval", "admitting_receipt", "provenance",
                        "version", "reserved", "history")
            if any(k not in b for k in required) or not all(
                    b[k] for k in ("term_id", "canonical_label", "scope",
                                    "admitting_receipt", "provenance", "version")):
                raise ValueError("incomplete binding")
            if b["term_id"] != "term:" + digest(b["admission_content"]):
                raise ValueError("TermID does not match admission content")
            if (not all(b["definition"].get(k) for k in ("permits", "refuses", "produces"))
                    or not b["effective_interval"].get("from")
                    or "until" not in b["effective_interval"]):
                raise ValueError("incomplete binding definition or interval")
            act = b["admitting_receipt"]
            if not valid_receipt(act):
                raise ValueError("invalid admitting receipt")
            classes = {"synonym", "historical_label", "provider_name", "abbreviation",
                       "translation", "code_identifier", "schema_constant", "surface_variant"}
            for a in b["aliases"]:
                if (not a.get("label") or a.get("class") not in classes
                        or (a["class"] == "translation" and not a.get("language"))):
                    raise ValueError("invalid alias")
            for edge in b["relations"]:
                if (edge.get("type") not in {"same_as", "narrower_than", "broader_than",
                                             "part_of", "supersedes", "superseded_by",
                                             "scoped_to"}
                        or not edge.get("target") or not valid_receipt(edge.get("receipt"))):
                    raise ValueError("invalid relation")
        ids = [b["term_id"] for b in self.bindings]
        if len(ids) != len(set(ids)):
            raise ValueError("duplicate TermID")
        if any(edge["target"] not in ids for b in self.bindings for edge in b["relations"]):
            raise ValueError("relation target not in registry")

    def by_id(self, term_id):
        for binding in self.bindings:
            if binding["term_id"] == term_id:
                return binding
        raise ValueError("UNKNOWN_TERM_ID: " + str(term_id))

    def head(self):
        return digest(self.bindings)

    def resolve(self, form, scope, purpose="read"):
        matches = []
        outside = []
        for binding in self.bindings:
            forms = [binding["canonical_label"]] + [a["label"] for a in binding["aliases"]]
            if form in forms:
                (matches if binding["scope"] == "ecosystem" or binding["scope"] == scope
                 else outside).append(binding)
        if not matches:
            if outside:
                return {"disposition": "INCOHERENT", "form": form,
                        "competing_term_ids": [b["term_id"] for b in outside],
                        "constraint": "binding is outside the requested scope"}
            return {"disposition": "UNKNOWN", "form": form}
        if len(matches) > 1:
            return {"disposition": "UNRESOLVED_AMBIGUOUS", "form": form,
                    "competing_term_ids": [b["term_id"] for b in matches]}
        b = matches[0]
        result = {"form": form, "term_id": b["term_id"],
                  "canonical_label": b["canonical_label"],
                  "effective_interval": copy.deepcopy(b["effective_interval"])}
        if b["reserved"]:
            return {"disposition": "UNRESOLVED_RESERVED", **result}
        if purpose not in b["definition"]["permits"]:
            return {"disposition": "INCOHERENT", **result,
                    "constraint": "purpose is not permitted by the binding"}
        return {"disposition": "RESOLVED", **result}

    def transition(self, term_id, outgoing, incoming, act):
        b = self.by_id(term_id)
        if (not incoming or outgoing != b["canonical_label"] or incoming == outgoing
                or not act.get("id") or not act.get("governance") or not act.get("evidence")
                or act.get("kind") != "vocabulary_change"
                or act.get("term_id") != term_id or act.get("outgoing") != outgoing
                or act.get("incoming") != incoming
                or act["id"] != digest({k: v for k, v in act.items() if k != "id"})
                or not act.get("at") or act["at"] <= b["effective_interval"]["from"]):
            raise ValueError("invalid vocabulary transition")
        # A canonical label cannot simultaneously name another binding in scope.
        for other in self.bindings:
            if (other["term_id"] != term_id and
                    (other["scope"] == b["scope"] or "ecosystem" in (other["scope"], b["scope"]))):
                if incoming == other["canonical_label"] or incoming in [a["label"] for a in other["aliases"]]:
                    raise ValueError("incoming label already bound in scope")
        interval = {"from": b["effective_interval"]["from"], "until": act["at"]}
        b["history"].append({"label": outgoing, "effective_interval": interval,
                             "transition_receipt": copy.deepcopy(act)})
        b["aliases"] = [a for a in b["aliases"] if a["label"] != incoming]
        b["aliases"].append(alias(outgoing, "historical_label",
                                  effective_interval=interval,
                                  transition_receipt=copy.deepcopy(act), mint=False))
        b["canonical_label"] = incoming
        b["effective_interval"] = {"from": act["at"], "until": None}


def fold(registry, sources, at="2026-12-17T23:01:00Z"):
    """Recompute entries from source occurrences; retain all unresolved inputs."""
    entries = []
    for source in sources:
        for occurrence in source["occurrences"]:
            result = registry.resolve(occurrence["form"], occurrence["scope"])
            entries.append({"source_surface": source["surface"],
                            "locator": occurrence["locator"],
                            "surface_form": occurrence["form"],
                            "scope": occurrence["scope"], "resolution": result})
    return {"entries": entries,
            "receipt": receipt("index_fold", at,
                               "recompute from named first-form sources",
                               governance="first-form demonstration",
                               registry_head=registry.head(),
                               source_heads={s["name"]: digest(s) for s in sources},
                               source_file_heads={s["source"]: s["source_file_head"]
                                                  for s in sources})}


def search(registry, index, form, scope):
    if index["receipt"]["registry_head"] != registry.head():
        raise ValueError("index is stale for this registry")
    result = registry.resolve(form, scope, "search")
    if result["disposition"] != "RESOLVED":
        return {"resolution": result, "groups": {}}
    binding = registry.by_id(result["term_id"])
    groups = {}
    for entry in index["entries"]:
        if entry["resolution"].get("term_id") != binding["term_id"]:
            continue
        label = entry["surface_form"]
        details = next((a for a in binding["aliases"] if a["label"] == label), None)
        group = "canonical" if label == binding["canonical_label"] else (
            details["class"] if details else "unresolved")
        ref = copy.deepcopy(entry)
        if details:
            ref["alias"] = copy.deepcopy(details)
        else:
            ref["effective_interval"] = copy.deepcopy(binding["effective_interval"])
        groups.setdefault(group, []).append(ref)
    return {"resolution": result, "groups": groups,
            "relations": copy.deepcopy(binding["relations"]),
            "index_receipt": copy.deepcopy(index["receipt"])}


def mint(registry, term_id, scope, presented=None):
    try:
        b = registry.by_id(term_id)
    except ValueError:
        return {"disposition": "UNKNOWN_TERM_ID", "term_id": term_id}
    form = b["canonical_label"] if presented is None else presented
    result = registry.resolve(form, scope, "mint")
    if result["disposition"] != "RESOLVED":
        return {"disposition": "REFUSED", "resolution": result}
    if result["term_id"] != term_id or form != b["canonical_label"]:
        return {"disposition": "NON_CANONICAL", "term_id": term_id,
                "presented": form, "canonical_label": b["canonical_label"],
                "resolution": result}
    return {"disposition": "MINTED", "term_id": term_id, "value": b["canonical_label"],
            "resolution": result}

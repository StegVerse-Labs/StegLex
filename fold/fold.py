"""StegLex completeness fold, first executed form (Muse lane, 2026-12-18).

Round trip over each corpus resource (the StegLearn lesson string tables):
DECODE the native (en) string against the admitted table via the pipeline's
own protect(); RE-ENCODE by checking the aligned foreign texts against the
table's admitted forms (or the canonical label, which carries over where no
language form stands admitted). Every divergence is named and located.
Candidate rows are harvested from the corpus as proposals only.
"""
import importlib.util, json, re, sys
from collections import Counter, defaultdict
from pathlib import Path

REPO = Path('/tmp/steglex-main')
spec = importlib.util.spec_from_file_location('tfdemo', REPO / 'translation/first_form/demo.py')
demo = importlib.util.module_from_spec(spec); spec.loader.exec_module(demo)

registry = json.loads((REPO / 'translation/first_form/registry.json').read_text())
forms, term_ids = demo.compile_registry(registry)
unbound = registry.get('unbound_surfaces', [])
admitted_forms = {}   # (term_id, lang) -> surface_form
for b in registry['bindings']:
    for lf in b.get('language_forms', []):
        admitted_forms[(b['term_id'], lf['language'])] = lf['surface_form']

CORPUS = Path.home() / 'workspace/steglex-corpus-carriage/corpus'
LANGS = ['mr', 'es', 'fr', 'it', 'nl', 'ja']
STOP = set('the a an and or of to in is are was were be been it its this that these those as at by for with from on not no do does did have has had can could will would should may might than then so such into about over under between through during before after each other more most many much own same only also just'.split())

tot = Counter(); per_lesson = {}
missing_rows = Counter()       # (term_id, lang, kind)
abort_reasons = Counter()
exercised = Counter()          # governed surfaces exercised (bound hits)
candidate = Counter()          # proposed vocabulary from corpus prose
examples = defaultdict(list)

for path in sorted(CORPUS.glob('*.json')):
    lesson = json.loads(path.read_text())
    strings = lesson.get('strings') or []
    L = Counter(); per_lesson[lesson.get('page', path.stem)] = L
    for entry in strings:
        if not isinstance(entry, dict) or 'en' not in entry:
            continue
        en = entry['en']; tot['strings'] += 1; L['strings'] += 1
        # candidate harvest from native prose
        for tok in re.findall(r"[A-Za-z][A-Za-z\-']+", en):
            w = tok.strip("-'").lower()
            if len(w) > 2 and w not in STOP:
                candidate[w] += 1
        resolutions = []
        try:
            protected, placeholders = demo.protect(en, forms, unbound, resolutions)
        except demo.TranslationError as e:
            tot['abort'] += 1; L['abort'] += 1
            abort_reasons[str(e).split(':')[0]] += 1
            if len(examples['abort']) < 6:
                examples['abort'].append((lesson.get('page'), str(e), en[:90]))
            continue
        if placeholders:
            tot['protected'] += 1; L['protected'] += 1
        else:
            tot['no_governed'] += 1; L['no_governed'] += 1
        for ph in placeholders:
            exercised[ph['term_id']] += 1
            tid = ph['term_id']; binding = term_ids[tid]
            for lang in LANGS:
                foreign = entry.get(lang)
                if not foreign:
                    continue
                tot[f'checks_{lang}'] += 1
                adm = admitted_forms.get((tid, lang))
                if adm:
                    if adm in foreign:
                        tot[f'present_{lang}'] += 1
                    else:
                        missing_rows[(tid, lang, 'admitted_form_absent')] += 1
                        if len(examples['absent']) < 6:
                            examples['absent'].append((tid, lang, adm, foreign[:90]))
                else:
                    if binding['canonical_label'] in foreign:
                        tot[f'carried_{lang}'] += 1
                    else:
                        missing_rows[(tid, lang, 'no_admitted_form_and_label_not_carried')] += 1
                        if len(examples['notcarried']) < 8:
                            examples['notcarried'].append((tid, lang, binding['canonical_label'], foreign[:90]))

bound_surfaces = {f['surface'].casefold() for f in forms} | {u.casefold() for u in unbound}
candidates = [(w, c) for w, c in candidate.most_common(400) if w not in bound_surfaces]
report = {
    'totals': dict(tot), 'abort_reasons': dict(abort_reasons),
    'exercised_terms': dict(exercised),
    'missing_rows': [{'term': t, 'lang': l, 'kind': k, 'count': c} for (t, l, k), c in missing_rows.most_common()],
    'lessons': {k: dict(v) for k, v in per_lesson.items()},
    'candidate_rows_top': candidates[:60],
    'examples': {k: v for k, v in examples.items()},
}
Path.home().joinpath('workspace/steglex-build/REPORT.json').write_text(json.dumps(report, indent=1, ensure_ascii=False))
print('strings:', tot['strings'], '| protected:', tot['protected'], '| no governed forms:', tot['no_governed'], '| ABORT:', tot['abort'], dict(abort_reasons))
print('exercised terms:', dict(exercised))
for lang in LANGS:
    print(f"{lang}: checks {tot[f'checks_{lang}']} | admitted present {tot[f'present_{lang}']} | label carried {tot[f'carried_{lang}']}")
print('missing row kinds:', sum(missing_rows.values()), 'distinct:', len(missing_rows))

"""StegLex lexicon build 01 (Muse lane, 2026-12-18), voter v2.

Implements SPEC__STEGLEX__LEXICON__DEVELOPMENT__01: harvest candidates with
aligned evidence, admit individually receipted rows where the evidence
stands, emit the completeness determination as a fold. Voter v2 cures the
first run's defects: per-language stopwords, stem-group voting (inflections
vote together), a collision rule (one surface form serves one TermID per
language; the stronger claim wins), and Japanese particle trimming.
"""
import hashlib, importlib.util, json, re
from collections import Counter, defaultdict
from pathlib import Path

REPO = Path('/tmp/steglex-main')
OUT = Path.home() / 'workspace/steglex-build/lexicon01'
CORPUS = Path.home() / 'workspace/steglex-corpus-carriage/corpus'
LANGS = ['mr', 'es', 'fr', 'it', 'nl', 'ja']
BUILD = 'LEXICON-BUILD-01'
CORPUS_COMMIT = '5a11de2e'
FOLD_PRIOR = '20b928da'

spec = importlib.util.spec_from_file_location('tfdemo', REPO / 'translation/first_form/demo.py')
demo = importlib.util.module_from_spec(spec); spec.loader.exec_module(demo)

SINGLES = ['record','pair','chain','act','receipt','hash','anchor','segment','crossing','key',
           'standing','entry','state','evidence','rule','table','path','witness','vault','seal',
           'fold','genesis','lane','chamber','governance','escrow','settlement','attestation',
           'projection','fork','rejoin']
PHRASES = ['anchor chain','receipt chain','state transition']
CANDIDATES = SINGLES + PHRASES

STOP = {
 'es': set('el la los las de del en y o un una unos unas que es son con por para al lo su sus se no como este esta esto estos estas ese esa eso cuando donde quien cual también ya muy sin sobre entre hasta desde le les me te nos mi tu está están'.split()),
 'fr': set("le la les de des du un une et est sont en au aux ce cette ces qui que dans par pour sur avec sans plus ne pas se sa son ses leur leurs même aussi comme tout toute tous toutes il elle ils elles on nous vous y à d l j n s t c qu".split()),
 'it': set('il lo la i gli le di che e è sono un una uno in con su per tra fra a da nel nella del della dei delle questo questa questi queste non si più anche come dove quando quale chi ma o ne ci vi'.split()),
 'nl': set('de het een van en in op te dat die dit deze aan bij met voor door over onder tussen zijn is was waren wordt worden niet ook als dan nog wel maar of er zij hij wij u ik je'.split()),
 'mr': set('ani madhe chya cha chi la na hi he te tya tyachya ticha tiche tyanchya amchya tumchya yachya nahit nahi aahe aahet hota hoti karan mhanje konta konti kasa kashi jevha tevha ithe tithe var khali samor mage pudhe baher aat'.split()),
 'ja': set(),
}
def term_id(label): return 'TERM-' + label.upper().replace(' ', '-')
def pat(label):
    esc = re.escape(label)
    if ' ' not in label: esc += r's?'
    return re.compile(rf'(?<!\w){esc}(?!\w)', re.IGNORECASE)
def tokens(text): return [t for t in re.findall(r'[^\W\d_]+', text.lower(), flags=re.UNICODE) if len(t) >= 3]
def stem(tok): return tok[:5] if len(tok) > 5 else tok

lessons, all_strings = [], []
for path in sorted(CORPUS.glob('*.json')):
    d = json.loads(path.read_text())
    entries = [e for e in (d.get('strings') or []) if isinstance(e, dict) and 'en' in e]
    lessons.append((d.get('page', path.stem), entries))
    for e in entries: all_strings.append((d.get('page', path.stem), e))

harvest = {}
for label in CANDIDATES:
    p = pat(label); occ = 0; occ_pages = Counter(); variants = Counter(); definition = None
    for page, e in all_strings:
        ms = p.findall(e['en'])
        if ms:
            occ += len(ms); occ_pages[page] += len(ms)
            for m in p.finditer(e['en']): variants[m.group(0)] += 1
            if definition is None:
                for sent in re.split(r'(?<=[.!?])\s+', e['en']):
                    if p.search(sent) and re.search(r'\b(is|are|means|:)\b', sent):
                        definition = sent.strip()[:220]; break
    harvest[label] = {'occurrences': occ, 'sources': dict(occ_pages), 'variants': dict(variants), 'definition_evidence': definition}

def ranked_forms(label, lang):
    """Ranked candidate forms for (term, lang): stem groups vote together."""
    p = pat(label)
    tp = [e[lang] for _, e in all_strings if e.get(lang) and p.search(e['en'])]
    bp = [e[lang] for _, e in all_strings if e.get(lang) and not p.search(e['en'])]
    if len(tp) < 4: return [], {'pairs': len(tp)}
    if lang == 'ja':
        def sub_sets(t): return {t[i:i+n] for n in (2,3,4,5,6,7) for i in range(len(t)-n+1)}
        tc = Counter(); 
        for t in tp: tc.update(sub_sets(t))
        bsets = [sub_sets(t) for t in bp]
        out = []
        for s, c in tc.items():
            if c < 4: continue
            sup = c / len(tp); base = sum(1 for bs in bsets if s in bs) / max(len(bp), 1)
            if sup >= 0.5 and base <= 0.10:
                form = s.strip('のはがをにへとも・、')
                if len(form) >= 2: out.append((form, sup, base, c))
        out.sort(key=lambda x: (-len(x[0]), -x[1]))
        seen, ranked = set(), []
        for f, sup, base, c in out:
            if f not in seen: seen.add(f); ranked.append({'form': f, 'support': round(sup,3), 'base_rate': round(base,3), 'count': c, 'pairs': len(tp)})
        return ranked[:4], {'pairs': len(tp)}
    tg, bg = defaultdict(Counter), Counter()
    tsets, bsets = [], []
    for t in tp:
        st = {stem(w) for w in tokens(t) if w not in STOP[lang]}
        tsets.append(st)
        for w in tokens(t):
            if w not in STOP[lang]: tg[stem(w)][w] += 1
    for t in bp: bsets.append({stem(w) for w in tokens(t) if w not in STOP[lang]})
    ranked = []
    for st, forms in tg.items():
        c = sum(1 for s in tsets if st in s)
        sup = c / len(tp); base = sum(1 for s in bsets if st in s) / max(len(bp), 1)
        if c >= 4 and sup >= 0.30 and base <= sup / 3:
            form = forms.most_common(1)[0][0]
            ranked.append({'form': form, 'support': round(sup,3), 'base_rate': round(base,3), 'count': c, 'pairs': len(tp), 'variants': dict(forms)})
    ranked.sort(key=lambda r: (-r['support'], -len(r['form'])))
    return ranked[:4], {'pairs': len(tp)}

ranked = {label: {lang: ranked_forms(label, lang) for lang in LANGS} for label in CANDIDATES}
# collision resolution per language: strongest claim wins the form
assigned = {label: {} for label in CANDIDATES}
for lang in LANGS:
    claims = []
    for label in CANDIDATES:
        for r in ranked[label][lang][0]:
            claims.append((-r['support'], label, r))
    claims.sort(key=lambda x: x[0])
    taken = {}
    for _, label, r in claims:
        if label in assigned and lang in assigned[label]: continue
        if r['form'] in taken: continue
        taken[r['form']] = label
        assigned[label][lang] = r

registry = json.loads((REPO / 'translation/first_form/registry.json').read_text())
reg_before = hashlib.sha256((REPO / 'translation/first_form/registry.json').read_bytes()).hexdigest()
existing_ids = {b['term_id'] for b in registry['bindings']}
new_bindings, receipts, cand_records = [], [], []
admitted = refused = 0
for label in CANDIDATES:
    tid = term_id(label); h = harvest[label]
    native_ok = h['occurrences'] >= 5 and tid not in existing_ids
    aliases = sorted({v for v, c in h['variants'].items() if v != label and c >= 2})
    lang_forms = []
    if native_ok and ' ' not in label:
        for lang in LANGS:
            r = assigned[label].get(lang)
            if r:
                rid = f'LEX01-ADMISSION-{tid[5:]}-{lang.upper()}-001'
                lang_forms.append({'language': lang, 'surface_form': r['form'], 'source_surface_form': label,
                                   'class': 'translation', 'admitting_receipt': rid})
                receipts.append({'receipt_id': rid, 'term_id': tid, 'language': lang, 'surface_form': r['form'],
                                 'class': 'translation',
                                 'scope': f'{BUILD}; evidence: aligned corpus@{CORPUS_COMMIT}, form in {r["count"]} of {r["pairs"]} aligned strings carrying the term (support {r["support"]}), base rate {r["base_rate"]}; voter v2 (stopwords, stem groups, collision rule); method fold@{FOLD_PRIOR}'})
    status = 'PROPOSED'
    if native_ok:
        status = 'ADMITTED'; admitted += 1
        rid = f'LEX01-ADMISSION-{tid[5:]}-EN-001'
        receipts.append({'receipt_id': rid, 'term_id': tid, 'language': 'en', 'surface_form': label,
                         'class': 'canonical',
                         'scope': f'{BUILD}; evidence: aligned corpus@{CORPUS_COMMIT}, {h["occurrences"]} occurrences across {len(h["sources"])} lessons; harvest fold@{FOLD_PRIOR}'})
        b = {'term_id': tid, 'canonical_label': label, 'aliases': aliases}
        if lang_forms: b['language_forms'] = lang_forms
        new_bindings.append(b)
    else: refused += 1
    cand_records.append({'term_id': tid, 'canonical_label': label, 'status': status,
                         'occurrences': h['occurrences'], 'sources': h['sources'], 'variants': h['variants'],
                         'aliases_proposed': aliases, 'definition_evidence': h['definition_evidence'],
                         'language_form_votes': {lang: ranked[label][lang][0] for lang in LANGS},
                         'language_forms_admitted': [f['language'] + ':' + f['surface_form'] for f in lang_forms]})

registry['bindings'].extend(new_bindings)
registry['unbound_surfaces'] = [u for u in registry.get('unbound_surfaces', [])
                                if term_id(u) not in {b['term_id'] for b in new_bindings}]
registry['admission_receipts'].extend(receipts)
new_reg_bytes = json.dumps(registry, indent=1, ensure_ascii=False).encode()
reg_after = hashlib.sha256(new_reg_bytes).hexdigest()
(OUT / 'registry.json').write_bytes(new_reg_bytes)
demo.compile_registry(registry)

cand_pats = {label: pat(label) for label in CANDIDATES}
bound_ids = {b['term_id'] for b in registry['bindings']}
admitted_form_keys = set(); label_of = {}
for b in registry['bindings']:
    label_of[b['term_id']] = b['canonical_label']
    for lf in b.get('language_forms', []): admitted_form_keys.add((b['term_id'], lf['language'], lf['source_surface_form']))
det_lessons = {}; rollup = {lang: Counter() for lang in LANGS}
unbound_census = Counter(); form_gaps = Counter()
for page, entries in lessons:
    det_lessons[page] = {}
    for lang in ['en'] + LANGS:
        total = fully = trans = 0; gaps = Counter()
        for e in entries:
            en = e['en']; total += 1
            present = [l for l in CANDIDATES if cand_pats[l].search(en)]
            unbound_here = [l for l in present if term_id(l) not in bound_ids]
            if lang == 'en':
                for u in unbound_here: unbound_census[u] += 1
            if unbound_here:
                for u in unbound_here: gaps[f'unbound:{u}'] += 1
                continue
            fully += 1
            if lang == 'en': trans += 1; continue
            foreign = e.get(lang); ok = True
            if foreign is not None:
                for label in present:
                    tid = term_id(label)
                    if tid not in bound_ids: continue
                    surfaces = {m.group(0) for m in cand_pats[label].finditer(en)}
                    has_form = any((tid, lang, s) in admitted_form_keys for s in surfaces)
                    if not has_form and label_of[tid] not in foreign:
                        ok = False; gaps[f'form_gap:{tid}'] += 1; form_gaps[(tid, lang)] += 1
            if ok: trans += 1
        det_lessons[page][lang] = {'strings': total, 'fully_bound': fully, 'translatable': trans, 'gaps': dict(gaps)}
        if lang != 'en':
            rollup[lang]['lessons'] += 1
            if total and trans == total: rollup[lang]['lessons_fully_translatable'] += 1
            rollup[lang]['strings'] += total; rollup[lang]['translatable'] += trans

manifest_digest = hashlib.sha256((CORPUS.parent / 'MANIFEST.json').read_bytes()).hexdigest()
(OUT / 'DETERMINATION.json').write_text(json.dumps({'lessons': det_lessons, 'rollup': {l: dict(rollup[l]) for l in LANGS},
    'unbound_census': unbound_census.most_common(), 'form_gaps': [{'term': t, 'lang': l, 'count': c} for (t, l), c in form_gaps.most_common()]}, indent=1, ensure_ascii=False))
(OUT / 'candidates.json').write_text(json.dumps({'build': BUILD, 'candidates': cand_records}, indent=1, ensure_ascii=False))
fold_receipt = {'build': BUILD, 'corpus_commit': CORPUS_COMMIT, 'corpus_manifest_sha256': manifest_digest,
                'registry_head_before': reg_before, 'registry_head_after': reg_after,
                'candidates_proposed': len(CANDIDATES), 'admitted_native': admitted, 'left_proposed': refused,
                'language_forms_admitted': sum(len(b.get('language_forms', [])) for b in new_bindings),
                'admission_receipts_issued': len(receipts)}
(OUT / 'FOLD__RECEIPT.json').write_text(json.dumps(fold_receipt, indent=1))
print(json.dumps(fold_receipt, indent=1))
print('rollup:', {l: dict(rollup[l]) for l in LANGS})
print('unbound census:', unbound_census.most_common())
for label in ('chain','anchor','receipt','record','standing','pair','fork'):
    x = next(y for y in cand_records if y['canonical_label'] == label)
    print(label, '->', x['language_forms_admitted'])

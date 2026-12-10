"""Evaluate JP-EPI-TAG v0.2 model runs (step17).
Compares models pairwise (outbreak, record types, extent), against rule-based
Honjo tags (step16/honjo_tags_v0.1.jsonl) and against Claude's hand tags of
pox passages (step16/pox_handtags_v0.1.jsonl). Writes step17/v02_eval_v0.1.json.
v0.1 2026-12-10
"""
import json, glob, os, itertools, collections
B = '/mnt/project-files/terms/'
runs = {}
for f in sorted(glob.glob(B + 'step17/tags_v02_*.jsonl')):
    slug = os.path.basename(f)[9:-6]
    rs = {}
    for l in open(f):
        r = json.loads(l)
        if r.get('parse_ok') and isinstance(r.get('tags'), dict):
            rs[r['eid']] = r
    runs[slug] = rs
short = {s: s.split('_')[1] if '_' in s else s for s in runs}
OB = lambda t: {'yes': 'Y', 'implied': 'Y', 'no': 'N', 'unclear': 'U'}.get(t.get('outbreak'), 'U')
RT = ['A_emergency', 'B_posthoc', 'rite', 'forecast', 'personal', 'not_illness', 'report', 'era_change']

def kappa(pairs):
    n = len(pairs)
    if not n: return None
    po = sum(a == b for a, b in pairs) / n
    ca = collections.Counter(a for a, _ in pairs); cb = collections.Counter(b for _, b in pairs)
    pe = sum(ca[k] * cb[k] for k in set(ca) | set(cb)) / n / n
    return round((po - pe) / (1 - pe), 3) if pe < 1 else None

out = {'runs': {s: len(r) for s, r in runs.items()}, 'pairwise': {}, 'vs_rules': {}, 'vs_hand': {}}
# grounding
out['grounded'] = {s: round(sum(not r['grounding_issues'] for r in rs.values()) / len(rs), 4) for s, rs in runs.items()}
out['cost_usd'] = {s: round(sum((r.get('usage') or {}).get('cost', 0) for r in rs.values()), 3) for s, rs in runs.items()}
for a, b in itertools.combinations(runs, 2):
    common = sorted(set(runs[a]) & set(runs[b]))
    d = {'n': len(common)}
    p = [(OB(runs[a][e]['tags']), OB(runs[b][e]['tags'])) for e in common]
    d['outbreak_agree'] = round(sum(x == y for x, y in p) / len(p), 3); d['outbreak_kappa'] = kappa(p)
    for t in RT:
        q = [((t in (runs[a][e]['tags'].get('record_types') or [])), (t in (runs[b][e]['tags'].get('record_types') or []))) for e in common]
        d['rt_' + t] = {'agree': round(sum(x == y for x, y in q) / len(q), 3), 'kappa': kappa(q),
                        'n_a': sum(x for x, _ in q), 'n_b': sum(y for _, y in q)}
    q = [(runs[a][e]['tags'].get('extent'), runs[b][e]['tags'].get('extent')) for e in common]
    d['extent_agree'] = round(sum(x == y for x, y in q) / len(q), 3); d['extent_kappa'] = kappa(q)
    out['pairwise'][short[a] + '_vs_' + short[b]] = d
# rules
rules = {json.loads(l)['eid']: json.loads(l) for l in open(B + 'step16/honjo_tags_v0.1.jsonl')}
for s, rs in runs.items():
    common = sorted(set(rs) & set(rules)); d = {'n': len(common)}
    for t in ['A_emergency', 'B_posthoc', 'forecast']:
        q = [(t in (rules[e].get('record_type') or []), t in (rs[e]['tags'].get('record_types') or [])) for e in common]
        d[t] = {'agree': round(sum(x == y for x, y in q) / len(q), 3), 'kappa': kappa(q),
                'rules': sum(x for x, _ in q), 'model': sum(y for _, y in q), 'both': sum(x and y for x, y in q)}
    out['vs_rules'][short[s]] = d
# hand tags (pox) - only passages present in the model pool
hand = {json.loads(l)['eid']: json.loads(l) for l in open(B + 'step16/pox_handtags_v0.1.jsonl')}
HOB = {'y': 'Y', 'i': 'Y', 'n': 'N'}
HRT = {'A': 'A_emergency', 'B': 'B_posthoc', 'R': 'rite', 'F': 'forecast', 'P': 'personal', 'N': 'not_illness', 'Rep': 'report'}
for s, rs in runs.items():
    common = sorted(set(rs) & set(hand)); d = {'n': len(common), 'hand_total': len(hand)}
    if not common: out['vs_hand'][short[s]] = d; continue
    p = [(HOB.get(hand[e]['outbreak'], 'U'), OB(rs[e]['tags'])) for e in common]
    d['outbreak_agree'] = round(sum(x == y for x, y in p) / len(p), 3); d['outbreak_kappa'] = kappa(p)
    d['confusion'] = dict(collections.Counter(f'{x}->{y}' for x, y in p))
    for k, t in HRT.items():
        q = [(k in hand[e]['record_type'], t in (rs[e]['tags'].get('record_types') or [])) for e in common]
        d['rt_' + t] = {'agree': round(sum(x == y for x, y in q) / len(q), 3), 'kappa': kappa(q),
                        'hand': sum(x for x, _ in q), 'model': sum(y for _, y in q)}
    # sense: does model call pox-words a pox/eruptive sense?
    pox = [e for e in common if hand[e]['sense'] == 'pox']
    d['pox_passages_with_who'] = sum(bool(rs[e]['tags'].get('who_fell_ill')) for e in pox)
    d['pox_passages_with_symptoms'] = sum(bool(rs[e]['tags'].get('symptoms')) for e in pox)
    d['pox_passages_with_popular_name'] = sum(bool(rs[e]['tags'].get('popular_name')) for e in pox)
    d['n_pox_hand'] = len(pox)
    out['vs_hand'][short[s]] = d
json.dump(out, open(B + 'step17/v02_eval_v0.1.json', 'w'), ensure_ascii=False, indent=1)
print(json.dumps(out, ensure_ascii=False, indent=1)[:6000])

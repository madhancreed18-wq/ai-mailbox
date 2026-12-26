"""Pre-upload script score for Factory Decode Tamil.

usage: python3 evals/score_video.py ROUND_DIR [--judge judge.json]
ROUND_DIR holds train/<id>.txt and test/<id>.txt. judge.json = {"<id>": {"hook":0-10,"pacing":0-10,"clarity":0-10}}
Each dimension = 0.4 * deterministic rule score + 0.6 * judge score (rubric in evals/rubric.md).
Composite = mean of the three dimensions. Word count is reported; only < 450 words is penalised.
"""
import sys, re, json, glob, os

FAULT = ['fault', 'nikkudhu', 'nikkala', 'trip', 'alarm', 'error', 'varala', 'odala', 'prachanai', 'slow', 'stop', 'damage', 'kedudhu', 'maarudhu', 'zero', 'overfill', 'keezha', 'red light', 'timeout']
AGENDA = ['paappom', 'indha video', 'pona video', 'next video', 'adutha video', 'inniki naama', 'paakkalaam', 'inniki ']


def sents(t):
    return [s for s in re.split(r'(?<=[.?!])\s+', t.replace('\n', ' ').strip()) if s]


def rules(t):
    w = t.split(); n = len(w); S = sents(t); first60 = ' '.join(w[:60]).lower()
    hook = (4 if any(f in first60 for f in FAULT) else 0) + (3 if not any(a in t.lower() for a in AGENDA) else 0) + (3 if len(S[0].split()) <= 10 else 0)
    lens = [len(s.split()) for s in S]; avg = sum(lens) / len(lens)
    body = t.split('Ungalukku oru problem')[0]
    qa = sum(1 for s in sents(body) if s.endswith('?'))
    pacing = (4 if avg <= 10 else 3 if avg <= 12 else 2 if avg <= 14 else 0) + (2 if sum(l > 18 for l in lens) / len(lens) < .05 else 0) \
        + (2 if qa == 0 else 0) + (2 if 'Summary.' in t and 'Ungalukku oru problem' in t else 0)
    paras = [p for p in t.split('\n\n') if p.strip()]
    clarity = (4 if not re.search(r'[<\[]', t) else 0) + (3 if n >= 450 else 0) + (3 if max(len(p.split()) for p in paras) <= 70 else 0)
    return {'hook': hook, 'pacing': pacing, 'clarity': clarity, 'words': n, 'avg_sent': round(avg, 1), 'qa': qa}


def main():
    d = sys.argv[1]; jf = sys.argv[sys.argv.index('--judge') + 1] if '--judge' in sys.argv else os.path.join(d, 'judge.json')
    J = json.load(open(jf)) if os.path.exists(jf) else {}
    out = {}
    for split in ('train', 'test'):
        rows = []
        for f in sorted(glob.glob(f'{d}/{split}/*.txt')):
            i = os.path.basename(f)[:-4]; r = rules(open(f).read()); j = J.get(i, {})
            dims = {k: round(.4 * r[k] + .6 * j.get(k, 0), 2) for k in ('hook', 'pacing', 'clarity')}
            comp = round(sum(dims.values()) / 3, 2)
            rows.append({'id': i, **dims, 'composite': comp, 'words': r['words'], 'avg_sent': r['avg_sent'], 'qa': r['qa'], 'rule': {k: r[k] for k in ('hook', 'pacing', 'clarity')}, 'judge': j})
        if rows:
            out[split] = {'mean': round(sum(x['composite'] for x in rows) / len(rows), 2),
                          'dims': {k: round(sum(x[k] for x in rows) / len(rows), 2) for k in ('hook', 'pacing', 'clarity')}, 'rows': rows}
    print(json.dumps(out, indent=1, ensure_ascii=False))


if __name__ == '__main__':
    main()

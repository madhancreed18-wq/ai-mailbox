"""EP30 SFX mix. Event times are narration seconds (ep30.wav v2), mapped to the edited timeline with /tmp/e30b/map.json.
usage: sfx30.py video narr.wav out.mp4"""
import sys, subprocess, json, bisect
_J = json.load(open('/tmp/e30b/map.json')); _M = sorted(_J['map']); _MO = [a for a, b in _M]
def M(t):
    i = max(0, min(bisect.bisect_right(_MO, t) - 1, len(_M) - 2)); (a, na), (b, nb) = _M[i], _M[i + 1]
    return na + (nb - na) * ((t - a) / (b - a) if b > a else 0)
vid, narr, out = sys.argv[1:4]
X = '/home/claude/work/sfx/'
EP = '/home/claude/madhancreed18-wq/ai-mailbox/episodes/30-star-delta-timer'
ST = [float(l.split('|')[2]) for l in open(EP + '/recording-ep30/sentences-long.txt')]
B = _J['bounds'][1:-1]
ev = [(b - .35, 'whoosh2', .14, 0) for b in B]
ev += [(t, 'click', .3, 1) for t in (3.0, 39.8, 48.6, ST[126] + .3, ST[134] + .3, ST[137] + .5, ST[144] + .1)]
ev += [(t, 'clunk', .33, 1) for t in (3.3, 8.9, 19.6, 24.6, 29.4, 40.1, 46.5, 49.8, 86.6, 357.3, 369.0, 373.5, 375.9)]
ev += [(t, 'boom', .32, 1) for t in (14.2, 87.6, 358.8, 370.9)]
ev += [(355.3, 'spark', .25, 1), (355.6, 'sizzle', .18, 1)]
ev += [(t, 'pop', .15, 1) for t in (59.3, 61.0, 62.6, 64.6, 67.2, 68.9)]
ev += [(ST[101], 'buzz', .16, 1), (ST[110], 'ding', .22, 1), (ST[132], 'ding', .2, 1)]
ev += [(t, 'winddown', .2, 1) for t in (49.0, 50.7, 359.3, 371.3)]
ev = [(M(t) if m else t, n, v) for t, n, v, m in ev]
W = {}
for l in open(EP + '/recording-ep30/timing-long.txt'):
    p = l.strip().split('|')
    if int(p[1]) == 20: W.setdefault(p[5].lower().strip('.,'), float(p[3]))
b20 = _J['bounds'][-2]; p0 = ST[166]
tl, ts, tsub = W['like'] - p0, W['share'] - p0, W['subscribe'] - p0
ev += [(b20 + tl, 'pop', .3), (b20 + ts, 'pop', .3), (b20 + tsub + .55, 'click', .35), (b20 + tsub + .58, 'ding', .3)]
ins = ['-i', vid, '-i', narr]; fl = []; lab = []
for i, (t, n, v) in enumerate(ev):
    ins += ['-i', X + n + '.wav']; ms = int(max(0, t) * 1000)
    fl.append(f'[{i + 2}:a]aresample=24000,adelay={ms}|{ms},volume={v}[s{i}]'); lab.append(f'[s{i}]')
fc = ';'.join(fl) + ';' + ''.join(lab) + f'amix=inputs={len(ev)}:normalize=0,alimiter=limit=0.45:attack=2:release=60:level=0[sb];[1:a]aresample=24000[nv];[nv][sb]amix=inputs=2:normalize=0:duration=first[a]'
subprocess.run(['ffmpeg', '-v', 'error', '-y', *ins, '-filter_complex', fc, '-map', '0:v', '-map', '[a]', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-shortest', out], check=True)
print('mixed', len(ev), 'sfx', 'cta', tl, ts, tsub)

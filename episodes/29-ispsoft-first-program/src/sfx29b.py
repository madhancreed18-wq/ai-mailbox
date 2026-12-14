import sys, subprocess, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from remap29 import R
import json, bisect
_J = json.load(open('/tmp/e29b/map.json')); _M = sorted(_J['map']); _MO = [a for a, b in _M]
def M(t):
    i = max(0, min(bisect.bisect_right(_MO, t) - 1, len(_M) - 2)); (a, na), (b, nb) = _M[i], _M[i + 1]
    return na + (nb - na) * ((t - a) / (b - a) if b > a else 0)
# usage: sfx29.py video sentences-fixed.txt narr.wav out.mp4
vid, sent, narr, out = sys.argv[1:5]
X = '/home/claude/work/sfx/'
B = _J['bounds'][1:-1]
ev = [(.3, 'click', .3)] + [(b - .35, 'whoosh2', .16) for b in B]
ev += [(t, 'click', .3) for t in (11.6, 85.6, 89.4, 111.0, 288.6, 291.9, 296.8, 307.9, 317.0, 324.6, 328.9, 336.2)]   # presses / Set On
ev += [(t, 'clunk', .35) for t in (11.95, 85.95, 90.25, 297.05, 329.45, 336.85)]                                         # contactor pull-in
ev += [(t, 'winddown', .22) for t in (16.2, 89.7, 91.6, 308.0, 317.2)]
ev += [(t, 'pop', .16) for t in (94.24, 95.42, 96.92, 98.78, 100.94)]
ev += [(209.3, 'ding', .25), (302.3, 'ding', .25), (240.3, 'buzz', .18), (264.0, 'buzz', .18), (269.2, 'buzz', .2)]
ev = [(M(R(t)) if n != 'whoosh2' else t, n, v) for t, n, v in ev]
b19 = _J['bounds'][-2]
ev += [(b19 + .92, 'pop', .3), (b19 + 1.32, 'pop', .3), (b19 + 5.14, 'pop', .3), (b19 + 6.29, 'click', .35), (b19 + 6.32, 'ding', .3)]
ins = ['-i', vid, '-i', narr]; fl = []; lab = []
for i, (t, n, v) in enumerate(ev):
    ins += ['-i', X + n + '.wav']; ms = int(max(0, t) * 1000)
    fl.append(f'[{i + 2}:a]aresample=24000,adelay={ms}|{ms},volume={v}[s{i}]'); lab.append(f'[s{i}]')
fc = ';'.join(fl) + ';' + ''.join(lab) + f'amix=inputs={len(ev)}:normalize=0,alimiter=limit=0.45:attack=2:release=60:level=0[sb];[1:a]aresample=24000[nv];[nv][sb]amix=inputs=2:normalize=0:duration=first[a]'
subprocess.run(['ffmpeg', '-v', 'error', '-y', *ins, '-filter_complex', fc, '-map', '0:v', '-map', '[a]', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-shortest', out], check=True)
print('mixed', len(ev), 'sfx')

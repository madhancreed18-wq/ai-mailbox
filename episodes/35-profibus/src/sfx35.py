"""Profibus episode SFX mix (narration timeline, before the intro insert). usage: sfx35.py video narr.wav out.mp4"""
import sys, subprocess, re, os
vid, narr, out = sys.argv[1:4]
X = '/home/claude/work/sfx/'
src = open(os.path.dirname(os.path.abspath(__file__)) + '/shots35.js').read()
cuts = sorted({float(m) for m in re.findall(r"K\(([\d.]+),P\.[A-Z_]+,\d+,C\)", src)})
cl = []
for c in cuts:
    if c > 1 and (not cl or c - cl[-1] > .8): cl.append(c)
ev = [(c - .3, 'whoosh2', .08) for c in cl]
ev += [(t, 'pop', .1) for t in (73.43, 77.61, 80.55, 85.07, 89.65, 92.45, 96.22, 104.14)]   # telegram blocks
ev += [(12.0, 'buzz', .12), (101.9, 'buzz', .1), (107.3, 'ding', .18), (124.8, 'pop', .12), (129.8, 'pop', .12), (136.2, 'ding', .16),
       (139.5, 'buzz', .14), (153.0, 'click', .22), (155.6, 'buzz', .14), (180.7, 'pop', .12), (193.6, 'click', .22), (199.3, 'buzz', .12),
       (204.7, 'clunk', .18), (231.0, 'click', .22), (241.8, 'click', .22), (255.4, 'buzz', .15), (260.0, 'click', .22), (264.1, 'ding', .2),
       (297.6, 'buzz', .12)]
ev += [(309.32, 'pop', .3), (310.14, 'pop', .3), (310.48 + .55, 'click', .35), (310.48 + .58, 'ding', .3)]
ins = ['-i', vid, '-i', narr]; fl = []; lab = []
for i, (t, n, v) in enumerate(ev):
    ins += ['-i', X + n + '.wav']; ms = int(max(0, t) * 1000)
    fl.append(f'[{i + 2}:a]aresample=24000,adelay={ms}|{ms},volume={v}[s{i}]'); lab.append(f'[s{i}]')
fc = ';'.join(fl) + ';' + ''.join(lab) + f'amix=inputs={len(ev)}:normalize=0,alimiter=limit=0.45:attack=2:release=60:level=0[sb];[1:a]aresample=24000,apad[nv];[nv][sb]amix=inputs=2:normalize=0:duration=first[a]'
subprocess.run(['ffmpeg', '-v', 'error', '-y', *ins, '-filter_complex', fc, '-map', '0:v', '-map', '[a]', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-shortest', out], check=True)
print('mixed', len(ev), 'cuts', len(cl))

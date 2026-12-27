"""EtherNet/IP episode SFX mix (narration timeline, before the intro insert). usage: sfx35.py video narr.wav out.mp4"""
import sys, subprocess, re, os
vid, narr, out = sys.argv[1:4]
X = '/home/claude/work/sfx/'
src = open(os.path.dirname(os.path.abspath(__file__)) + '/shots36.js').read()
cuts = sorted({float(m) for m in re.findall(r"K\(([\d.]+),P\.[A-Z_]+,\d+,C\)", src)})
cl = []
for c in cuts:
    if c > 1 and (not cl or c - cl[-1] > .8): cl.append(c)
ev = [(c - .3, 'whoosh2', .08) for c in cl]
ev += [(12.2, 'buzz', .12), (15.6, 'ding', .14), (23.2, 'buzz', .12), (55.2, 'click', .2), (66.8, 'buzz', .12), (75.4, 'ding', .14), (83.2, 'pop', .12), (92.3, 'ding', .16),
       (104.2, 'pop', .12), (141.3, 'click', .22), (142.6, 'buzz', .14), (173.0, 'clunk', .16), (197.4, 'buzz', .1), (198.9, 'pop', .1), (203.95, 'buzz', .15), (206.7, 'pop', .12),
       (209.6, 'ding', .14), (216.2, 'click', .2), (218.1, 'ding', .18), (263.5, 'buzz', .12)]
ev += [(272.18, 'pop', .3), (272.51, 'pop', .3), (272.94 + .55, 'click', .35), (272.94 + .58, 'ding', .3)]
ins = ['-i', vid, '-i', narr]; fl = []; lab = []
for i, (t, n, v) in enumerate(ev):
    ins += ['-i', X + n + '.wav']; ms = int(max(0, t) * 1000)
    fl.append(f'[{i + 2}:a]aresample=24000,adelay={ms}|{ms},volume={v}[s{i}]'); lab.append(f'[s{i}]')
fc = ';'.join(fl) + ';' + ''.join(lab) + f'amix=inputs={len(ev)}:normalize=0,alimiter=limit=0.45:attack=2:release=60:level=0[sb];[1:a]aresample=24000,apad[nv];[nv][sb]amix=inputs=2:normalize=0:duration=first[a]'
subprocess.run(['ffmpeg', '-v', 'error', '-y', *ins, '-filter_complex', fc, '-map', '0:v', '-map', '[a]', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-shortest', out], check=True)
print('mixed', len(ev), 'cuts', len(cl))

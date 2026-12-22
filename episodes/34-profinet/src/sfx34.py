"""Profinet episode SFX mix (narration timeline, before the intro insert). usage: sfx34.py video narr.wav out.mp4"""
import sys, subprocess, re, os
vid, narr, out = sys.argv[1:4]
X = '/home/claude/work/sfx/'
src = open(os.path.dirname(os.path.abspath(__file__)) + '/shots34.js').read()
cuts = sorted({float(m) for m in re.findall(r"K\(([\d.]+),[A-Z_]+,\d+,C\)", src)})
cl = []
for c in cuts:
    if c > 1 and (not cl or c - cl[-1] > .8): cl.append(c)
ev = [(c - .3, 'whoosh2', .08) for c in cl]
ev += [(t, 'buzz', .12) for t in (21.0, 52.2)]                    # missed packets
ev += [(105.4, 'ding', .2), (142.2, 'pop', .14), (183.2, 'buzz', .16), (195.9, 'buzz', .15), (199.3, 'click', .22), (204.2, 'clunk', .18),
       (208.3, 'buzz', .12), (223.1, 'ding', .16), (290.6, 'pop', .14), (294.1, 'pop', .14), (297.4, 'pop', .14), (300.8, 'ding', .22),
       (318.6, 'click', .22), (320.9, 'ding', .2), (89.0, 'pop', .12), (92.6, 'pop', .1)]
C0 = 337.5
ev += [(338.73, 'pop', .3), (339.23, 'pop', .3), (339.57 + .55, 'click', .35), (339.57 + .58, 'ding', .3)]
ins = ['-i', vid, '-i', narr]; fl = []; lab = []
for i, (t, n, v) in enumerate(ev):
    ins += ['-i', X + n + '.wav']; ms = int(max(0, t) * 1000)
    fl.append(f'[{i + 2}:a]aresample=24000,adelay={ms}|{ms},volume={v}[s{i}]'); lab.append(f'[s{i}]')
fc = ';'.join(fl) + ';' + ''.join(lab) + f'amix=inputs={len(ev)}:normalize=0,alimiter=limit=0.45:attack=2:release=60:level=0[sb];[1:a]aresample=24000,apad[nv];[nv][sb]amix=inputs=2:normalize=0:duration=first[a]'
subprocess.run(['ffmpeg', '-v', 'error', '-y', *ins, '-filter_complex', fc, '-map', '0:v', '-map', '[a]', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-shortest', out], check=True)
print('mixed', len(ev), 'cuts', len(cl))

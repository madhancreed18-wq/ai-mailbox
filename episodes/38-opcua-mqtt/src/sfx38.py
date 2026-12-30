"""OPC UA MQTT episode SFX mix (narration timeline, before the intro insert). usage: sfx35.py video narr.wav out.mp4"""
import sys, subprocess, re, os
vid, narr, out = sys.argv[1:4]
X = '/home/claude/work/sfx/'
src = open(os.path.dirname(os.path.abspath(__file__)) + '/shots38.js').read()
cuts = sorted({float(m) for m in re.findall(r"K\(([\d.]+),P\.[A-Z_]+,\d+,C\)", src)})
cl = []
for c in cuts:
    if c > 1 and (not cl or c - cl[-1] > .8): cl.append(c)
ev = [(c - .3, 'whoosh2', .08) for c in cl]
ev += [(18.7, 'buzz', .1), (31.0, 'ding', .14), (37.6, 'pop', .12), (52.0, 'pop', .1), (54.5, 'click', .2), (59.3, 'ding', .14), (70.6, 'buzz', .12), (73.6, 'click', .22),
       (81.3, 'pop', .12), (103.5, 'ding', .12), (109.6, 'buzz', .1), (113.4, 'ding', .14), (115.0, 'pop', .12), (115.45, 'pop', .12), (118.5, 'ding', .16), (120.2, 'pop', .12),
       (124.6, 'ding', .14), (132.2, 'clunk', .18), (133.7, 'buzz', .12), (157.0, 'click', .2), (189.8, 'buzz', .1), (192.4, 'buzz', .1)]
ev += [(206.40, 'pop', .3), (206.82, 'pop', .3), (207.25 + .55, 'click', .35), (207.25 + .58, 'ding', .3)]
ins = ['-i', vid, '-i', narr]; fl = []; lab = []
for i, (t, n, v) in enumerate(ev):
    ins += ['-i', X + n + '.wav']; ms = int(max(0, t) * 1000)
    fl.append(f'[{i + 2}:a]aresample=24000,adelay={ms}|{ms},volume={v}[s{i}]'); lab.append(f'[s{i}]')
fc = ';'.join(fl) + ';' + ''.join(lab) + f'amix=inputs={len(ev)}:normalize=0,alimiter=limit=0.45:attack=2:release=60:level=0[sb];[1:a]aresample=24000,apad[nv];[nv][sb]amix=inputs=2:normalize=0:duration=first[a]'
subprocess.run(['ffmpeg', '-v', 'error', '-y', *ins, '-filter_complex', fc, '-map', '0:v', '-map', '[a]', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-shortest', out], check=True)
print('mixed', len(ev), 'cuts', len(cl))

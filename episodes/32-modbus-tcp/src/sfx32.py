"""EP32 SFX mix (edited-narration timeline, before the intro insert). usage: sfx32.py video narr.wav out.mp4"""
import sys, subprocess, re, os
vid, narr, out = sys.argv[1:4]
X = '/home/claude/work/sfx/'
src = open(os.path.dirname(os.path.abspath(__file__)) + '/shots32.js').read()
cuts = sorted({float(m) for m in re.findall(r"KL\(([\d.]+),'\w+',[A-Z_]+(?:\[[^\]]*\])?,\d+,C\)", src)})
cuts += [34.8, 87.1, 134.7, 200.6, 299.6, 353.9, 422.8, 449.8]
cl = []
for c in sorted(set(cuts)):
    if c > 1 and (not cl or c - cl[-1] > .6): cl.append(c)
ev = [(c - .3, 'whoosh2', .09) for c in cl]
for t in sorted({float(m) for m in re.findall(r"pk\(([\d.]+),", src)}):
    ev.append((t, 'tick', .18))
ev += [(13.6, 'buzz', .14), (74.0, 'clunk', .2), (121.9, 'buzz', .12), (166.3, 'buzz', .12), (192.6, 'buzz', .14), (217.5, 'pop', .14), (220.5, 'pop', .14),
       (334.8, 'pop', .14), (335.9, 'pop', .14), (369.4, 'buzz', .16), (370.6, 'ding', .22), (465.1, 'buzz', .16), (484.1, 'ding', .2), (510.3, 'click', .25)]
ev += [(t, 'pop', .12) for t in (93.8, 97.2, 100.4, 317.9, 323.1)]
# CTA overlay (starts 519.4)
ev += [(520.85, 'pop', .3), (523.33, 'pop', .3), (528.43 + .55, 'click', .35), (528.43 + .58, 'ding', .3)]
ins = ['-i', vid, '-i', narr]; fl = []; lab = []
for i, (t, n, v) in enumerate(ev):
    ins += ['-i', X + n + '.wav']; ms = int(max(0, t) * 1000)
    fl.append(f'[{i + 2}:a]aresample=24000,adelay={ms}|{ms},volume={v}[s{i}]'); lab.append(f'[s{i}]')
fc = ';'.join(fl) + ';' + ''.join(lab) + f'amix=inputs={len(ev)}:normalize=0,alimiter=limit=0.45:attack=2:release=60:level=0[sb];[1:a]aresample=24000,apad[nv];[nv][sb]amix=inputs=2:normalize=0:duration=first[a]'
subprocess.run(['ffmpeg', '-v', 'error', '-y', *ins, '-filter_complex', fc, '-map', '0:v', '-map', '[a]', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-shortest', out], check=True)
print('mixed', len(ev), 'cuts', len(cl))

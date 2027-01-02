"""EP37 4-20 mA SFX mix (narration timeline, before the intro insert). usage: sfx35.py video narr.wav out.mp4"""
import sys, subprocess, re, os
vid, narr, out = sys.argv[1:4]
X = '/home/claude/work/sfx/'
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)) + '/studio')
from tl37 import SHOTS
ev = [(b['t0'] - .25, 'whoosh2', .07) for a, b in zip(SHOTS, SHOTS[1:]) if a['p'] != b['p'] and b['t0'] - a['t0'] > .9 and not b.get('xf')]
last = -9
for s_ in SHOTS:
    for e in s_['ev']:
        if e[0] == 'arc': ev.append((e[1], 'pop', .07))
        if e[0] == 'ball' and e[2] > .1: ev.append((e[1], 'pop', .07))
        if e[0] == 'x' and e[1] - last > .6: ev.append((e[1], 'buzz', .09)); last = e[1]
for s_ in SHOTS:
    for c, (a, d) in (s_.get('wires') or {}).items():
        if s_['t0'] <= a < s_['t1']: ev.append((a + d, 'click', .2))
ev += [(13.5, 'buzz', .10), (70.3, 'ding', .14), (77.35, 'buzz', .09), (121.7, 'ding', .14), (215.4, 'ding', .14), (229.9, 'ding', .12), (241.1, 'buzz', .09), (250.95, 'buzz', .10), (256.1, 'ding', .14)]
ev = sorted({(round(t, 2), n, v) for t, n, v in ev})
ev += [(298.72, 'pop', .3), (299.02, 'pop', .3), (299.30 + .55, 'click', .35), (299.30 + .58, 'ding', .3)]
ev += [(9.95, 'steam_long', .16), (19.77, 'steam_short', .12), (7.5, 'fire', .30), (17.6, 'fire', .42)]
ins = ['-i', vid, '-i', narr]; fl = []; lab = []
for i, (t, n, v) in enumerate(ev):
    ins += ['-i', X + n + '.wav']; ms = int(max(0, t) * 1000)
    fl.append(f'[{i + 2}:a]aresample=24000,adelay={ms}|{ms},volume={v}[s{i}]'); lab.append(f'[s{i}]')
fc = ';'.join(fl) + ';' + ''.join(lab) + f'amix=inputs={len(ev)}:normalize=0,alimiter=limit=0.45:attack=2:release=60:level=0[sb];[1:a]aresample=24000,apad[nv];[nv][sb]amix=inputs=2:normalize=0:duration=first[a]'
subprocess.run(['ffmpeg', '-v', 'error', '-y', *ins, '-filter_complex', fc, '-map', '0:v', '-map', '[a]', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-shortest', out], check=True)
print('mixed', len(ev), )

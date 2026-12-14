import sys, subprocess
# usage: sfx29.py video sentences-fixed.txt narr.wav out.mp4
vid, sent, narr, out = sys.argv[1:5]
X = '/home/claude/work/sfx/'
B = [21.58, 40.25, 59.91, 76.9, 92.91, 105.91, 120, 135.74, 157.54, 180.84, 190.63, 207.2, 222.32, 246.2, 272, 315.46, 330.74, 339.31, 347.33]
ev = [(.3, 'click', .3)] + [(b - .35, 'whoosh2', .16) for b in B]
ev += [(t, 'click', .3) for t in (11.6, 85.6, 89.4, 111.0, 288.6, 291.9, 296.8, 307.9, 317.0, 324.6, 328.9, 336.2)]   # presses / Set On
ev += [(t, 'clunk', .35) for t in (11.95, 85.95, 90.25, 297.05, 329.45, 336.85)]                                         # contactor pull-in
ev += [(t, 'winddown', .22) for t in (16.2, 89.7, 91.6, 308.0, 317.2)]
ev += [(t, 'pop', .16) for t in (94.24, 95.42, 96.92, 98.78, 100.94)]
ev += [(209.3, 'ding', .25), (302.3, 'ding', .25), (240.3, 'buzz', .18), (264.0, 'buzz', .18), (269.2, 'buzz', .2)]
ins = ['-i', vid, '-i', narr]; fl = []; lab = []
for i, (t, n, v) in enumerate(ev):
    ins += ['-i', X + n + '.wav']; ms = int(max(0, t) * 1000)
    fl.append(f'[{i + 2}:a]aresample=24000,adelay={ms}|{ms},volume={v}[s{i}]'); lab.append(f'[s{i}]')
fc = ';'.join(fl) + ';' + ''.join(lab) + f'amix=inputs={len(ev)}:normalize=0,alimiter=limit=0.45:attack=2:release=60:level=0[sb];[1:a]aresample=24000[nv];[nv][sb]amix=inputs=2:normalize=0:duration=first[a]'
subprocess.run(['ffmpeg', '-v', 'error', '-y', *ins, '-filter_complex', fc, '-map', '0:v', '-map', '[a]', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-shortest', out], check=True)
print('mixed', len(ev), 'sfx')

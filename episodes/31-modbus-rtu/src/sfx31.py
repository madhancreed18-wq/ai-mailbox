"""EP31 SFX mix. Video timeline = narration seconds (no edit mapping). usage: sfx31.py video narr.wav out.mp4"""
import sys, subprocess
vid, narr, out = sys.argv[1:4]
X = '/home/claude/work/sfx/'
B = [84.9, 122.6, 176.9, 222.7, 234.1, 287.9, 348, 402, 467.5, 521.3, 557.4, 608.6, 675.6, 758.8, 779.2, 802.6, 836.2]
CUTS = [25, 56.2, 69.4, 72.4, 75.25, 143.6, 172.4, 209.2, 256, 268.7, 275.8, 297.8, 332.1, 360.6, 372.8, 375.3, 399.8, 413.6, 459.2, 479.3, 545.4, 613.9, 620.8, 631.4, 636, 688.5, 695, 707.1, 711.3, 737.7, 742.6, 786.8, 806.8, 809.8, 811.9, 813.8, 817.9, 819.9, 821.9, 824.8, 826.8]
allc = sorted(set(B) | set(CUTS)); cl = []
for c in allc:
    if not cl or c - cl[-1] > .6: cl.append(c)
ev = [(b - .3, 'whoosh2', .1) for b in cl]
# packets leaving the master / replies
for t in (92.5, 98.2, 104.4, 289.4, 324, 339.2, 343.6, 345.6, 389.6, 402.3, 599.8, 602.2, 696.4, 719.6, 731.6, 814.1, 842.3, 844.9, 847.6):
    ev.append((t, 'tick', .25))
for t in (96.5, 102.5, 107.7, 329, 340.6, 344.7, 346.7, 392.2, 406.2, 815.8, 843.8, 846.4):
    ev.append((t, 'pop', .16))
ev += [(t, 'click', .3) for t in (128.1, 132.5, 132.9, 133.3, 133.8, 134.4, 135, 135.6, 136.3, 139.2, 141, 142.4)]
ev += [(56.4, 'buzz', .12), (61.4, 'clunk', .2), (86.2, 'whoosh2', .2), (295, 'buzz', .16), (698, 'buzz', .16), (733, 'buzz', .16)]
ev += [(566.9, 'spark', .25), (567.1, 'sizzle', .14), (580.6, 'boom', .2), (579.5, 'ding', .2)]
ev += [(t, 'ding', .2) for t in (21.6, 139.3, 222.8, 315.9, 375.5, 711.4, 772)]
ev += [(t, 'pop', .12) for t in (311.5, 312.9, 314.2, 365, 481.8, 224.1, 225, 225.9)]
# CTA (overlay starts 876.2)
ev += [(878.16, 'pop', .3), (882.54, 'pop', .3), (887.92 + .55, 'click', .35), (887.92 + .58, 'ding', .3)]
ins = ['-i', vid, '-i', narr]; fl = []; lab = []
for i, (t, n, v) in enumerate(ev):
    ins += ['-i', X + n + '.wav']; ms = int(max(0, t) * 1000)
    fl.append(f'[{i + 2}:a]aresample=24000,adelay={ms}|{ms},volume={v}[s{i}]'); lab.append(f'[s{i}]')
fc = ';'.join(fl) + ';' + ''.join(lab) + f'amix=inputs={len(ev)}:normalize=0,alimiter=limit=0.45:attack=2:release=60:level=0[sb];[1:a]aresample=24000,apad[nv];[nv][sb]amix=inputs=2:normalize=0:duration=first[a]'
subprocess.run(['ffmpeg', '-v', 'error', '-y', *ins, '-filter_complex', fc, '-map', '0:v', '-map', '[a]', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-shortest', out], check=True)
print('mixed', len(ev))

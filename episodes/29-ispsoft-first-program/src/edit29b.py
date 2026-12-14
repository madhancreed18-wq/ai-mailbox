"""EP29 v3 edit: instruction pacing. Screen paragraphs are built from beats (sentences + clip segment at <=1.5x,
with holds = pauses); narration is re-spaced to match. 3D / PIP paragraphs keep their narration as is.
Outputs /tmp/e29b/V{k}.mp4 + A{k}.wav per paragraph and /tmp/e29b/map.json (old narration t -> new t)."""
import subprocess, os, json, sys
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from edit29 import C, U, IMG10061
EP = '/home/claude/madhancreed18-wq/ai-mailbox/episodes/29-ispsoft-first-program'
O = '/tmp/e29b'; os.makedirs(O, exist_ok=True)
WAV = EP + '/ep29.wav'; END = 353.71
S = [(int(l.split('|')[1]), float(l.split('|')[2])) for l in open(EP + '/recording-ep29/sentences-long.txt')]
ST = [s for p, s in S] + [END]
PST = {}
for i, (p, s) in enumerate(S): PST.setdefault(p, s)
PEND = {p: (PST[p + 1] if p + 1 in PST else END) for p in PST}

def MZ(cx, cy, w):  # window centred, clamped
    h = w * 9 / 16; x = min(max(0, cx - w / 2), 1920 - w); y = min(max(0, cy - h / 2), 1080 - h); return (round(x), round(y), w)
FULL = (53, 0, 1813)
WR = (175, 140, 700); EXP = (190, 100, 900); INST = MZ(955, 500, 1000)
TREE = (0, 60, 900); TAB = MZ(800, 330, 1500); LAD = MZ(560, 300, 1350); DLG = MZ(960, 500, 1200)

# beats: (sentence ids, clip, src_a, src_b, speed, window)
BEATS = {
 1: [([6, 7], 'c1', 0, 7.5, 1.5, FULL), ([8], 'c1', 7.5, 18.5, 1.5, MZ(760, 380, 1500)), ([9], 'c1', 18.5, 21.5, 1, MZ(520, 380, 1500)),
     ([10], 'c1', 21.5, 26.3, 1.2, MZ(600, 360, 1500)), ([11, 12], 'c1', 26.3, 27.0, 1, MZ(560, 330, 1400)), ([13, 14], 'c1', 27.0, 28.0, 1, MZ(520, 300, 1300)),
     ([15], 'c1', 28.0, 37.4, 1.5, FULL)],
 2: [([16], 'c2', 0, 9.2, 1.5, FULL), ([17], 'c2', 9.2, 12.6, 1, MZ(600, 420, 1500)), ([18, 19, 20], 'c2', 12.6, 15.0, 1, FULL),
     ([21, 22], 'c2', 15.0, 19.4, 1, FULL)],
 3: [([23], 'c3a', 1, 19, 4, WR), ([24], 'c3b', 0, 12, 3, WR), ([25], 'c3c', 4, 20, 4, EXP), ([26], 'c3d', 0, 12.5, 2, INST),
     ([27], 'c3d', 34, 155, 25, INST), ([28], 'c3e', 0, 50, 15, INST), ([29], 'c3e', 50, 163, 25, INST)],
 7: [([51], 'c7', 3.7, 9.3, 1, MZ(960, 480, 1400)), ([52], 'c7', 9.3, 14.9, 1, MZ(560, 330, 1300)), ([53], 'c7', 14.9, 19.0, 1, DLG),
     ([54], 'c7', 19.0, 21.0, 1, DLG), ([55], 'c7', 21.0, 25.0, 1, DLG), ([56, 57], 'c7', 25.0, 26.0, 1, DLG), ([58], 'c7', 26.0, 27.9, 1, DLG)],
 8: [([59], 'c8', 0, 9.6, 1.5, TREE), ([60], 'c8', 9.6, 11.0, 1, TREE), ([61], 'c8', 11.0, 13.4, 1, TREE), ([62], 'c8', 13.4, 22.0, 1.5, TREE),
     ([63], 'c8', 22.0, 23.6, 1, TREE), ([64], 'c8', 23.6, 25.0, 1, TREE), ([65, 66], 'c8', 25.0, 29.0, 1, FULL)],
 9: [([67], 'c9a', 0, 1.0, 1, TAB), ([68], 'c9a', 0, 3.6, 1, TAB), ([69], 'c9a', 3.6, 11.0, 1.5, DLG), ([70], 'c9a', 11.0, 13.0, 1, DLG),
     ([71], 'c9a', 13.0, 18.0, 1.5, DLG), ([72], 'c9a', 18.0, 28.0, 2, DLG), ([73], 'c9a', 28.0, 50.0, 5, DLG), ([74], 'c9b', 0, 63.0, 6, DLG),
     ([75, 76, 77], 'c9b', 62.0, 63.0, 1, MZ(700, 260, 1300))],
 10: [([78], 'c10', 8, 30, 4, FULL), ([79], 'c10', 30, 54, 4, FULL), ([80], 'c10', 54, 62, 2, LAD), ([81], 'c10', 62, 140, 10, LAD),
      ([82], 'c10', 140, 175, 8, LAD), ([83], 'c10', 175, 200, 7, LAD), ([84], 'c10', 200, 235, 7, LAD), ([85], 'c10', 235, 235.5, 1, LAD)],
 11: [([86, 87], 'c10', 235, 247, 2, LAD), ([88], 'c10', 247, 258, 2, LAD), ([89], 'c10', 258, 262, 1, LAD), ([90, 91], 'c10', 262, 290, 5, LAD),
      ([92], 'c10', 290, 290.5, 1, LAD)],
 12: [([93], 'c10', 290, 300, 1.5, FULL), ([94], 'c10', 300, 303, 1, MZ(520, 720, 1150)), ([95, 96], 'c10', 303, 309, 1, MZ(520, 720, 1150))],
 13: [([97], 'c13', 29, 33, 1, FULL), ([98], 'c13', 5.8, 11.6, 1, FULL), ([99], 'c13', 11.6, 14.0, 1, MZ(1100, 450, 1400)), ([100], 'c13', 14.0, 17.5, 1, MZ(1100, 450, 1400)),
      ([101], 'c13', 17.5, 22.5, 1, MZ(1100, 450, 1400)), ([102], 'c13', 22.5, 28.0, 1, FULL), ([103], 'c13', 33.0, 39.0, 1, MZ(1000, 520, 1300)), ([104, 105], 'img', 0, 0, 1, None)],
}
HEAD = {1: 'STEP 1  ·  Download ISPSoft', 2: 'STEP 2  ·  Download COMMGR', 3: 'STEP 3  ·  Install', 7: 'STEP 4  ·  New Project',
        8: 'STEP 5  ·  Project Tree', 9: 'STEP 6  ·  Symbol Table', 10: 'STEP 7  ·  Ladder Rung', 11: 'STEP 8  ·  Seal-in',
        12: 'STEP 9  ·  Compile', 13: 'STEP 10  ·  Simulator Setup', 14: 'STEP 11  ·  Simulator Test', 15: 'STEP 11  ·  Simulator Test',
        16: 'STEP 12  ·  Overload Test'}
THREE = {0: '/tmp/r29/intro.mp4', 4: '/tmp/r29/req.mp4', 5: '/tmp/r29/io.mp4', 6: '/tmp/r29/nc.mp4', 17: '/tmp/r29/real.mp4', 18: '/tmp/r29/sum.mp4', 19: '/tmp/r29/cta.mp4',
         14: '/tmp/e29/P14.mp4', 15: '/tmp/e29/P15.mp4', 16: '/tmp/e29/P16.mp4'}
LEAD, TAIL = 0.25, 0.45
ENDHOLD = 5.0
F = '/usr/share/fonts/truetype/google-fonts/ofl/montserrat/Montserrat[wght].ttf'

def heading_png(k):
    p = f'{O}/h{k:02d}.png'
    f = ImageFont.truetype(F, 46); f.set_variation_by_axes([800])
    t = HEAD[k]; w = int(f.getlength(t)) + 90; im = Image.new('RGBA', (w, 84), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w - 1, 83), 18, fill=(15, 23, 42, 235)); d.rounded_rectangle((0, 0, 16, 83), 8, fill=(250, 204, 21, 255))
    d.text((44, 42), t, font=f, fill=(255, 255, 255, 255), anchor='lm'); im.save(p); return p

def run(c):
    r = subprocess.run(c, capture_output=True, text=True)
    if r.returncode: print('ERR', ' '.join(c[:6]), r.stderr[-600:]); raise SystemExit(1)

def zexpr(dz):
    e = f"if(lt(it,{dz}),(3*pow(it/{dz},2)-2*pow(it/{dz},3)),1)"
    return lambda a, b: f"({a}+({b}-{a})*{e})"

def beat_video(out, clip, sa, sb, sp, w1, w2, D):
    if clip == 'img':
        vf = (f"crop=iw:ih*0.42:0:ih*0.58,scale=1820:-1,pad=1920:1080:(ow-iw)/2:(oh-ih)/2:color=#0f172a,loop=-1:1,fps=30,"
              f"zoompan=z='1+0.12*min(1,on/{int(D * 30)})':x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2':d=1:s=1920x1080:fps=30,format=yuv420p")
        run(['ffmpeg', '-v', 'error', '-y', '-i', IMG10061, '-vf', vf, '-t', f'{D:.3f}', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', out]); return
    src = U + C[clip]; dz = min(0.8, D * 0.4); L = zexpr(dz)
    z = f"1920/{L(w1[2], w2[2])}"; x = L(w1[0], w2[0]); y = L(w1[1], w2[1])
    pre = f"setpts=(PTS-STARTPTS)/{sp:.4f}," if sb - sa > 0.05 else "trim=end_frame=1,loop=-1:1,setpts=N/30/TB,"
    inp = ['-ss', f'{sa:.3f}', '-t', f'{max(sb - sa, 0.05) + 0.1:.3f}', '-i', src]
    vf = pre + f"fps=30,scale=1920:1080,zoompan=z='{z}':x='{x}':y='{y}':d=1:s=1920x1080:fps=30,tpad=stop_mode=clone:stop_duration=60,format=yuv420p"
    run(['ffmpeg', '-v', 'error', '-y'] + inp + ['-an', '-vf', vf, '-t', f'{D:.3f}', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', out])

def para_beats(k, t0, MAP):
    prev = BEATS[k][0][5] or FULL; vids = []; auds = []; t = t0
    for i, (sids, clip, sa, sb, sp, win) in enumerate(BEATS[k]):
        a0, a1 = ST[sids[0]], ST[sids[-1] + 1]; alen = a1 - a0
        vlen = (sb - sa) / sp if sb - sa > 0.05 else 0
        D = max(LEAD + alen + TAIL, vlen + 0.6)
        for s in sids + [sids[-1] + 1]:
            MAP.append([ST[s], t + LEAD + ST[s] - a0])
        win = win or FULL
        vo = f'{O}/b{k:02d}_{i:02d}.mp4'; beat_video(vo, clip, sa, sb, sp, prev, win, D); vids.append(vo); prev = win
        ao = f'{O}/b{k:02d}_{i:02d}.wav'
        run(['ffmpeg', '-v', 'error', '-y', '-i', WAV, '-af', f'atrim=start={a0:.3f}:duration={alen:.3f},asetpts=PTS-STARTPTS,adelay={int(LEAD * 1000)},apad', '-t', f'{D:.3f}', '-ar', '24000', '-ac', '1', ao])
        auds.append(ao); t += D
    return vids, auds, t

def concat(files, out, copy=True):
    l = out + '.txt'; open(l, 'w').write(''.join(f"file '{f}'\n" for f in files))
    run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', l] + (['-c', 'copy'] if copy else []) + [out])

def overlay_heading(k, vin, vout):
    h = heading_png(k)
    run(['ffmpeg', '-v', 'error', '-y', '-i', vin, '-loop', '1', '-i', h, '-filter_complex',
         "[1:v]format=rgba,fade=in:st=0.2:d=0.4:alpha=1[h];[0:v][h]overlay=" + ("36:H-h-34" if k in (14, 15, 16) else "W-w-36:H-h-34") + ":shortest=1,format=yuv420p",
         '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', vout])

def cta_overlay(vin, vout, p0):
    W = {w: float(l.split('|')[3]) for l in open(EP + '/recording-ep29/timing-long.txt') if l.count('|') >= 5 and int(l.split('|')[1]) == 19 for w in [l.strip().split('|')[5].lower()]}
    D = float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', vin]))
    run(['python3', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'cta29.py'), str(W['like'] - p0), str(W['share'] - p0), str(W['subscribe'] - p0), f'{D:.3f}'])
    run(['ffmpeg', '-v', 'error', '-y', '-i', vin, '-i', f'{O}/cta.mov', '-filter_complex', '[0:v][1:v]overlay=0:0:shortest=1,format=yuv420p', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', vout])

def reheading():
    V = []
    for k in range(20):
        vo = f'{O}/V{k:02d}.mp4'
        if k in HEAD: overlay_heading(k, f'{O}/R{k:02d}.mp4', vo)
        V.append(vo)
    concat(V, f'{O}/video.mp4')

def audio_only():
    A = []
    for k in range(20):
        ao = f'{O}/A{k:02d}.wav'
        if k in BEATS:
            auds = []
            for i, (sids, clip, sa, sb, sp, win) in enumerate(BEATS[k]):
                a0, a1 = ST[sids[0]], ST[sids[-1] + 1]; alen = a1 - a0
                vlen = (sb - sa) / sp if sb - sa > 0.05 else 0
                D = max(LEAD + alen + TAIL, vlen + 0.6)
                bo = f'{O}/b{k:02d}_{i:02d}.wav'
                run(['ffmpeg', '-v', 'error', '-y', '-i', WAV, '-af', f'atrim=start={a0:.3f}:duration={alen:.3f},asetpts=PTS-STARTPTS,adelay={int(LEAD * 1000)},apad', '-t', f'{D:.3f}', '-ar', '24000', '-ac', '1', bo])
                auds.append(bo)
            concat(auds, ao)
        A.append(ao)
    concat(A, f'{O}/narr.wav')

if __name__ == '__main__' and sys.argv[1:] == ['audio']:
    audio_only(); raise SystemExit
if __name__ == '__main__' and sys.argv[1:] == ['heading']:
    reheading(); raise SystemExit
if __name__ == '__main__':
    MAP = []; t = 0.0; V = []; A = []; NB = []
    for k in range(20):
        NB.append(round(t, 3))
        if k in BEATS:
            vids, auds, t1 = para_beats(k, t, MAP)
            raw = f'{O}/R{k:02d}.mp4'; concat(vids, raw)
            ao = f'{O}/A{k:02d}.wav'; concat(auds, ao)
        else:
            p0, p1 = PST[k], PEND[k]; D = p1 - p0 + (ENDHOLD if k == 19 else 0)
            for s in [i for i, (p, _) in enumerate(S) if p == k]: MAP.append([ST[s], t + ST[s] - p0])
            raw = f'{O}/R{k:02d}.mp4'
            run(['ffmpeg', '-v', 'error', '-y', '-i', THREE[k], '-vf', 'scale=1920:1080,fps=30,tpad=stop_mode=clone:stop_duration=3,format=yuv420p', '-t', f'{D:.3f}', '-an',
                 '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', raw])
            ao = f'{O}/A{k:02d}.wav'
            run(['ffmpeg', '-v', 'error', '-y', '-i', WAV, '-af', f'atrim=start={p0:.3f}:duration={p1 - p0:.3f},asetpts=PTS-STARTPTS,apad', '-t', f'{D:.3f}', '-ar', '24000', '-ac', '1', ao]); t1 = t + D
        vo = f'{O}/V{k:02d}.mp4'
        if k == 19: cta_overlay(raw, vo, PST[19])
        elif k in HEAD: overlay_heading(k, raw, vo)
        else: subprocess.run(['cp', raw, vo])
        V.append(vo); A.append(ao); print(k, round(t, 2), '->', round(t1, 2), flush=True); t = t1
    MAP.append([END, t]); NB.append(round(t, 3))
    MAP.sort()
    json.dump({'map': MAP, 'bounds': NB}, open(f'{O}/map.json', 'w'))
    concat(V, f'{O}/video.mp4'); concat(A, f'{O}/narr.wav')
    print('total', t)

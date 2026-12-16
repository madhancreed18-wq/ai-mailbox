"""EP30 edit: instruction pacing (same approach as EP29 edit29b). Screen paragraphs P5-P17 are built from beats
(sentences + clip segment; holds = pauses); narration is re-spaced. 3D paragraphs (P0-P4, P18-P20) keep narration as is.
Clips: /tmp/e30/clean/cNN.mp4 (taskbar cropped, privacy-trimmed). Outputs in /tmp/e30b."""
import subprocess, os, json, sys
from PIL import Image, ImageDraw, ImageFont
EP = '/home/claude/madhancreed18-wq/ai-mailbox/episodes/30-star-delta-timer'
CL = '/tmp/e30/clean/'
O = '/tmp/e30b'; os.makedirs(O, exist_ok=True)
WAV = EP + '/ep30.wav'
S = [(int(l.split('|')[1]), float(l.split('|')[2]), float(l.split('|')[3])) for l in open(EP + '/recording-ep30/sentences-long.txt')]
END = S[-1][2] + 0.6
ST = [s for p, s, e in S] + [END]
PST = {}
for i, (p, s, e) in enumerate(S): PST.setdefault(p, s)
NP = max(PST) + 1
PEND = {p: (PST[p + 1] if p + 1 in PST else END) for p in PST}

def MZ(cx, cy, w):
    h = w * 9 / 16; x = min(max(0, cx - w / 2), 1920 - w); y = min(max(0, cy - h / 2), 1080 - h); return (round(x), round(y), w)
FULL = (0, 0, 1920)
NPD = MZ(1005, 540, 950)            # new project dialog
TAB = MZ(940, 380, 1350)            # main table + add symbol dialog
TABZ = MZ(760, 250, 1000)
POU = MZ(1150, 480, 1050)
API = MZ(1000, 540, 1000)
L1 = MZ(640, 330, 1100); L2 = MZ(640, 480, 1100); L3 = MZ(640, 620, 1100); L4 = MZ(640, 740, 1100); L5 = MZ(640, 880, 1100)
LALL = MZ(640, 580, 1150)
TIP = MZ(600, 520, 850)
MSG = MZ(700, 880, 1350); MSGZ = MZ(450, 1000, 900)
COM = MZ(1000, 480, 1600); PCP = MZ(900, 560, 1250)

MPU = 'Set On error vandha:  PLC  >  Set MPU X On/Off  >  Enable'
# beats: (sentence ids, clip, src_a, src_b, speed, window[, caption])
BEATS = {
 5: [([32, 33], '01', 0, 1.0, 1, FULL), ([34], '01', 1.0, 2.0, 1, FULL), ([35], '01', 2.0, 3.0, 1, NPD), ([36], '01', 3.0, 5.0, 1, NPD),
     ([37], '01', 5.0, 8.0, 1, NPD), ([38], '01', 8.0, 11.5, 1, NPD)],
 6: [([39, 40], '01', 11.5, 13.0, 1, FULL), ([41], '01', 13.0, 15.0, 1, TAB), ([42], '01', 15.0, 19.0, 1, TAB), ([43], '01', 19.0, 31.0, 3, TAB),
     ([44], '01', 22.0, 27.0, 2, TAB), ([45], '01', 31.0, 67.0, 9, TAB), ([46], '01', 67.0, 70.0, 1.5, TAB), ([47], '01', 70.0, 94.0, 8, TAB),
     ([48], '01', 94.0, 110.0, 6, TAB), ([49], '01', 110.0, 134.0, 8, TAB), ([50], '01', 134.0, 140.0, 3, TAB), ([51], '01', 140.0, 164.0, 8, TAB),
     ([52], '01', 164.0, 182.0, 6, TAB), ([53], '02', 0, 2.4, 1, TABZ), ([54], '02', 2.4, 2.4, 1, TABZ)],
 7: [([55], '02', 2.5, 3.5, 1, FULL), ([56], '02', 3.5, 4.5, 1, FULL), ([57], '02', 4.5, 7.0, 1, POU), ([58], '02', 7.0, 10.0, 1.5, POU),
     ([59], '02', 10.0, 12.5, 1.5, POU), ([60], '02', 12.5, 15.5, 1.5, FULL)],
 8: [([61], '02', 15.5, 17.0, 1, FULL), ([62], '02', 17.0, 22.0, 2, L1), ([63], '02', 40.0, 47.0, 2.5, L1), ([64], '02', 22.0, 30.0, 2.5, L1),
     ([65], '02', 47.0, 61.0, 4, L1), ([66], '02', 61.0, 61.0, 1, L1), ([67], '02', 61.0, 70.0, 3, L1), ([68], '02', 70.0, 71.3, 1, FULL)],
 9: [([69], '03', 0, 2.0, 1, FULL), ([70], '03', 2.0, 10.0, 4, L2), ([71], '03', 10.0, 14.0, 2, L2), ([72], '03', 14.0, 24.0, 3, API),
     ([73], '03', 24.0, 34.0, 3.5, L2), ([74], '03', 34.0, 40.0, 2, L2), ([75], '03', 40.0, 46.0, 2, TIP), ([76], '03', 46.0, 51.6, 2, TIP)],
 10: [([77], '04', 0, 2.0, 1, FULL), ([78], '04', 2.0, 14.0, 5, L3), ([79], '04', 14.0, 21.0, 3, L3), ([80], '04', 21.0, 25.0, 1.5, L3),
      ([81], '04', 25.0, 29.0, 1.5, L3), ([82], '04', 29.0, 35.0, 2, L3), ([83], '04', 35.0, 37.0, 1, L3), ([84], '04', 37.0, 44.6, 3, L3)],
 11: [([85], '05', 0, 3.0, 1.5, FULL), ([86], '05', 3.0, 12.0, 4, L4), ([87], '05', 22.5, 27.0, 1.5, L4), ([88], '05', 12.0, 22.5, 4, API),
      ([89], '05', 27.0, 33.0, 2, L4), ([90], '05', 33.0, 35.1, 1, L4)],
 12: [([91], '06', 0, 2.0, 1, FULL), ([92], '06', 2.0, 18.0, 6, L5), ([93], '06', 18.0, 24.0, 2.5, L5), ([94], '06', 24.0, 32.0, 3, L5),
      ([95], '06', 32.0, 34.0, 1, L5), ([96], '06', 34.0, 44.5, 4, L5)],
 13: [([97, 98], '07', 0, 3.0, 1, FULL), ([99], '07', 3.0, 5.0, 1, FULL), ([100], '07', 5.0, 7.0, 1, MSG), ([101], '07', 7.0, 9.0, 1, MSGZ),
      ([102], '07', 9.0, 9.0, 1, MSGZ), ([103], '07', 9.0, 11.0, 1, MSG), ([104], '07', 11.0, 13.0, 1, MSG), ([105], '07', 13.0, 14.4, 1, MSG),
      ([106], '07', 14.4, 15.6, 1, L2), ([107], '07', 15.6, 18.0, 1, L2), ([108], '07', 18.0, 22.8, 2, L4), ([109], '07', 22.8, 27.0, 2, FULL),
      ([110], '07', 27.0, 35.6, 3, MSG)],
 14: [([111, 112], '08', 0, 1.0, 1, FULL), ([113], '08', 1.0, 2.5, 1, COM), ([114], '08', 2.5, 7.0, 2, COM), ([115], '08', 7.0, 10.0, 1.5, COM),
      ([116], '08', 10.0, 13.0, 1.5, COM), ([117], '08', 13.0, 20.0, 3, COM), ([118], '08', 20.0, 25.0, 2, COM), ([119], '08', 25.0, 45.0, 6, FULL),
      ([120], '08', 45.0, 54.0, 3, PCP), ([121], '09', 12.0, 16.5, 1.5, FULL)],
 15: [([122, 123], '08', 54.0, 57.0, 1, FULL), ([124], '08', 57.0, 68.7, 2.5, L1, MPU), ([125], '09', 0, 5.0, 1, L1), ([126], '09', 18.0, 21.0, 1, LALL),
      ([127], '09', 21.0, 23.2, 1, LALL), ([128], '09', 23.2, 24.0, 1, LALL), ([129], '09', 24.0, 25.4, 1, LALL), ([130], '09', 25.4, 26.0, 0.5, LALL),
      ([131], '09', 26.0, 26.6, 0.5, LALL), ([132], '09', 26.6, 27.6, 1, LALL), ([133], '09', 27.6, 30.0, 1, LALL)],
 16: [([134], '09', 30.0, 34.0, 1, LALL), ([135], '09', 34.0, 35.0, 1, LALL), ([136], '09', 35.0, 38.0, 1, LALL), ([137], '09', 38.0, 53.0, 4, LALL),
      ([138], '09', 53.0, 56.0, 1, LALL), ([139], '09', 56.0, 59.5, 1, LALL)],
 17: [([140], '10', 0, 3.0, 1, FULL), ([141], '10', 3.0, 24.0, 4, L5), ([142], '10', 24.0, 28.0, 1, L5), ([143], '10', 28.0, 48.0, 6, FULL),
      ([144], '10', 49.0, 51.5, 1, LALL), ([145], '10', 51.5, 53.0, 1, LALL), ([146], '10', 53.0, 58.0, 1.5, LALL), ([147], '10', 58.0, 62.0, 1.5, LALL),
      ([148], '10', 62.0, 67.6, 2, LALL)],
}
HEAD = {5: 'STEP 1  ·  New Project', 6: 'STEP 2  ·  Symbol Table', 7: 'STEP 3  ·  POU', 8: 'STEP 4  ·  Network 1  ·  Main',
        9: 'STEP 5  ·  Star Timer', 10: 'STEP 6  ·  Star Contactor', 11: 'STEP 7  ·  Gap Timer', 12: 'STEP 8  ·  Delta Contactor',
        13: 'STEP 9  ·  Compile', 14: 'STEP 10  ·  Simulator', 15: 'STEP 11  ·  Test', 16: 'STEP 11  ·  Stop / Overload',
        17: 'MISTAKE  ·  No Gap, No Interlock'}
THREE = {k: f'/tmp/r30/{n}.mp4' for k, n in {0: 'intro', 1: 'why', 2: 'req', 3: 'io', 4: 'rule', 18: 'danger', 19: 'sum', 20: 'cta'}.items()}
LEAD, TAIL = 0.25, 0.45
ENDHOLD = 5.0
F = '/usr/share/fonts/truetype/google-fonts/ofl/montserrat/Montserrat[wght].ttf'

def label_png(t, p, size=46, accent=(250, 204, 21, 255), bg=(15, 23, 42, 235)):
    f = ImageFont.truetype(F, size); f.set_variation_by_axes([800])
    hh = int(size * 1.83); w = int(f.getlength(t)) + 90; im = Image.new('RGBA', (w, hh), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w - 1, hh - 1), 18, fill=bg); d.rounded_rectangle((0, 0, 16, hh - 1), 8, fill=accent)
    d.text((44, hh // 2), t, font=f, fill=(255, 255, 255, 255), anchor='lm'); im.save(p); return p

def run(c):
    r = subprocess.run(c, capture_output=True, text=True)
    if r.returncode: print('ERR', ' '.join(c[:8]), r.stderr[-800:]); raise SystemExit(1)

def zexpr(dz):
    e = f"if(lt(it,{dz}),(3*pow(it/{dz},2)-2*pow(it/{dz},3)),1)"
    return lambda a, b: f"({a}+({b}-{a})*{e})"

def beat_video(out, clip, sa, sb, sp, w1, w2, D, cap=None):
    src = CL + f'c{clip}.mp4'; dz = min(0.8, D * 0.4); L = zexpr(dz)
    z = f"1920/{L(w1[2], w2[2])}"; x = L(w1[0], w2[0]); y = L(w1[1], w2[1])
    pre = f"setpts=(PTS-STARTPTS)/{sp:.4f}," if sb - sa > 0.05 else "trim=end_frame=1,loop=-1:1,setpts=N/30/TB,"
    inp = ['-ss', f'{sa:.3f}', '-t', f'{max(sb - sa, 0.05) + 0.1:.3f}', '-i', src]
    vf = pre + f"fps=30,zoompan=z='{z}':x='{x}':y='{y}':d=1:s=1920x1080:fps=30,tpad=stop_mode=clone:stop_duration=60"
    if cap:
        cp = label_png(cap, f'{O}/cap.png', 38, accent=(239, 68, 68, 255))
        run(['ffmpeg', '-v', 'error', '-y'] + inp + ['-loop', '1', '-i', cp, '-an', '-filter_complex',
             f"[0:v]{vf}[v];[1:v]format=rgba,fade=in:st=0.3:d=0.4:alpha=1[c];[v][c]overlay=(W-w)/2:40:shortest=1,format=yuv420p",
             '-t', f'{D:.3f}', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', out]); return
    run(['ffmpeg', '-v', 'error', '-y'] + inp + ['-an', '-vf', vf + ',format=yuv420p', '-t', f'{D:.3f}', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', out])

def beat_D(b):
    sids, clip, sa, sb, sp = b[:5]
    a0, a1 = ST[sids[0]], ST[sids[-1] + 1]; alen = a1 - a0
    vlen = (sb - sa) / sp if sb - sa > 0.05 else 0
    return a0, alen, max(LEAD + alen + TAIL, vlen + 0.6)

def para_beats(k, t0, MAP):
    prev = BEATS[k][0][5]; vids = []; auds = []; t = t0
    for i, b in enumerate(BEATS[k]):
        sids, clip, sa, sb, sp, win = b[:6]; cap = b[6] if len(b) > 6 else None
        a0, alen, D = beat_D(b)
        for s in sids + [sids[-1] + 1]: MAP.append([ST[s], t + LEAD + ST[s] - a0])
        vo = f'{O}/b{k:02d}_{i:02d}.mp4'; beat_video(vo, clip, sa, sb, sp, prev, win, D, cap); vids.append(vo); prev = win
        ao = f'{O}/b{k:02d}_{i:02d}.wav'
        run(['ffmpeg', '-v', 'error', '-y', '-i', WAV, '-af', f'atrim=start={a0:.3f}:duration={alen:.3f},asetpts=PTS-STARTPTS,adelay={int(LEAD * 1000)},apad',
             '-t', f'{D:.3f}', '-ar', '24000', '-ac', '1', ao])
        auds.append(ao); t += D
    return vids, auds, t

def concat(files, out, copy=True):
    l = out + '.txt'; open(l, 'w').write(''.join(f"file '{f}'\n" for f in files))
    run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', l] + (['-c', 'copy'] if copy else []) + [out])

def overlay_heading(k, vin, vout):
    h = label_png(HEAD[k], f'{O}/h{k:02d}.png', accent=(239, 68, 68, 255) if k == 17 else (250, 204, 21, 255))
    run(['ffmpeg', '-v', 'error', '-y', '-i', vin, '-loop', '1', '-i', h, '-filter_complex',
         "[1:v]format=rgba,fade=in:st=0.2:d=0.4:alpha=1[h];[0:v][h]overlay=W-w-36:H-h-34:shortest=1,format=yuv420p",
         '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', vout])

def three_or_slate(k, D, raw):
    if os.path.exists(THREE[k]):
        run(['ffmpeg', '-v', 'error', '-y', '-i', THREE[k], '-vf', 'scale=1920:1080,fps=30,tpad=stop_mode=clone:stop_duration=6,format=yuv420p',
             '-t', f'{D:.3f}', '-an', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', raw]); return
    p = label_png(f'3D  ·  P{k}  (models pending)', f'{O}/slate{k}.png', 54)
    run(['ffmpeg', '-v', 'error', '-y', '-f', 'lavfi', '-i', f'color=c=0x1e293b:s=1920x1080:r=30:d={D:.3f}', '-i', p, '-filter_complex',
         '[0:v][1:v]overlay=(W-w)/2:(H-h)/2,format=yuv420p', '-t', f'{D:.3f}', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', raw])

if __name__ == '__main__':
    only = [int(a) for a in sys.argv[1:]]
    MAP = []; t = 0.0; V = []; A = []; NB = []
    for k in range(NP):
        NB.append(round(t, 3))
        raw = f'{O}/R{k:02d}.mp4'; ao = f'{O}/A{k:02d}.wav'; vo = f'{O}/V{k:02d}.mp4'
        if k in BEATS:
            if only and k not in only:
                t1 = t + sum(beat_D(b)[2] for b in BEATS[k])
                for b in BEATS[k]: pass
            else:
                vids, auds, t1 = para_beats(k, t, MAP); concat(vids, raw); concat(auds, ao)
        else:
            p0, p1 = PST[k], PEND[k]; D = p1 - p0 + (ENDHOLD if k == NP - 1 else 0)
            for s in [i for i, (p, _, _) in enumerate(S) if p == k]: MAP.append([ST[s], t + ST[s] - p0])
            t1 = t + D
            if not only or k in only:
                three_or_slate(k, D, raw)
                run(['ffmpeg', '-v', 'error', '-y', '-i', WAV, '-af', f'atrim=start={p0:.3f}:duration={p1 - p0:.3f},asetpts=PTS-STARTPTS,apad',
                     '-t', f'{D:.3f}', '-ar', '24000', '-ac', '1', ao])
        if not only or k in only:
            if k in HEAD: overlay_heading(k, raw, vo)
            elif k == NP - 1 and os.path.exists(f'{O}/cta.mov'):
                run(['ffmpeg', '-v', 'error', '-y', '-i', raw, '-i', f'{O}/cta.mov', '-filter_complex', '[0:v][1:v]overlay=0:0:eof_action=pass,format=yuv420p',
                     '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', vo])
            else: subprocess.run(['cp', raw, vo])
        V.append(vo); A.append(ao); print(k, round(t, 2), '->', round(t1, 2), flush=True); t = t1
    MAP.append([END, t]); NB.append(round(t, 3)); MAP.sort()
    json.dump({'map': MAP, 'bounds': NB}, open(f'{O}/map.json', 'w'))
    if not only:
        concat(V, f'{O}/video.mp4'); concat(A, f'{O}/narr.wav')
    print('total', t)

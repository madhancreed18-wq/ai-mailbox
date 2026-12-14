"""EP29 screen-clip edit: per paragraph, map narration time -> clip time (piecewise), zoom windows, PIP for 3D.
Window = (x, y, w) in source pixels (h = w*9/16). Pieces: (narr_a, narr_b, clip, src_a, src_b, win_from, win_to)."""
import subprocess, os, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from remap29 import R
U = '/mnt/user-data/uploads/'
C = {'c1': 'eb713218-2026-12-12_13-10-54.mp4', 'c2': '54d60e66-2026-12-12_22-50-39.mp4', 'c3a': '1c314e33-2026-12-13_11-22-56.mp4',
     'c3b': '30a4c4d3-2026-12-13_11-23-21.mp4', 'c3c': '0fc508a7-2026-12-13_11-26-27.mp4', 'c3d': '0171cbd6-2026-12-13_11-27-28.mp4',
     'c3e': '9775d58c-2026-12-13_11-30-07.mp4', 'c7': '10bb5f63-2026-12-13_11-40-08.mp4', 'c8': '1458d62d-2026-12-13_11-42-25.mp4',
     'c9a': '0e92d3ee-2026-12-13_11-43-18.mp4', 'c9b': '744773f8-2026-12-13_11-45-00.mp4', 'c10': '74067c35-2026-12-13_11-53-08.mp4',
     'c13': '3b992b9d-2026-12-13_23-33-42.mp4', 'c16': 'e2d730e6-2026-12-14_10-22-12.mp4'}
OUT = '/tmp/e29'; os.makedirs(OUT, exist_ok=True)
FULL = (53, 0, 1813)                       # taskbar cropped
WEB_MENU = (330, 110, 1240); WEB_DL = (90, 140, 1000); WEB_RES = (90, 160, 1000); WEB_TERMS = (200, 300, 1250)
DLG = (560, 330, 800)                      # ISPSoft dialogs centre
TREE = (0, 90, 620); SYMDLG = (470, 380, 1000); TABLE = (370, 90, 1100)
LAD = (100, 90, 1040); LADZ = (150, 120, 760); COMPILE = (0, 640, 680)
WR = (175, 160, 700); EXP = (190, 100, 768); INST = (650, 280, 704)
COMM = (300, 60, 1300); COMMDLG = (900, 120, 1000); TOOL = (150, 20, 760); STOPC = (260, 120, 560)

P = {
 1: [(21.58, 22.32, 'c1', 0, 1.0, FULL, FULL), (22.32, 23.49, 'c1', 1.0, 7.5, FULL, FULL), (23.49, 24.31, 'c1', 9.5, 13.0, FULL, WEB_MENU),
     (24.31, 25.72, 'c1', 13.0, 21.0, WEB_MENU, WEB_DL), (25.72, 28.66, 'c1', 21.0, 26.3, WEB_DL, WEB_RES), (28.66, 32.10, 'c1', 26.3, 28.0, WEB_RES, WEB_RES),
     (32.10, 37.68, 'c1', 28.0, 28.0, WEB_RES, (90, 200, 700)), (37.68, 40.25, 'c1', 30.5, 37.4, FULL, WEB_TERMS)],
 2: [(40.25, 43.76, 'c2', 0, 8.0, FULL, WEB_DL), (43.76, 46.54, 'c2', 9.2, 12.3, WEB_DL, WEB_RES), (46.54, 57.19, 'c2', 12.3, 18.2, WEB_RES, WEB_TERMS),
     (57.19, 59.91, 'c2', 18.2, 19.4, WEB_TERMS, WEB_TERMS)],
 3: [(59.91, 62.07, 'c3a', 1.0, 19.0, WR, WR), (62.07, 65.90, 'c3b', 0, 12.0, WR, WR), (65.90, 67.15, 'c3c', 4.0, 20.0, EXP, EXP),
     (67.15, 68.13, 'c3d', 0, 12.5, INST, INST), (68.13, 72.65, 'c3d', 34.0, 155.0, INST, INST), (72.65, 73.70, 'c3e', 0, 50.0, INST, INST),
     (73.70, 76.90, 'c3e', 50.0, 163.0, INST, INST)],
 7: [(120.00, 121.98, 'c7', 3.7, 7.4, (560, 250, 800), (560, 250, 800)), (121.98, 123.41, 'c7', 9.3, 14.9, FULL, (0, 60, 760)), (123.41, 124.64, 'c7', 14.9, 19.0, DLG, DLG),
     (124.64, 126.14, 'c7', 19.0, 21.0, DLG, DLG), (126.14, 127.72, 'c7', 21.0, 25.0, DLG, DLG), (127.72, 134.80, 'c7', 25.0, 26.0, DLG, (700, 400, 560)),
     (134.80, 135.74, 'c7', 26.0, 27.9, DLG, DLG)],
 8: [(135.74, 137.51, 'c8', 0, 9.6, FULL, TREE), (137.51, 140.02, 'c8', 9.6, 11.0, TREE, TREE), (140.02, 144.17, 'c8', 11.0, 18.3, TREE, TREE),
     (144.17, 147.82, 'c8', 18.3, 23.0, TREE, TREE), (147.82, 149.67, 'c8', 23.0, 24.4, TREE, TREE), (149.67, 155.14, 'c8', 24.4, 26.0, TREE, TREE),
     (155.14, 157.54, 'c8', 26.0, 29.0, TREE, FULL)],
 9: [(157.54, 159.66, 'c9a', 0, 3.6, TABLE, TABLE), (159.66, 168.52, 'c9a', 3.6, 28.0, SYMDLG, SYMDLG), (168.52, 170.83, 'c9a', 28.0, 50.0, SYMDLG, SYMDLG),
     (170.83, 172.26, 'c9a', 50.0, 86.0, SYMDLG, TABLE), (172.26, 175.50, 'c9b', 0, 62.0, TABLE, TABLE), (175.50, 180.84, 'c9b', 62.0, 62.0, TABLE, (370, 90, 760))],
 10: [(180.84, 183.82, 'c10', 8.0, 54.0, TABLE, FULL), (183.82, 190.63, 'c10', 54.0, 235.0, LAD, LAD)],
 11: [(190.63, 198.54, 'c10', 235.0, 262.0, LAD, LADZ), (198.54, 203.62, 'c10', 262.0, 290.0, LADZ, LAD), (203.62, 207.20, 'c10', 290.0, 290.0, LAD, LAD)],
 12: [(207.20, 209.12, 'c10', 290.0, 300.0, FULL, FULL), (209.12, 218.34, 'c10', 300.0, 304.0, FULL, COMPILE), (218.34, 222.32, 'c10', 304.0, 309.0, COMPILE, LAD)],
 13: [(222.32, 227.00, 'c13', 29.0, 33.0, LAD, LAD), (227.00, 229.42, 'c13', 5.8, 11.0, COMM, COMM), (229.42, 230.90, 'c13', 11.0, 14.0, COMM, COMMDLG),
      (230.90, 235.92, 'c13', 14.0, 22.5, COMMDLG, COMMDLG), (235.92, 237.06, 'c13', 22.5, 28.0, COMMDLG, COMM), (237.06, 240.20, 'c13', 33.0, 39.0, FULL, (640, 260, 1000)),
      (240.20, 246.20, 'img', 0, 0, None, None)],
 14: [(246.20, 247.75, 'c13', 40.0, 52.0, FULL, FULL), (247.75, 248.32, 'c13', 55.0, 58.0, FULL, LAD), (248.32, 250.08, 'c13', 58.0, 61.0, LAD, LAD),
      (250.08, 255.63, 'c13', 61.0, 64.0, LAD, LAD), (255.63, 266.0, 'c13', 64.0, 64.0, LAD, STOPC), (266.0, 272.0, 'c13', 64.0, 64.0, STOPC, LAD)],
 15: [(272.00, 274.04, 'c13', 104.0, 117.0, LAD, LAD), (274.04, 275.30, 'c13', 117.0, 152.0, FULL, FULL), (275.30, 277.10, 'c13', 152.0, 152.0, FULL, LAD),
      (277.10, 280.72, 'c13', 64.5, 67.5, TOOL, TOOL), (280.72, 287.84, 'c13', 67.5, 67.5, TOOL, LAD), (287.84, 291.46, 'c13', 157.0, 162.0, LAD, LAD),
      (291.46, 296.23, 'c13', 162.0, 169.0, LAD, LAD), (296.23, 301.06, 'c13', 169.0, 173.0, LAD, LAD), (301.06, 307.12, 'c13', 173.0, 178.5, LAD, LAD),
      (307.12, 311.66, 'c13', 178.5, 182.0, LAD, LAD), (311.66, 315.46, 'c13', 182.0, 186.0, LAD, LAD)],
 16: [(315.46, 316.86, 'c16', 0, 4.5, LAD, LAD), (316.86, 318.51, 'c16', 4.5, 8.0, LAD, LAD), (318.51, 320.23, 'c16', 8.0, 14.5, LAD, LAD),
      (320.23, 324.38, 'c16', 14.5, 16.0, LAD, (300, 150, 640)), (324.38, 327.80, 'c16', 16.0, 19.5, (300, 150, 640), LAD), (327.80, 330.74, 'c16', 19.5, 25.0, LAD, LAD)],
}
PIP = {14: 'sim14', 15: 'sim15', 16: 'sim16'}
IMG10061 = U + 'f54f5361-image.png'

def zexpr(w1, w2, dz):
    e = f"if(lt(it,{dz}),(3*pow(it/{dz},2)-2*pow(it/{dz},3)),1)"
    return lambda a, b: f"({a}+({b}-{a})*{e})"

def piece(i, k, pc):
    na, nb, clip, sa, sb, w1, w2 = pc
    na, nb = R(na), R(nb)
    dur = nb - na; out = f'{OUT}/p{k:02d}_{i:02d}.mp4'
    if clip == 'img':
        vf = (f"crop=iw:ih*0.42:0:ih*0.58,scale=1820:-1,pad=1920:1080:(ow-iw)/2:(oh-ih)/2:color=#0f172a,loop=-1:1,fps=30,"
              f"zoompan=z='1+0.18*min(1,on/{int(dur*30)})':x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2':d=1:s=1920x1080:fps=30,format=yuv420p")
        cmd = ['ffmpeg', '-v', 'error', '-y', '-i', IMG10061, '-vf', vf, '-t', f'{dur:.3f}', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', out + '.tmp.mp4']
    else:
        src = U + C[clip]; freeze = sb - sa < 0.05
        speed = (sb - sa) / dur if not freeze else 0
        dz = min(0.7, dur * 0.5)
        L = zexpr(0, 0, dz)
        z = f"1920/{L(w1[2], w2[2])}"; x = L(w1[0], w2[0]); y = L(w1[1], w2[1])
        if freeze:
            pre = "trim=end_frame=1,loop=-1:1,setpts=N/30/TB,"
            inp = ['-ss', f'{sa:.3f}', '-i', src]
        else:
            pre = f"setpts=(PTS-STARTPTS)/{speed:.5f},"
            inp = ['-ss', f'{sa:.3f}', '-t', f'{sb - sa + 0.2:.3f}', '-i', src]
        vf = (pre + "fps=30,scale=1920:1080," +
              f"zoompan=z='{z}':x='{x}':y='{y}':d=1:s=1920x1080:fps=30,tpad=stop_mode=clone:stop_duration=5,format=yuv420p")
        cmd = ['ffmpeg', '-v', 'error', '-y'] + inp + ['-an', '-vf', vf, '-t', f'{dur:.3f}', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', out + '.tmp.mp4']
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode: print('ERR', k, i, r.stderr[-800:]); return None
    os.replace(out + '.tmp.mp4', out); return out

def para(k):
    outs = [piece(i, k, pc) for i, pc in enumerate(P[k])]
    lst = f'{OUT}/l{k:02d}.txt'; open(lst, 'w').write(''.join(f"file '{o}'\n" for o in outs if o))
    pa = f'{OUT}/P{k:02d}_screen.mp4'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', pa])
    if k in PIP:
        sim = f'/tmp/r29/{PIP[k]}.mp4'
        if not os.path.exists(sim): print('no 3D yet for', k); return pa
        fo = f'{OUT}/P{k:02d}.mp4'
        fc = ("[1:v]scale=480:540,pad=490:550:5:5:color=#f8fafc[pp];[0:v][pp]overlay=1420:515:shortest=1,format=yuv420p")
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', pa, '-i', sim, '-filter_complex', fc, '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', fo + '.tmp.mp4'])
        os.replace(fo + '.tmp.mp4', fo); return fo
    fo = f'{OUT}/P{k:02d}.mp4'; os.replace(pa, fo); return fo

if __name__ == '__main__':
    ks = [int(a) for a in sys.argv[1:]] or sorted(P)
    for k in ks:
        print(k, para(k), flush=True)

"""EP29 assembly: paragraph videos -> concat -> progress bar -> narration + SFX -> music -> intro -> loudnorm."""
import subprocess, os, sys
R = '/tmp/r29'; E = '/tmp/e29'; O = '/tmp/out29'; os.makedirs(O, exist_ok=True)
REPO = '/home/claude/madhancreed18-wq/ai-mailbox'; EP = REPO + '/episodes/29-ispsoft-first-program'
B = [0, 21.58, 40.25, 59.91, 76.9, 92.91, 105.91, 120, 135.74, 157.54, 180.84, 190.63, 207.2, 222.32, 246.2, 272, 315.46, 330.74, 339.31, 347.33, 353.71]
THREE = {0: 'intro', 4: 'req', 5: 'io', 6: 'nc', 17: 'real', 18: 'sum', 19: 'cta'}
run = lambda c: subprocess.run(c, check=True)
def dur(f): return float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f]).decode())
parts = []
for k in range(20):
    f = f'{R}/{THREE[k]}.mp4' if k in THREE else f'{E}/P{k:02d}.mp4'
    want = B[k + 1] - B[k]; d = dur(f)
    g = f'{O}/n{k:02d}.mp4'
    # normalise every part to exact length / 1920x1080 / 30 fps
    run(['ffmpeg', '-v', 'error', '-y', '-i', f, '-vf', f'scale=1920:1080,fps=30,tpad=stop_mode=clone:stop_duration=3,format=yuv420p', '-t', f'{want:.3f}', '-an',
         '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', g])
    print(k, round(d, 2), '->', round(want, 2)); parts.append(g)
open(f'{O}/list.txt', 'w').write(''.join(f"file '{p}'\n" for p in parts))
T = B[-1]
# progress bar (thin, bottom) + chapter ticks
ticks = ''.join(f",drawbox=x={int(b / T * 1920)}:y=1072:w=3:h=8:color=white@0.8:t=fill" for b in B[1:-1])
run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', f'{O}/list.txt', '-vf',
     f"drawbox=x=0:y=1072:w=1920:h=8:color=black@0.35:t=fill,drawbox=x=0:y=1072:w='t/{T}*1920':h=8:color=#facc15:t=fill{ticks}",
     '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', f'{O}/v.mp4'])
run(['python3', f'{EP}/src/sfx29.py', f'{O}/v.mp4', f'{EP}/recording-ep29/sentences-fixed.txt', f'{EP}/ep29.wav', f'{O}/a.mp4'])
run(['python3', REPO + '/tools/musicmix.py', f'{O}/a.mp4', REPO + '/assets/brand/music/bg-technology-atlasaudio-631954.mp3', f'{O}/m.mp4', '-22', '3'])
run(['python3', REPO + '/tools/add_intro.py', f'{O}/m.mp4', f'{O}/i.mp4', '--at', '21.58'])
run(['python3', REPO + '/tools/loudnorm.py', f'{O}/i.mp4', f'{O}/EP29-ispsoft-first-program.mp4'])
print('done', dur(f'{O}/EP29-ispsoft-first-program.mp4'))

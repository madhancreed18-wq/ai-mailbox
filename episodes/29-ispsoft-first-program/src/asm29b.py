"""EP29 assembly: paragraph videos -> concat -> progress bar -> narration + SFX -> music -> intro -> loudnorm."""
import subprocess, os, sys
R = '/tmp/r29'; E = '/tmp/e29'; O = '/tmp/out29'; os.makedirs(O, exist_ok=True)
REPO = '/home/claude/madhancreed18-wq/ai-mailbox'; EP = REPO + '/episodes/29-ispsoft-first-program'
B = [0, 17.96, 40.61, 59.16, 76.92, 92.9, 106.29, 119.63, 135.73, 158.21, 183.82, 200.01, 216.24, 225.07, 245.86, 271.38, 307.12, 322.69, 334.26, 347.32, 353.71]
THREE = {0: 'intro', 4: 'req', 5: 'io', 6: 'nc', 17: 'real', 18: 'sum', 19: 'cta'}
run = lambda c: subprocess.run(c, check=True)
def dur(f): return float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f]).decode())
run(['python3', f'{EP}/src/sfx29b.py', '/tmp/e29b/video.mp4', f'{EP}/recording-ep29/sentences-long.txt', '/tmp/e29b/narr.wav', f'{O}/a.mp4'])
run(['python3', REPO + '/tools/musicmix.py', f'{O}/a.mp4', REPO + '/assets/brand/music/bg-technology-atlasaudio-631954.mp3', f'{O}/m.mp4', '-22', '3'])
run(['python3', REPO + '/tools/add_intro.py', f'{O}/m.mp4', f'{O}/i.mp4', '--at', '17.96'])
run(['python3', REPO + '/tools/loudnorm.py', f'{O}/i.mp4', f'{O}/EP29-ispsoft-first-program-v3.mp4'])
print('done', dur(f'{O}/EP29-ispsoft-first-program-v3.mp4'))

"""Profinet assembly: chunks -> end hold + CTA overlay on the last chunk -> concat -> narration+SFX -> music -> intro (29.85) -> loudnorm."""
import subprocess, os, glob
REPO = '/home/claude/madhancreed18-wq/ai-mailbox'; EP = REPO + '/episodes/34-profinet'; S = EP + '/src'; S31 = REPO + '/episodes/31-modbus-rtu/src'; O = '/tmp/out34'; os.makedirs(O, exist_ok=True)
run = lambda c: subprocess.run(c, check=True)
def dur(f): return float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f]).decode())
ch = sorted(glob.glob('/tmp/r34/out/[0-9][0-9][0-9].mp4')); assert len(ch) == 24, len(ch)
LAST0 = 340.3 - dur(ch[-1]); HOLD = 4.0; C0 = 337.5; T1 = 340.3 + HOLD; TOT = T1 - C0
os.makedirs('/tmp/e31', exist_ok=True)
run(['python3', S31 + '/cta31.py', str(338.73 - C0), str(339.23 - C0), str(339.57 - C0), f'{TOT:.3f}'])
run(['ffmpeg', '-v', 'error', '-y', '-i', ch[-1], '-itsoffset', str(C0 - LAST0), '-i', '/tmp/e31/cta.mov', '-filter_complex', f'[0:v]tpad=stop_mode=clone:stop_duration={HOLD}[b];[b][1:v]overlay=0:0:eof_action=pass[v]', '-map', '[v]',
     '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', '-r', '30', f'{O}/last.mp4'])
open(f'{O}/list.txt', 'w').write(''.join(f"file '{c}'\n" for c in ch[:-1]) + f"file '{O}/last.mp4'\n")
run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', f'{O}/list.txt', '-c', 'copy', f'{O}/video.mp4'])
run(['python3', S + '/sfx34.py', f'{O}/video.mp4', EP + '/ep34.wav', f'{O}/a34.mp4'])
run(['python3', REPO + '/tools/musicmix.py', f'{O}/a34.mp4', REPO + '/assets/brand/music/bg-technology-atlasaudio-631954.mp3', f'{O}/m34.mp4', '-22', '3'])
run(['python3', REPO + '/tools/add_intro.py', f'{O}/m34.mp4', f'{O}/i34.mp4', '--at', '29.85'])
run(['python3', REPO + '/tools/loudnorm.py', f'{O}/i34.mp4', f'{O}/EP-profinet.mp4'])
print('done', dur(f'{O}/EP-profinet.mp4'))

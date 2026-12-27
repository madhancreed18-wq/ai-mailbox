"""Profibus assembly: chunks -> end hold + CTA overlay on the last chunk -> concat -> narration+SFX -> music -> intro (23.45) -> loudnorm."""
import subprocess, os, glob
REPO = '/home/claude/madhancreed18-wq/ai-mailbox'; EP = REPO + '/episodes/36-ethernet-ip'; S = EP + '/src'; S31 = REPO + '/episodes/31-modbus-rtu/src'; O = '/tmp/out36'; os.makedirs(O, exist_ok=True)
run = lambda c: subprocess.run(c, check=True)
def dur(f): return float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f]).decode())
ch = sorted(glob.glob('/tmp/r36/out/[0-9][0-9][0-9].mp4')); NJ = len(open('/tmp/r36/jobs.txt').read().split('\n')) - 1; assert len(ch) == NJ, (len(ch), NJ)
END = 273.7; LAST0 = END - dur(ch[-1]); HOLD = 4.0; C0 = 271.0; T1 = END + HOLD; TOT = T1 - C0
os.makedirs('/tmp/e31', exist_ok=True)
run(['python3', S31 + '/cta31.py', str(272.18 - C0), str(272.51 - C0), str(272.94 - C0), f'{TOT:.3f}'])
run(['ffmpeg', '-v', 'error', '-y', '-i', ch[-1], '-itsoffset', str(C0 - LAST0), '-i', '/tmp/e31/cta.mov', '-filter_complex', f'[0:v]tpad=stop_mode=clone:stop_duration={HOLD}[b];[b][1:v]overlay=0:0:eof_action=pass[v]', '-map', '[v]',
     '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', '-r', '30', f'{O}/last.mp4'])
open(f'{O}/list.txt', 'w').write(''.join(f"file '{c}'\n" for c in ch[:-1]) + f"file '{O}/last.mp4'\n")
run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', f'{O}/list.txt', '-c', 'copy', f'{O}/video.mp4'])
run(['python3', S + '/sfx36.py', f'{O}/video.mp4', EP + '/ep36.wav', f'{O}/a36.mp4'])
run(['python3', REPO + '/tools/musicmix.py', f'{O}/a36.mp4', REPO + '/assets/brand/music/bg-technology-atlasaudio-631954.mp3', f'{O}/m36.mp4', '-22', '3'])
run(['python3', REPO + '/tools/add_intro.py', f'{O}/m36.mp4', f'{O}/i36.mp4', '--at', '24.2'])
run(['python3', REPO + '/tools/loudnorm.py', f'{O}/i36.mp4', f'{O}/EP-ethernet-ip.mp4'])
print('done', dur(f'{O}/EP-ethernet-ip.mp4'))

"""EP31 assembly: chunks -> CTA overlay on last chunk -> concat -> narration+SFX -> music -> intro -> loudnorm."""
import subprocess, os, glob
REPO = '/home/claude/madhancreed18-wq/ai-mailbox'; EP = REPO + '/episodes/31-modbus-rtu'; S = EP + '/src'; O = '/tmp/out31'; os.makedirs(O, exist_ok=True)
run = lambda c: subprocess.run(c, check=True)
def dur(f): return float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f]).decode())
C0 = 876.2; TOT = 895.3 - C0
if not os.path.exists('/tmp/e31/cta.mov'):
    run(['python3', S + '/cta31.py', str(878.16 - C0), str(882.54 - C0), str(887.92 - C0), f'{TOT:.3f}'])
ch = sorted(glob.glob('/tmp/r31/out/[0-9][0-9][0-9].mp4')); assert len(ch) == 38, len(ch)
last = ch[-1]; off = C0 - 866.2
run(['ffmpeg', '-v', 'error', '-y', '-i', last, '-itsoffset', str(off), '-i', '/tmp/e31/cta.mov', '-filter_complex', '[0:v][1:v]overlay=0:0:eof_action=pass[v]', '-map', '[v]',
     '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', '-r', '30', f'{O}/last.mp4'])
open(f'{O}/list.txt', 'w').write(''.join(f"file '{c}'\n" for c in ch[:-1]) + f"file '{O}/last.mp4'\n")
run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', f'{O}/list.txt', '-c', 'copy', f'{O}/video.mp4'])
run(['python3', S + '/sfx31.py', f'{O}/video.mp4', EP + '/ep31.wav', f'{O}/a31.mp4'])
run(['python3', REPO + '/tools/musicmix.py', f'{O}/a31.mp4', REPO + '/assets/brand/music/bg-technology-atlasaudio-631954.mp3', f'{O}/m31.mp4', '-22', '3'])
run(['python3', REPO + '/tools/add_intro.py', f'{O}/m31.mp4', f'{O}/i31.mp4', '--at', '88.5'])
run(['python3', REPO + '/tools/loudnorm.py', f'{O}/i31.mp4', f'{O}/EP31-modbus-rtu.mp4'])
print('done', dur(f'{O}/EP31-modbus-rtu.mp4'))

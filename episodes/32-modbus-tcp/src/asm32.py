"""EP32 assembly: chunks -> CTA overlay on last chunk -> concat -> narration+SFX -> music -> intro (at 134.7) -> loudnorm."""
import subprocess, os, glob
REPO = '/home/claude/madhancreed18-wq/ai-mailbox'; EP = REPO + '/episodes/32-modbus-tcp'; S = EP + '/src'; S31 = REPO + '/episodes/31-modbus-rtu/src'; O = '/tmp/out32'; os.makedirs(O, exist_ok=True)
run = lambda c: subprocess.run(c, check=True)
def dur(f): return float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f]).decode())
C0 = 519.4; T1 = 531.1; TOT = T1 - C0; LAST0 = 509.8
os.makedirs('/tmp/e32', exist_ok=True)
if not os.path.exists('/tmp/e32/cta.mov'):
    run(['python3', S31 + '/cta31.py', str(520.85 - C0), str(523.33 - C0), str(528.43 - C0), f'{TOT:.3f}'])
    os.rename('/tmp/e31/cta.mov', '/tmp/e32/cta.mov')
ch = sorted(glob.glob('/tmp/r32/out/[0-9][0-9][0-9].mp4')); assert len(ch) == 22, len(ch)
run(['ffmpeg', '-v', 'error', '-y', '-i', ch[-1], '-itsoffset', str(C0 - LAST0), '-i', '/tmp/e32/cta.mov', '-filter_complex', '[0:v][1:v]overlay=0:0:eof_action=pass[v]', '-map', '[v]',
     '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', '-r', '30', f'{O}/last.mp4'])
open(f'{O}/list.txt', 'w').write(''.join(f"file '{c}'\n" for c in ch[:-1]) + f"file '{O}/last.mp4'\n")
run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', f'{O}/list.txt', '-c', 'copy', f'{O}/video.mp4'])
run(['python3', S + '/sfx32.py', f'{O}/video.mp4', EP + '/ep32-edit.wav', f'{O}/a32.mp4'])
run(['python3', REPO + '/tools/musicmix.py', f'{O}/a32.mp4', REPO + '/assets/brand/music/bg-technology-atlasaudio-631954.mp3', f'{O}/m32.mp4', '-22', '3'])
run(['python3', REPO + '/tools/add_intro.py', f'{O}/m32.mp4', f'{O}/i32.mp4', '--at', '134.7'])
run(['python3', REPO + '/tools/loudnorm.py', f'{O}/i32.mp4', f'{O}/EP32-modbus-tcp.mp4'])
print('done', dur(f'{O}/EP32-modbus-tcp.mp4'))

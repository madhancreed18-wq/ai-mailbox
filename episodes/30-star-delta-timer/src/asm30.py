"""EP30 assembly: CTA overlay frames -> edit30 (all paragraphs) -> SFX -> music -> intro -> loudnorm."""
import subprocess, os, json
REPO = '/home/claude/madhancreed18-wq/ai-mailbox'; EP = REPO + '/episodes/30-star-delta-timer'; S = EP + '/src'; O = '/tmp/out29'
run = lambda c: subprocess.run(c, check=True)
def dur(f): return float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f]).decode())
ST = [float(l.split('|')[2]) for l in open(EP + '/recording-ep30/sentences-long.txt')]
W = {}
for l in open(EP + '/recording-ep30/timing-long.txt'):
    p = l.strip().split('|')
    if int(p[1]) == 20: W.setdefault(p[5].lower().strip('.,'), float(p[3]))
p0 = ST[166]; D20 = (ST[-1] + 10) - p0
D20 = 411.51 - p0
run(['python3', S + '/cta30.py', str(W['like'] - p0), str(W['share'] - p0), str(W['subscribe'] - p0), f'{D20:.3f}'])
run(['python3', S + '/edit30.py'])
run(['python3', S + '/sfx30.py', '/tmp/e30b/video.mp4', '/tmp/e30b/narr.wav', f'{O}/a30.mp4'])
run(['python3', REPO + '/tools/musicmix.py', f'{O}/a30.mp4', REPO + '/assets/brand/music/bg-technology-atlasaudio-631954.mp3', f'{O}/m30.mp4', '-22', '3'])
b1 = json.load(open('/tmp/e30b/map.json'))['bounds'][1]
run(['python3', REPO + '/tools/add_intro.py', f'{O}/m30.mp4', f'{O}/i30.mp4', '--at', str(b1)])
run(['python3', REPO + '/tools/loudnorm.py', f'{O}/i30.mp4', f'{O}/EP30-star-delta-timer-v1.mp4'])
print('done', dur(f'{O}/EP30-star-delta-timer-v1.mp4'))

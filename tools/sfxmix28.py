import json,sys,subprocess,csv
from collections import defaultdict
# usage: sfxmix28.py video sentences-fixed.txt narr.wav out.mp4 key-events.csv
vid,sent,narr,out,kev=sys.argv[1:6]
d=defaultdict(list)
for l in open(sent):
  p=l.strip().split('|')
  if len(p)>=4:d[int(p[1])].append(float(p[2]))
X='/home/claude/work/sfx/'
ev=[(.4,'click',.35),(d[0][5],'whoosh2',.25)]+[(max(0,d[k][0]-.6),'whoosh2',.16) for k in range(1,27) if k in d]
seen=[]
for r in csv.DictReader(open(kev)):
  t=float(r['start'])
  if all(abs(t-s)>1.2 for s in seen):seen.append(t)
ev+=[(t,'pop',.18) for t in seen]
ins=['-i',vid,'-i',narr];fl=[];lab=[]
for i,(t,n,v) in enumerate(ev):
  ins+=['-i',X+n+'.wav'];ms=int(max(0,t)*1000);fl.append(f'[{i+2}:a]aresample=24000,adelay={ms}|{ms},volume={v}[s{i}]');lab.append(f'[s{i}]')
fc=';'.join(fl)+';'+''.join(lab)+f'amix=inputs={len(ev)}:normalize=0,alimiter=limit=0.45:attack=2:release=60:level=0[sb];[1:a]aresample=24000[nv];[nv][sb]amix=inputs=2:normalize=0:duration=first[a]'
subprocess.run(['ffmpeg','-v','error','-y',*ins,'-filter_complex',fc,'-map','0:v','-map','[a]','-c:v','copy','-c:a','aac','-b:a','192k','-shortest',out],check=True)
print('mixed',len(ev),'sfx')

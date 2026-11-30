import json,sys,subprocess
from collections import defaultdict
vid,sent,narr,out,which=sys.argv[1:6]
A=json.load(open(sent));d=defaultdict(list)
for a,b,k in A:d[k].append(a)
T=lambda k,i:d[k][min(i,len(d[k])-1)];PS=lambda k:max(0,d[k][0]-.25)
X='/home/claude/work/sfx/';ev=[]
if which=='long':
  ev+=[(T(0,2),'buzz',.35),(T(0,3),'tick',.35),(T(0,4),'ding',.3),(T(0,5),'pop',.4)]
  ev+=[(PS(k)-.8,'whoosh2',.22) for k in (1,2,3,7,10,11,13,14)]
  ev+=[(T(1,i),'pop',.3) for i in (1,3,6)]+[(T(1,5)+.6,'clunk',.35),(T(1,8)+1.4,'clunk',.35)]
  ev+=[(T(2,4)+1.4,'clunk',.4)]+[(T(2,8+i),'pop',.4) for i in range(3)]+[(T(2,11),'ding',.3)]
  ev+=[(T(4,2),'tick',.35),(T(4,4),'clunk',.3),(T(5,2),'tick',.35),(T(5,3),'pop',.35),(T(6,0),'buzz',.35),(T(6,2),'clunk',.3),(T(6,6),'buzz',.3)]
  ev+=[(T(7,1),'ding',.3),(T(7,2),'ding',.3),(T(8,1),'tick',.35),(T(8,3),'clunk',.4),(T(9,0),'tick',.35),(T(9,3),'clunk',.3),(T(9,4),'ding',.4)]
  ev+=[(T(10,i),'pop',.35) for i in (1,2,3)]
  ev+=[(T(11,1)+.6,'ding',.5),(T(11,3)+.9,'clunk',.4),(T(11,4)+1.0,'clunk',.4),(T(12,0),'pop',.35),(T(12,2),'pop',.35)]
  ev+=[(T(13,2),'pop',.4),(T(13,3),'pop',.4),(PS(14)+.2,'pop',.4)]
else:
  ev+=[(T(0,1),'clunk',.4),(T(0,3),'buzz',.35),(T(1,1),'pop',.35),(T(2,0),'tick',.35),(PS(3),'pop',.4),(PS(4)-.7,'whoosh2',.25),(PS(4),'ding',.35),(PS(5),'pop',.4)]
ins=['-i',vid,'-i',narr];fl=[];lab=[]
for i,(t,n,v) in enumerate(ev):
  ins+=['-i',X+n+'.wav'];ms=int(max(0,t)*1000);fl.append(f'[{i+2}:a]aresample=24000,adelay={ms}|{ms},volume={v}[s{i}]');lab.append(f'[s{i}]')
fc=';'.join(fl)+';[1:a]'+''.join(lab)+f'amix=inputs={len(ev)+1}:normalize=0:duration=first,alimiter=limit=0.95[a]'
subprocess.run(['ffmpeg','-v','error','-y',*ins,'-filter_complex',fc,'-map','0:v','-map','[a]','-c:v','copy','-c:a','aac','-b:a','192k','-shortest',out],check=True)
print('mixed',len(ev),'sfx')

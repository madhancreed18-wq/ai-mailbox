import json,sys,subprocess
from collections import defaultdict
vid,sent,narr,out,which=sys.argv[1:6]
A=json.load(open(sent));d=defaultdict(list)
for a,b,k in A:d[k].append(a)
T=lambda k,i:d[k][min(i,len(d[k])-1)];PS=lambda k:max(0,d[k][0]-.25)
X='/home/claude/work/sfx/';ev=[]
if which=='long':
  import os;HS=json.load(open(os.path.join(os.path.dirname(sent),'hold-long.json')))['X']
  ev+=[(T(0,2)+.6,'click',.4),(T(0,7),'buzz',.3),(T(0,10),'ding',.3),(T(0,14),'buzz',.25)]
  ev+=[(PS(k)-.8,'whoosh2',.2) for k in (1,2,3,4,7,8,10,11,12,13,14,15,16,18,19)]+[(HS-.9,'whoosh2',.2)]
  ev+=[(T(2,1+i),'pop',.28) for i in range(3)]+[(T(3,1+i),'pop',.25) for i in range(4)]+[(T(3,5)+1,'click',.35)]
  ev+=[(T(7,4),'pop',.3),(T(7,6),'pop',.3),(T(7,8),'pop',.3)]
  ev+=[(T(8,2)+.3,'click',.35),(T(8,11),'buzz',.3),(T(10,4),'tick',.3),(T(10,13),'buzz',.3),(T(13,3),'ding',.3)]
  ev+=[(T(14,1)+.2,'click',.35),(T(14,10),'tick',.3),(T(14,16),'ding',.35),(T(16,2)+.4,'ding',.45),(T(17,9),'buzz',.25),(T(17,11),'buzz',.25),(PS(19)+1.2,'pop',.3),(PS(19)+2.4,'pop',.3)]
else:
  ev+=[(T(1,1)+.4,'click',.4),(T(2,2),'buzz',.3),(T(3,0),'ding',.3),(PS(4)-.7,'whoosh2',.22),(T(4,0),'pop',.35)]
ins=['-i',vid,'-i',narr];fl=[];lab=[]
for i,(t,n,v) in enumerate(ev):
  ins+=['-i',X+n+'.wav'];ms=int(max(0,t)*1000);fl.append(f'[{i+2}:a]aresample=24000,adelay={ms}|{ms},volume={v}[s{i}]');lab.append(f'[s{i}]')
fc=';'.join(fl)+';'+''.join(lab)+f'amix=inputs={len(ev)}:normalize=0,alimiter=limit=0.45:attack=2:release=60:level=0[sb];[1:a]aresample=24000[nv];[nv][sb]amix=inputs=2:normalize=0:duration=first[a]'
subprocess.run(['ffmpeg','-v','error','-y',*ins,'-filter_complex',fc,'-map','0:v','-map','[a]','-c:v','copy','-c:a','aac','-b:a','192k','-shortest',out],check=True)
print('mixed',len(ev),'sfx')

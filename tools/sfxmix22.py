import json,sys,subprocess
from collections import defaultdict
vid,sent,narr,out,which=sys.argv[1:6]
A=json.load(open(sent));d=defaultdict(list)
for a,b,k in A:d[k].append(a)
T=lambda k,i:d[k][min(i,len(d[k])-1)];PS=lambda k:max(0,d[k][0]-.25)
X='/home/claude/work/sfx/';ev=[]
if which=='long':
  ev+=[(T(0,3),'clunk',.4),(T(0,5),'buzz',.25),(T(0,5)+.45,'buzz',.25),(T(0,5)+.9,'buzz',.25),(T(0,6),'winddown',.3)]
  ev+=[(PS(k)-.8,'whoosh2',.2) for k in range(1,17)]
  ev+=[(T(0,9+i),'pop',.28) for i in range(3)]
  ev+=[(T(2,2),'ding',.3),(T(3,2),'click',.4),(T(3,3),'ding',.3),(T(4,1),'click',.4),(T(4,3),'buzz',.3)]
  ev+=[(T(5,1)+.3,'click',.4),(T(5,2)+.3,'click',.4),(T(5,3)+.3,'click',.4),(T(5,4),'ding',.3)]
  ev+=[(T(7,i),'pop',.28) for i in (1,2,4,5)]+[(T(7,6),'ding',.3)]
  ev+=[(T(8,5+2*i),'pop',.3) for i in range(3)]+[(T(9,1),'pop',.28),(T(9,3),'ding',.3),(T(10,0)+.3,'click',.4),(T(10,1),'ding',.3)]
  ev+=[(T(11,1)+1.4,'buzz',.3),(T(11,2),'click',.4),(T(11,6),'ding',.3)]+[(T(12,j),'pop',.28) for j in (1,2,4,5)]
  ev+=[(T(13,2)+.55,'ding',.45),(T(14,4),'buzz',.25),(PS(16)+.6,'pop',.3),(PS(16)+1.1,'pop',.3)]
else:
  ev+=[(T(1,0),'clunk',.4),(T(1,2),'buzz',.25),(T(1,2)+.45,'buzz',.25),(T(1,2)+.9,'buzz',.25),(T(1,3),'winddown',.3)]+[(T(3,i),'pop',.3) for i in range(3)]+[(T(4,0),'ding',.3)]
ins=['-i',vid,'-i',narr];fl=[];lab=[]
for i,(t,n,v) in enumerate(ev):
  ins+=['-i',X+n+'.wav'];ms=int(max(0,t)*1000);fl.append(f'[{i+2}:a]aresample=24000,adelay={ms}|{ms},volume={v}[s{i}]');lab.append(f'[s{i}]')
fc=';'.join(fl)+';'+''.join(lab)+f'amix=inputs={len(ev)}:normalize=0,alimiter=limit=0.45:attack=2:release=60:level=0[sb];[1:a]aresample=24000[nv];[nv][sb]amix=inputs=2:normalize=0:duration=first[a]'
subprocess.run(['ffmpeg','-v','error','-y',*ins,'-filter_complex',fc,'-map','0:v','-map','[a]','-c:v','copy','-c:a','aac','-b:a','192k','-shortest',out],check=True)
print('mixed',len(ev),'sfx')

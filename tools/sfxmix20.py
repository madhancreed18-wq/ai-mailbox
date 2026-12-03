import json,sys,subprocess
from collections import defaultdict
vid,sent,narr,out,which=sys.argv[1:6]
A=json.load(open(sent));d=defaultdict(list)
for a,b,k in A:d[k].append(a)
T=lambda k,i:d[k][min(i,len(d[k])-1)];PS=lambda k:max(0,d[k][0]-.25)
X='/home/claude/work/sfx/';ev=[]
if which=='long':
  ev+=[(7.8,'click',.4),(9.6,'clunk',.3),(T(0,7),'buzz',.35),(T(0,10),'buzz',.35),(17.7,'click',.4),(T(0,12),'buzz',.3),(T(0,15),'buzz',.3),(T(0,17),'ding',.3)]
  ev+=[(PS(k)-.8,'whoosh2',.22) for k in (1,2,3,4,5,6,7,8,10,11,12,13,14,15,17,18,20,21)]
  ev+=[(T(2,1+i),'pop',.3) for i in range(3)]+[(T(3,0),'pop',.3),(T(3,2),'pop',.3),(T(3,4),'pop',.3)]
  ev+=[(T(6,6),'pop',.35),(T(6,8),'pop',.35),(T(6,10),'pop',.35),(T(6,3),'clunk',.4)]
  ev+=[(T(8,3),'click',.4),(T(8,6),'tick',.35),(T(8,12),'buzz',.35),(T(9,1),'buzz',.3),(T(10,5),'tick',.3),(T(11,5),'buzz',.35),(T(12,3),'buzz',.3)]
  ev+=[(T(14,0),'ding',.35),(T(14,4),'ding',.3),(T(15,3),'tick',.35),(T(15,9),'buzz',.3),(T(16,2),'buzz',.3),(T(16,3),'ding',.35),(T(16,8),'ding',.3)]
  ev+=[(T(17,[1,2,4][i]),'pop',.3) for i in range(3)]+[(T(18,1)+.3,'clunk',.4),(T(18,2)+.4,'ding',.5),(T(19,4),'buzz',.3),(T(19,6),'buzz',.3),(PS(21)+1.2,'pop',.35),(PS(21)+2.4,'pop',.35)]
else:
  ev+=[(8.4,'click',.4),(T(2,0),'buzz',.35),(T(2,2),'buzz',.35),(T(2,3)+1.6,'click',.4),(T(2,3)+2,'buzz',.3),(T(3,0)+1.5,'buzz',.35),(PS(4)-.7,'whoosh2',.25),(T(4,0),'pop',.4)]
ins=['-i',vid,'-i',narr];fl=[];lab=[]
for i,(t,n,v) in enumerate(ev):
  ins+=['-i',X+n+'.wav'];ms=int(max(0,t)*1000);fl.append(f'[{i+2}:a]aresample=24000,adelay={ms}|{ms},volume={v}[s{i}]');lab.append(f'[s{i}]')
fc=';'.join(fl)+';'+''.join(lab)+f'amix=inputs={len(ev)}:normalize=0,alimiter=limit=0.45:attack=2:release=60:level=0[sb];[1:a]aresample=24000[nv];[nv][sb]amix=inputs=2:normalize=0:duration=first[a]'
subprocess.run(['ffmpeg','-v','error','-y',*ins,'-filter_complex',fc,'-map','0:v','-map','[a]','-c:v','copy','-c:a','aac','-b:a','192k','-shortest',out],check=True)
print('mixed',len(ev),'sfx')

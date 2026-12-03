import json,sys,subprocess
from collections import defaultdict
vid,sent,narr,out,which=sys.argv[1:6]
A=json.load(open(sent));d=defaultdict(list)
for a,b,k in A:d[k].append(a)
T=lambda k,i:d[k][min(i,len(d[k])-1)];PS=lambda k:max(0,d[k][0]-.25)
X='/home/claude/work/sfx/';ev=[]
if which=='long':
  ev+=[(T(0,6),'buzz',.35),(T(0,7),'buzz',.35),(T(0,8),'buzz',.35),(T(0,10),'ding',.3)]
  ev+=[(PS(k)-.8,'whoosh2',.22) for k in (1,2,3,5,6,8,9,10,16,19,22,23,25,26)]
  ev+=[(T(1,2)+i*.55,'pop',.3) for i in range(4)]+[(T(2,1),'clunk',.4),(T(2,2),'clunk',.4)]
  ev+=[(T(5,3+i),'pop',.3) for i in range(4)]+[(T(7,0),'tick',.35),(T(8,2),'pop',.35),(T(8,4),'pop',.35),(T(8,6),'pop',.35)]
  ev+=[(T(9,2+i),'pop',.25) for i in range(6)]
  ev+=[(T(10,1),'clunk',.4),(T(11,1),'tick',.35),(T(11,3),'buzz',.35),(T(12,1),'buzz',.3),(T(13,1),'buzz',.4),(T(15,0),'buzz',.3)]
  ev+=[(T(16,3),'ding',.3),(T(17,8),'ding',.3),(T(19,1),'clunk',.4),(T(21,0),'tick',.35),(T(21,6),'ding',.4)]
  ev+=[(T(22,1+i),'pop',.3) for i in range(3)]+[(T(23,1)+.9,'ding',.5),(T(24,0),'buzz',.3),(T(24,4),'buzz',.3),(PS(26)+1.2,'pop',.35),(PS(26)+2.4,'pop',.35)]
else:
  ev+=[(T(1,0),'clunk',.35),(T(2,1),'buzz',.35),(T(2,2),'buzz',.35),(T(2,3),'buzz',.35),(T(3,0),'tick',.35),(PS(4)-.7,'whoosh2',.25),(T(4,0),'pop',.4)]
ins=['-i',vid,'-i',narr];fl=[];lab=[]
for i,(t,n,v) in enumerate(ev):
  ins+=['-i',X+n+'.wav'];ms=int(max(0,t)*1000);fl.append(f'[{i+2}:a]aresample=24000,adelay={ms}|{ms},volume={v}[s{i}]');lab.append(f'[s{i}]')
fc=';'.join(fl)+';'+''.join(lab)+f'amix=inputs={len(ev)}:normalize=0,alimiter=limit=0.45:attack=2:release=60:level=0[sb];[1:a]aresample=24000[nv];[nv][sb]amix=inputs=2:normalize=0:duration=first[a]'
subprocess.run(['ffmpeg','-v','error','-y',*ins,'-filter_complex',fc,'-map','0:v','-map','[a]','-c:v','copy','-c:a','aac','-b:a','192k','-shortest',out],check=True)
print('mixed',len(ev),'sfx')

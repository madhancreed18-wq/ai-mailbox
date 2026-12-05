import json,sys,subprocess
from collections import defaultdict
vid,sent,narr,out,which=sys.argv[1:6]
A=json.load(open(sent));d=defaultdict(list)
for a,b,k in A:d[k].append(a)
T=lambda k,i:d[k][min(i,len(d[k])-1)];PS=lambda k:max(0,d[k][0]-.25)
X='/home/claude/work/sfx/';ev=[]
if which=='long':
  ev+=[(.4,'click',.35)]+[(T(0,i),'pop',.28) for i in (1,2,3,4)]+[(T(0,7),'whoosh2',.25),(T(0,8)-.4,'ding',.35)]
  ev+=[(PS(k)-.6,'whoosh2',.18) for k in range(1,13)]
  ev+=[(T(2,i),'pop',.26) for i in (2,3,4)]+[(T(3,i),'pop',.24) for i in (1,4,6,7)]+[(T(4,i),'pop',.24) for i in (2,3,5,6)]
  ev+=[(T(5,1)+.5*i,'click',.3) for i in range(1,6)]+[(T(7,j),'pop',.24) for j in range(1,6)]+[(T(8,j),'pop',.26) for j in range(1,5)]
  ev+=[(T(9,1),'ding',.28),(PS(11)+.8,'pop',.3),(PS(11)+1.6,'pop',.3),(T(11,1)+1.8,'pop',.3),(T(12,1),'ding',.35)]
ins=['-i',vid,'-i',narr];fl=[];lab=[]
for i,(t,n,v) in enumerate(ev):
  ins+=['-i',X+n+'.wav'];ms=int(max(0,t)*1000);fl.append(f'[{i+2}:a]aresample=24000,adelay={ms}|{ms},volume={v}[s{i}]');lab.append(f'[s{i}]')
fc=';'.join(fl)+';'+''.join(lab)+f'amix=inputs={len(ev)}:normalize=0,alimiter=limit=0.45:attack=2:release=60:level=0[sb];[1:a]aresample=24000[nv];[nv][sb]amix=inputs=2:normalize=0:duration=first[a]'
subprocess.run(['ffmpeg','-v','error','-y',*ins,'-filter_complex',fc,'-map','0:v','-map','[a]','-c:v','copy','-c:a','aac','-b:a','192k','-shortest',out],check=True)
print('mixed',len(ev),'sfx')

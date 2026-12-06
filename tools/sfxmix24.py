import json,sys,subprocess
from collections import defaultdict
vid,sent,narr,out=sys.argv[1:5]
A=json.load(open(sent));d=defaultdict(list)
for a,b,k in A:d[k].append(a)
T=lambda k,i:d[k][min(i,len(d[k])-1)];PS=lambda k:max(0,d[k][0]-.25)
X='/home/claude/work/sfx/';ev=[(.4,'click',.35)]
ev+=[(t,'pop',.26) for t in (8.45,9.72,10.98,12.23)]+[(T(0,3),'whoosh2',.25),(T(0,4)-.05,'ding',.35)]
ev+=[(PS(k)-.6,'whoosh2',.18) for k in range(1,14)]
ev+=[(t,'pop',.2) for t in (20.49,20.95,22.14,22.56,23.1,24.39,24.85,25.22,25.9,26.48)]+[(T(1,j),'pop',.26) for j in range(3,8)]
ev+=[(T(2,j),'pop',.26) for j in (2,3,4)]+[(T(3,1),'pop',.24),(T(3,3),'pop',.24)]+[(T(4,j),'pop',.26) for j in (1,2,3,4)]
ev+=[(70.09,'click',.3),(76.6,'click',.3),(76.8,'click',.28),(77.9,'click',.28),(78.46,'click',.28)]
ev+=[(T(5,1)+x,'click',.3) for x in (.8,1.3,1.8,2.3)]+[(96.6,'click',.3),(97.7,'click',.28),(98.1,'click',.28),(T(6,2),'pop',.26)]+[(t,'pop',.2) for t in (105.71,107.12,107.86,108.49,109.0)]
ev+=[(T(7,1),'pop',.26),(T(7,2)+.6,'whoosh2',.22)]+[(T(8,j),'pop',.26) for j in (1,2,3)]+[(T(9,j),'pop',.26) for j in (1,2,3,4)]
ev+=[(t,'pop',.24) for t in (146.0,147.2,151.32,152.55,153.65)]+[(T(11,1),'pop',.26),(T(11,3),'pop',.26),(165.3,'pop',.3),(166.0,'pop',.3),(169.8,'ding',.3),(T(13,0)+.4,'ding',.35)]
ins=['-i',vid,'-i',narr];fl=[];lab=[]
for i,(t,n,v) in enumerate(ev):
  ins+=['-i',X+n+'.wav'];ms=int(max(0,t)*1000);fl.append(f'[{i+2}:a]aresample=24000,adelay={ms}|{ms},volume={v}[s{i}]');lab.append(f'[s{i}]')
fc=';'.join(fl)+';'+''.join(lab)+f'amix=inputs={len(ev)}:normalize=0,alimiter=limit=0.45:attack=2:release=60:level=0[sb];[1:a]aresample=24000[nv];[nv][sb]amix=inputs=2:normalize=0:duration=first[a]'
subprocess.run(['ffmpeg','-v','error','-y',*ins,'-filter_complex',fc,'-map','0:v','-map','[a]','-c:v','copy','-c:a','aac','-b:a','192k','-shortest',out],check=True)
print('mixed',len(ev),'sfx')

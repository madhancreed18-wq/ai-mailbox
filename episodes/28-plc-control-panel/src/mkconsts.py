import json,os,csv
d=os.path.dirname(os.path.abspath(__file__))+'/..'
A=[];on={}
for l in open(d+'/sentences-fixed.txt'):
  p=l.strip().split('|')
  if len(p)<4:continue
  a=[float(p[2]),float(p[3]),int(p[1])];A.append(a);on.setdefault(a[2],a[0])
K={}
for r in csv.DictReader(open(d+'/recording-ep6/key-events-long.csv')):K.setdefault(r['event'].strip(),[]).append(float(r['start']))
s='/*EP28C*/const EP28_A='+json.dumps(A)+';const EP28_ON='+json.dumps({str(k):v for k,v in on.items()})+';const EP28_NARR=499.85;const EP28_K='+json.dumps(K)+';\n'
open(d+'/src/consts.js','w').write(s);print(len(A),'sentences',len(K),'cue names')

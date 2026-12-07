import json,sys,os,csv
d=os.path.dirname(os.path.abspath(__file__))+'/..'
src=sys.argv[1] if len(sys.argv)>1 else d+'/sentences-long.txt'
A=[];on={}
for l in open(src):
  p=l.strip().split('|')
  if len(p)<4:continue
  a=[float(p[2]),float(p[3]),int(p[1])];A.append(a);on.setdefault(a[2],a[0])
K={}
ke=d+'/recording-ep3/key-events-long.csv'
if os.path.exists(ke):
  for r in csv.DictReader(open(ke)):K.setdefault(r['event'].strip(),float(r['start']))
s='/*EP25C*/const EP25_A='+json.dumps(A)+';const EP25_ON='+json.dumps({str(k):v for k,v in on.items()})+';const EP25_NARR=181.27;const EP25_K='+json.dumps(K)+';/*EP25E*/\n'
open(d+'/src/consts.js','w').write(s);print(len(A),'sentences',len(K),'cues')

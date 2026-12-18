"""python lipsync.py timing-long.txt ep31.wav output.json [seconds]. No dependencies."""
import sys,wave,array,math,json,re
from pathlib import Path
def sync(timing,wav,seconds=None):
 with wave.open(wav,'rb') as a:
  assert a.getsampwidth()==2,'Use a 16 bit PCM WAV'
  hz=a.getframerate();ch=a.getnchannels();n=min(a.getnframes(),round(hz*seconds)) if seconds else a.getnframes()
  audio=array.array('h',a.readframes(n))[::ch]
  if sys.byteorder!='little':audio.byteswap()
 words=[]
 for row in Path(timing).read_text(encoding='utf-8-sig').splitlines():
  if not row.strip():continue
  _,_,_,t,e,w=row.split('|',5)
  if float(t)>=n/hz:break
  syll=re.findall('aa|ee|ii|oo|uu|ai|au|[a-z0-9]',w.lower())
  keys=[next((k for k,chars in [('MBP','mbp'),('FV','fv'),('L','lrdnt'),('AA','ahkgy'),('EE','eijszc'),('OO','o'),('WQ','uwq') ] if s[0] in chars),'EE') for s in syll]
  words.append((float(t),float(e),keys or ['AA'],int('?' in w)))
 count=math.ceil(n*30/hz);R=[]
 for i in range(count):
  x=audio[i*hz//30:(i+1)*hz//30];R.append(math.sqrt(sum(v*v for v in x)/max(1,len(x))))
 ref=max(1,sorted(R)[int(.94*count)])
 names=['rest','MBP','AA','EE','OO','FV','L','WQ'];frames=[];j=0
 for i,r in enumerate(R):
  t=(i+.5)/30
  while j<len(words) and words[j][1]<=t:j+=1
  d=dict.fromkeys(names,0);stress=lift=0
  if j<len(words) and words[j][0]<=t and r>ref*.045:
   a,b,ks,q=words[j];u=(t-a)/(b-a);pos=u*len(ks)-.5
   energy=min(1,(r/ref)**.58);stress=energy*math.sin(math.pi*u);lift=q*math.sin(math.pi*u)
   for h in [math.floor(pos),math.floor(pos)+1]:
    k=ks[max(0,min(len(ks)-1,h))];d[k]+=(1-abs(pos-h))*(1 if k=='MBP' else energy)
  d['rest']=max(0,1-sum(d.values()))
  frames.append([round(x,4) for x in [*d.values(),stress,lift]])
 return dict(fps=30,columns=names+['stress','question'],frames=frames)
if __name__=='__main__':
 _,timing,wav,out,*args=sys.argv
 Path(out).write_text(json.dumps(sync(timing,wav,float(args[0]) if args else None),separators=(',',':')))

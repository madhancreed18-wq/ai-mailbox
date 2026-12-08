import re,json,sys
D='/home/claude/madhancreed18-wq/ai-mailbox/episodes/25-siemens-plc/'
P=[l.strip() for l in open(D+'paragraphs-long.txt').read().split('\n\n') if l.strip()]
TL=[l.strip().split('|') for l in open(D+'timing/timing-long.txt') if l.strip()]
vals=[float(l.split()[1]) for l in open(D+'sil-fine.txt')];SIL=list(zip(vals[0::2],vals[1::2]))
def syl(w):
  w=w.lower();n=len(re.findall(r'[aeiouy]+',w))+sum(2 for c in w if c.isdigit())+(2 if re.fullmatch(r'[A-Z]{2,}',w.upper()) and w.isupper() else 0)
  return max(1,n)
words=[];sents=[]
for k,p in enumerate(P):
  ps,pe=float(TL[k][1]),float(TL[k][2])
  sil=[(max(a,ps),min(b,pe)) for a,b in SIL if b>ps and a<pe and b-a>=0.06]
  toks=re.findall(r"\S+",p)
  sy=[syl(re.sub(r'[^\w\-!]','',t)) for t in toks]
  # speech time map
  segs=[];cur=ps
  for a,b in sil:
    if a>cur:segs.append((cur,a))
    cur=max(cur,b)
  if cur<pe:segs.append((cur,pe))
  tot=sum(b-a for a,b in segs);S=sum(sy)
  def at(f):
    x=f*tot
    for a,b in segs:
      if x<=b-a:return a+x
      x-=b-a
    return pe
  acc=0;wt=[]
  for i,t in enumerate(toks):
    st=at(acc/S)
    if i>0 and re.search(r'[.,?!]$',toks[i-1]):
      ends=[b for a,b in sil if abs(b-st)<0.45]
      if ends:st=min(ends,key=lambda e:abs(e-st))
    wt.append(st);acc+=sy[i]
  for i,t in enumerate(toks):words.append([k,round(wt[i],2),t])
  cur=[];si=None
  for i,t in enumerate(toks):
    if not cur:si=wt[i]
    cur.append(t)
    if re.search(r'[.?!]$',t):
      nx=wt[i+1] if i+1<len(toks) else pe
      gp=[a for a,b in sil if abs(b-nx)<.02 and a>si]
      sents.append([k,round(si,2),round(gp[0] if gp else nx,2),' '.join(cur)]);cur=[]
json.dump(words,open(D+'words-est.json','w'),ensure_ascii=False)
with open(D+'sentences-long.txt','w') as f:
  for i,(k,a,b,t) in enumerate(sents):f.write(f'{i}|{k}|{a}|{b}|{t}\n')
print(len(sents))
for k,a,b,t in sents[7:16]+sents[38:44]:print(k,a,b,t[:60])

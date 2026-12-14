import json,os,bisect
A=json.load(open(os.path.join(os.path.dirname(__file__),'timemap29.json')))
O=[a for a,b in A];N=[b for a,b in A]
def R(t):
    if t<=0:return t
    i=bisect.bisect_right(O,t)-1;i=max(0,min(i,len(O)-2))
    a,b=O[i],O[i+1];return N[i]+(N[i+1]-N[i])*((t-a)/(b-a) if b>a else 0)

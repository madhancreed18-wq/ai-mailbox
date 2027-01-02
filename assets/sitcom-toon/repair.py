import struct,collections
def load(f):
    d=open(f,'rb').read();print(f,len(d),d[:12]);return d
def walk(d):
    p=12;out=[]
    while p+24<=len(d):
        code,ln,old,sdna,nr=struct.unpack('<4siQii',d[p:p+24])
        out.append((code.rstrip(b'\0'),p,ln,sdna,nr,p+24+ln<=len(d)))
        if code==b'ENDB':break
        p+=24+ln
    return out
m=load('/home/claude/toon/male.blend');f=load('/home/claude/toon/f2.blend')
M=walk(m);F=walk(f)
print('male last',M[-3:]);print('female last',F[-4:],len(F))
print('female codes',collections.Counter(b[0] for b in F if b[0]!=b'DATA'));print('male codes',collections.Counter(b[0] for b in M if b[0]!=b'DATA'))
ok=[b for b in F if b[5]];end=ok[-1][1]+24+ok[-1][2];print('intact blocks',len(ok),'end',end,'of',len(f))
dna=next(b for b in M if b[0]==b'DNA1')
open('/home/claude/toon/f_fixed.blend','wb').write(f[:end]+m[dna[1]:dna[1]+24+dna[2]]+b'ENDB'+b'\0'*20)

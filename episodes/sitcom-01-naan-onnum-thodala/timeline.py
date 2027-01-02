import wave,json,numpy as np,sys
sys.path.insert(0,'/home/claude/toon')
# clip, src start, src end, who, timeline start, tamil text for phoneme timing, caption
P=[('a',0.03,2.66,'R',.25,'ஹலோ அண்ணா! பி எல் சி போயிடுச்சு அண்ணா!'),('a',3.40,5.12,'R',3.20,'உடனே வாங்க!'),
('a',5.50,7.10,'M',5.85,'ஏதாவது தொட்டியா?'),('a',7.76,9.56,'R',7.78,'அய்யோ, நான் ஒண்ணும் தொடல அண்ணா!'),
('b',0.0,1.65,'K',9.95,'ப்ரோக்ராம் ஃபுல்லா செக் பண்ணிட்டேன் மேடம்'),('b',1.91,3.24,'K',11.80,'சிபியு தான் போச்சு'),
('b',3.80,5.22,'S',13.45,'புது பி எல் சி ஆர்டர் போட்டேன்'),('b',5.32,6.27,'S',14.97,'மூணு நாள் ஆகும்'),
('a',10.44,11.10,'M',21.95,'இத யாரு'),('a',11.25,12.38,'M',22.76,'அழுத்துனது'),
('a',12.86,14.04,'R',24.35,'அது வந்து'),('a',14.41,16.43,'R',25.80,'தினமும் அதுல தான் அண்ணா நிப்பாட்டுவேன்'),('a',16.69,17.43,'R',28.02,'சீக்கிரம் நிக்கும்'),
('a',17.78,18.52,'M',29.10,''),('a',18.68,19.18,'M',29.98,'அது'),('a',19.35,20.25,'M',30.62,'ஆபத்துக்கு'),('a',20.55,21.38,'M',31.72,'நிப்பாட்ட'),('a',21.94,22.77,'M',32.72,'ஸ்டாப் பட்டன்'),('a',22.89,23.97,'M',33.66,'இருக்கு'),
('c',0.05,1.82,'S',35.12,'டவுன்டைம் ரீசன் என்ன போடுறது'),('c',2.28,4.09,'R',37.25,'மெயின்டனன்ஸ் ப்ராப்ளம்னு போடுங்க மேடம்')]
T=41.2;sr=24000
A={}
for c in 'abc':
    w=wave.open(c+'.wav');A[c]=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(float)/32768
# loudness match per phrase group so nobody jumps out; whispers stay softer
G={'a':1,'b':1,'c':1};v=np.zeros(int(T*sr))
def piece(c,a,b):
    x=A[c][int(a*sr):int(b*sr)].copy();n=int(.012*sr);r=np.linspace(0,1,n);x[:n]*=r;x[-n:]*=r[::-1];return x
for c,a,b,w,t,_ in P:
    x=piece(c,a,b);rms=np.sqrt((x**2).mean());tg={'R':.15,'M':.14,'K':.15,'S':.15}[w]
    g=min(3.0,max(.6,(tg/rms)**.7));x=np.tanh(x*g*1.1)/1.1;i=int(t*sr);v[i:i+len(x)]+=x
np.save('voice.npy',v)
# phonemes
import ctypes as C,espeakng_loader as L
lib=C.CDLL(str(L.get_library_path()))
class ID(C.Union):_fields_=[('number',C.c_int),('name',C.c_char_p),('string',C.c_char*8)]
class EV(C.Structure):_fields_=[('type',C.c_int),('uid',C.c_uint),('text_position',C.c_int),('length',C.c_int),('audio_position',C.c_int),('sample',C.c_int),('user_data',C.c_void_p),('id',ID)]
ev=[];n_=[0]
@C.CFUNCTYPE(C.c_int,C.POINTER(C.c_short),C.c_int,C.POINTER(EV))
def cb(w,n,e):
    n_[0]+=max(n,0);i=0
    while e[i].type:
        if e[i].type==7:ev.append((e[i].audio_position/1000,e[i].id.string.decode('utf8','ignore')))
        i+=1
    return 0
esr=lib.espeak_Initialize(1,0,str(L.get_data_path()).encode(),3);lib.espeak_SetSynthCallback(cb);lib.espeak_SetVoiceByName(b'ta')
out=[]
for c,a,b,w,t,tx in P:
    if not tx:out.append(dict(w=w,a=t,b=t+b-a,ph=[(t,'sigh')]));continue
    ev.clear();n_[0]=0;s=tx.encode();lib.espeak_Synth(s,len(s)+1,0,1,0,1,None,None);lib.espeak_Synchronize()
    E=[e for e in ev if e[1].strip('ˈˌ') not in('','_')];t0=E[0][0];t1=max(n_[0]/esr-.25,E[-1][0]+.06);k=(b-a-.06)/(t1-t0)
    out.append(dict(w=w,a=t,b=t+b-a,ph=[(round(t+.02+(x-t0)*k,3),p) for x,p in E]))
h=1000//1
env=[float(np.sqrt((v[i:i+480]**2).mean())) for i in range(0,len(v)-480,240)]
json.dump(dict(T=T,P=out,env=env),open('tl.json','w'),ensure_ascii=False);print('ok',len(env),out[0]['ph'][:8])

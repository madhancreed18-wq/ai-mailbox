import ctypes as C,espeakng_loader as L,json,wave
lib=C.CDLL(str(L.get_library_path()))
class ID(C.Union):_fields_=[('number',C.c_int),('name',C.c_char_p),('string',C.c_char*8)]
class EV(C.Structure):_fields_=[('type',C.c_int),('uid',C.c_uint),('text_position',C.c_int),('length',C.c_int),('audio_position',C.c_int),('sample',C.c_int),('user_data',C.c_void_p),('id',ID)]
CB=C.CFUNCTYPE(C.c_int,C.POINTER(C.c_short),C.c_int,C.POINTER(EV))
pcm=bytearray();ev=[]
def cb(w,n,e):
    if n>0 and w:pcm.extend(C.string_at(w,n*2))
    i=0
    while e[i].type:
        if e[i].type==7:ev.append((e[i].audio_position/1000,e[i].id.string.decode('utf8','ignore')))
        i+=1
    return 0
cbf=CB(cb);sr=lib.espeak_Initialize(1,0,str(L.get_data_path()).encode().rsplit(b'/',1)[0] if 0 else str(L.get_data_path()).encode(),1|2)
print('sr',sr);lib.espeak_SetSynthCallback(cbf)
print('voice',lib.espeak_SetVoiceByName(b'ta'));lib.espeak_SetParameter(1,145,0);lib.espeak_SetParameter(3,42,0)
segs=[('அண்ணா!',.5),('மோட்டார் ட்ரிப் ஆயிடுச்சு!',1.5),('நான் ரீசெட் பண்ணிட்டேன்!',3.9)]
T=7.0;out=bytearray(int(T*sr)*2);P=[]
for t,at in segs:
    pcm.clear();ev.clear();b=t.encode()
    lib.espeak_Synth(b,len(b)+1,0,1,0,1,None,None);lib.espeak_Synchronize()
    o=int(at*sr)*2;out[o:o+len(pcm)]=pcm;print(t,len(pcm)/2/sr,ev)
    P+=[(round(at+a,3),s) for a,s in ev]+[(round(at+len(pcm)/2/sr,3),'_')]
w=wave.open('line.wav','wb');w.setparams((1,2,sr,0,'NONE',''));w.writeframes(bytes(out[:int(T*sr)*2]));w.close();json.dump(P,open('ph.json','w'),ensure_ascii=False)

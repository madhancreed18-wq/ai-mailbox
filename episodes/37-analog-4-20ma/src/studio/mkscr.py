import screens as S
for k,a in {'hmi':('hmi',),'hmi2':('graph',),'ma':('ma',),'lcd':('lcd',)}.items():getattr(S,a[0])(*a[1:]).save(f'scr/{k}.png')
for k,a in {'p_psu':('24 V DC','POWER SUPPLY'),'p_psu2':('TX SUPPLY','as per nameplate'),'p_ind':('LOOP SUPPLY + mA',''),'p_ai':('AI - VOLTAGE',''),'p_24':('+24 V',''),'p_0':('0 V',''),'p_s1':('1',''),'p_s2':('2','')}.items():S.plate(*a,w=1000 if len(a[0])>5 else 420).save(f'scr/{k}.png')
from PIL import Image
T=[S.hmi('0.0','zero',100),S.hmi('---','fault',0,True),S.graph(10.),S.graph(20.,'V'),S.band(3.2),S.band(12.,2),S.formula(7),S.plc('all')]
c=Image.new('RGB',(1280,1440))
for i,t in enumerate(T):c.paste(t.resize((640,360)),((i%2)*640,i//2*360))
c.save('q.jpg')

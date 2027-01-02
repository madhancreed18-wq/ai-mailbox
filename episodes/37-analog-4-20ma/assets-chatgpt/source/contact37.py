"""Contact sheets of actual Blender GLB render proofs. Optional OIDN render-noise filtering only."""
from pathlib import Path
import json,sys,ctypes
from PIL import Image,ImageDraw,ImageFont
import numpy as np
OUT=Path(__file__).resolve().parent.parent
m=json.loads((OUT/'manifest.json').read_text());p=OUT/'proof'
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',18)
try:
 import oidn
 lib=ctypes.CDLL(str(Path(oidn.__file__).parent/'lib.linux.x64/libOpenImageDenoise.so.1.4.3'))
 set_b=lib.oidnSetFilter1b;set_b.argtypes=[ctypes.c_void_p,ctypes.c_char_p,ctypes.c_bool];set_b.restype=None
 dev=oidn.NewDevice();oidn.CommitDevice(dev)
 def dn(im):
  a=np.ascontiguousarray(np.asarray(im.convert('RGB'),dtype=np.float32)/255);out=np.empty_like(a);h,w,_=a.shape
  f=oidn.NewFilter(dev,'RT');set_b(f,b'srgb',True);oidn.SetSharedFilterImage(f,'color',a,oidn.FORMAT_FLOAT3,w,h);oidn.SetSharedFilterImage(f,'output',out,oidn.FORMAT_FLOAT3,w,h);oidn.CommitFilter(f);oidn.ExecuteFilter(f);err=oidn.GetDeviceError(dev);oidn.ReleaseFilter(f)
  if err or not np.isfinite(out).all():raise RuntimeError(str(err))
  return Image.fromarray(np.clip(out*255+.5,0,255).astype(np.uint8),'RGB')
except ImportError:
 def dn(im):return im

groups={
 'overview':[(a['file'][:-4]+'-threequarter.jpg',a['file']) for a in m['assets']],
 'terminals':[(n+'-terminal-detail.jpg',n+' — actual terminal faces') for n in ['pressure-tx-4-20','pressure-tx-0-10v','tx-3wire-4-20','tx-4wire-4-20','generic-plc-ai-active','generic-plc-ai','panel-4-20']],
 'function':[
 ('steam-boiler-frontside.jpg','Boiler — side: independent valve and switch'),
 ('steam-boiler-cutaway.jpg','Boiler — removable shell / internal furnace'),
 ('steam-boiler-gauge-rotated.jpg','Gauge — imported needle rotated to 15 bar'),
 ('pressure-tx-4-20-cover-closed.jpg','2-wire TX — translated cover closed'),
 ('hot-pipe-cable-ok-only.jpg','Intact cable — alternate mesh hidden'),
 ('hot-pipe-cable-melted-detail.jpg','Melted cable — both copper cores severed')]
}
for name,aa in groups.items():
 w=640;h=502;cols=3 if name=='overview' else 2
 rows=(len(aa)+cols-1)//cols;dest=p/(name+'-proof.jpg');selected=sys.argv[1:]
 if selected and not any(any(n in f for n in selected) for f,_ in aa):continue
 im=Image.open(dest).convert('RGB') if selected and dest.exists() else Image.new('RGB',(w*cols,rows*h),'#f7f7f7');d=ImageDraw.Draw(im)
 for i,(file,caption) in enumerate(aa):
  if selected and not any(n in file for n in selected):continue
  img=dn(Image.open(p/file));x=i%cols*w;y=i//cols*h
  im.paste(img.resize((w,471),Image.Resampling.LANCZOS),(x,y));d.text((x+10,y+476),caption,font=font,fill='#1c2833')
 im.save(p/(name+'-proof.jpg'),quality=91,subsampling=0,optimize=True)

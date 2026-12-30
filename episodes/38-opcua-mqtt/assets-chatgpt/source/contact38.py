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
for angle in ['front','threequarter']:
 for page in range(2):
  aa=m['assets'][page*7:(page+1)*7];w=3*480;hh=370;im=Image.new('RGB',(w,((len(aa)+2)//3)*hh),'#f7f7f7');d=ImageDraw.Draw(im)
  for i,a in enumerate(aa):
   f=p/(a['file'].replace('.glb','')+'-'+angle+'.jpg');img=dn(Image.open(f));x=i%3*480;y=i//3*hh;im.paste(img.resize((480,347),Image.Resampling.LANCZOS),(x,y));d.text((x+10,y+349),a['file'],font=font,fill='#1c2833')
  im.save(p/f'contact-{angle}-{page+1}.jpg',quality=92,subsampling=0,optimize=True)

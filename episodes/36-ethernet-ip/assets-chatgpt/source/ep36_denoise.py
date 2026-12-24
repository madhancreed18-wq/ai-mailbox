"""Render pipeline only: Intel OIDN CPU RT noise filtering of Blender's raw sRGB output.
No painting/geometry changes. Install oidn==0.2.1, numpy, Pillow for stand-alone proof renders.
"""
import sys,ctypes,os
from pathlib import Path
import numpy as np
from PIL import Image
import oidn
src,dst=map(Path,sys.argv[1:3])
a=np.ascontiguousarray(np.asarray(Image.open(src).convert('RGB'),dtype=np.float32)/255)
h,w,_=a.shape;out=np.ascontiguousarray(np.empty_like(a))
dev=oidn.NewDevice();oidn.CommitDevice(dev);flt=oidn.NewFilter(dev,'RT')
lib=ctypes.CDLL(str(Path(oidn.__file__).parent/'lib.linux.x64/libOpenImageDenoise.so.1.4.3')) if sys.platform=='linux' else None
if lib:
    f=lib.oidnSetFilter1b;f.argtypes=[ctypes.c_void_p,ctypes.c_char_p,ctypes.c_bool];f.restype=None;f(flt,b'srgb',True)
else:
    # LDR input converted to linear when srgb option cannot be addressed.
    a=np.ascontiguousarray(np.where(a<=.04045,a/12.92,((a+.055)/1.055)**2.4).astype(np.float32))
oidn.SetSharedFilterImage(flt,'color',a,oidn.FORMAT_FLOAT3,w,h);oidn.SetSharedFilterImage(flt,'output',out,oidn.FORMAT_FLOAT3,w,h)
oidn.CommitFilter(flt);oidn.ExecuteFilter(flt);err=oidn.GetDeviceError(dev);oidn.ReleaseFilter(flt);oidn.ReleaseDevice(dev)
if err or not np.isfinite(out).all():raise RuntimeError('OIDN error '+str(err))
if not lib:out=np.where(out<=.0031308,out*12.92,1.055*np.maximum(out,0)**(1/2.4)-.055)
Image.fromarray(np.clip(out*255+.5,0,255).astype(np.uint8),'RGB').save(dst,quality=93,subsampling=0,optimize=True)

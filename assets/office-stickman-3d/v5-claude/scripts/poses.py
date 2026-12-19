from lib import *
def relaxed(a):
    for s,sg in (('L',1),('R',-1)):
        rot(a,f'upperarm_{s}',x=4,y=0,z=-sg*10)     # slight away from body
        rot(a,f'forearm_{s}',x=-8)                # slight elbow bend
        rot(a,f'hand_{s}',y=sg*58,x=-4)           # palm to thigh, thumb forward
        for f,k in (('index',0.7),('middle',0.85),('ring',1.0),('pinky',1.15)):
            rot(a,f'{f}1_{s}',x=-8*k);rot(a,f'{f}2_{s}',x=-14*k);rot(a,f'{f}3_{s}',x=-10*k)
        rot(a,f'thumb1_{s}',x=-14,z=sg*-12);rot(a,f'thumb2_{s}',x=-8)

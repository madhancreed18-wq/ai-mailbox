exec(open('/tmp/bl/room2.py').read())
VW=[f'vw{r}{c}' for r in range(2) for c in range(3)];MN=[f'mon{k}' for k in range(4)]
Z=1.62
AN={'plcA':(X[0],2.85,2.26),'plcB':(X[1],2.85,2.26),'plcC':(X[2],2.85,2.26),'pA':(X[0],2.85,1.92),'pB':(X[1],2.85,1.92),'pC':(X[2],2.85,1.92),'gw':(GX,2.8,2.02),'scada':(VX,2.9,3.0),'desk':(VX,DY,1.5),'boxB0':(X[1]-.25,2.75,1.84),'boxB1':(X[1]+.25,2.75,1.40)}
S={'env':((-.25,-6.3,1.75),(.05,2.5,1.72),26.5,None),'mid':((-1.0,-2.9,1.75),(.05,2.6,1.9),27,None),
'cabA':((X[0]+.28,1.3,1.66),(X[0]+.0,2.9,1.62),40,5.6),'cabB':((X[1]+.28,1.3,1.66),(X[1]+.0,2.9,1.62),40,5.6),'cabC':((X[2]+.28,1.3,1.66),(X[2]+.0,2.9,1.62),40,5.6),
'cab3':((-2.5,-1.5,1.75),(-3.12,2.9,1.62),34,None),'ctrl':((1.05,-1.7,1.72),(3.25,2.4,1.62),29,None),'mon':((VX+.1,-.55,1.32),(VX-.3,1.1,1.16),42,None),'gwc':((-.45,.35,1.66),(-.85,2.9,1.58),30,None)}
import sys
box(0,3.13,4.9,26,.1,4.7,W1,0)
T=sys.argv[2];sc.render.resolution_percentage=100
if T=='test':sc.render.resolution_percentage=36
for k in (sys.argv[3:] or S):
    p,t,ln,fs=S[k];look(p,t,ln,fs,(t[0],2.8,t[2]) if fs else None)
    if T=='test':
        sc.cycles.samples=12;sc.render.filepath=f'/tmp/bl/pt-{k}.png';bpy.ops.render.render(write_still=True)
    else:export(k,VW+MN,list(CUR),AN)

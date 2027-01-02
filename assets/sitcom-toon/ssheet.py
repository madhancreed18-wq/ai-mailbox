NORAJU=1
exec(open('/home/claude/toon/rsheet.py').read().replace('raju.blend','selvi.blend').replace("read().replace('murugan.blend','raju.blend')","read().replace('murugan.blend','selvi.blend')"))
SIDE_=((.16,-.02,-1),(.10,-.22,-1),(.06,-.2,-1))
def S_idle():
    P_idle();arm('L',*SIDE_);tea((.22,-.20,-.95),(-.62,-.72,.10),(-.80,-.60,.12));fingers('R',all=.30,thumb=.15)
def S_hip():
    S_idle();arm('L',(.72,.22,-.75),(-.85,-.25,-.45),(-.8,-.2,-.5));rot('head',y=-7,x=3)
def S_up():
    S_idle();arm('L',(.16,-.45,-.88),(.02,-.60,.85),(-.03,-.12,1));fingers('L',all=.62,index=.03,thumb=.3);rot('head',x=-2)
def S_read():
    S_idle();rot('head',x=14,z=12)
def S_lean():
    S_idle();rot('chest',x=9);rot('head',x=-2);arm('L',(.16,-.50,-.86),(-.02,-.92,.30),(0,-.98,.12));fingers('L',all=.62,index=.03,thumb=.3)
def helm(h):
    for o in rig.children:
        if o.name.startswith('helmet'):o.hide_render=h
if not globals().get('NOSEL'):
    _h=hide_phone
    def hide_phone(h):helm(h)
    go([('FRONT',S_idle,dict(mouthSmile=.35),0,0,1),('SIDE',S_idle,{},50,0,1),('PONYTAIL',S_idle,{},138,1,0),('Office look',S_idle,dict(mouthSmile=.6),24,1,0),('Target enna aachu?',S_hip,dict(browAngry=.8,squint=.3,mouthFrown=.35),-8,1,1),('Target! Target!',S_up,dict(jawOpen=.55,mouthWide=.4,browAngry=.5,eyeWide=.3),6,1,1),('Report check',S_read,dict(lookDown=.7,browSad=.2),-12,1,1),('Yaaru stop pannadhu?!',S_lean,dict(jawOpen=.8,browAngry=1,eyeWide=.6),0,1,1)],'/home/claude/toon/selvi-sheet.png')

import sys;sys.path.insert(0,'/home/claude/work5');from poses import *;from ratio import *;from compose import match
a=load();relaxed(a);ratio(a);look(a)
fs=render('/tmp/sm/m3')
match('/home/claude/madhancreed18-wq/ai-mailbox/assets/office-stickman/turnaround-ref/01-model-turnaround.png',fs,'/tmp/sm/match08.jpg',fig_h=600)
# hand closeups with trousers hidden so outline reads; compare against ref crops
for o in bpy.data.objects:
    if o.name in ('figure',): pass
fs=closeup(a,'hand_L','/tmp/sm/h3',azs=(0,-45,-90,180),scale=0.2)
from PIL import Image
ref=Image.open('/home/claude/madhancreed18-wq/ai-mailbox/assets/office-stickman/turnaround-ref/01-model-turnaround.png').convert('RGB')
crops=[(195,440,265,525),(275,440,340,525),(600,450,660,525),(1160,440,1225,525)]
W=Image.new('RGB',(320*4,640),'white')
for i,(b,f) in enumerate(zip(crops,fs)):
    c=ref.crop(b);c=c.resize((int(c.width*4),int(c.height*4)));c.thumbnail((310,310));W.paste(c,(i*320,0))
    W.paste(Image.open(f).convert('RGB'),(i*320,320))
W.save('/tmp/sm/hand11.jpg')

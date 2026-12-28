import sys;sys.path.insert(0,'/home/claude/work5');from lib import *
import bpy
BL=sys.argv[sys.argv.index('--')+1];OUT=sys.argv[sys.argv.index('--')+2]
import lib;lib.BLEND=BL;a=load()
for o in bpy.data.objects:
    if o.type=='MESH' and not (o.name.startswith(('hand3_','cuff'))): o.hide_render=True
fs=closeup(a,'hand_L',OUT,azs=(0,-45,-90,180,90),scale=0.15,res=300)
sheet(fs,OUT+'_sheet.png',cols=5)

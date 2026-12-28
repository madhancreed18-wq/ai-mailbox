import sys;sys.path.insert(0,'/home/claude/work5');from lib import *
import lib;lib.BLEND=sys.argv[-2];a=load()
fs=render(sys.argv[-1],res=(420,560),views=['front','3q_front','side'])
sheet(fs,sys.argv[-1]+'_sheet.png',cols=3)

from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
import sys
ROOT=Path(__file__).resolve().parent
FONT=ROOT/'Montserrat-ExtraBold.ttf'
OUT=ROOT.parent
BLACK='#111111'; BLUE='#2563AF'; YELLOW='#FDE047'; RED='#DC2626'; CHIP='#E6F0FF'
NAMES=['01-star-voltage.png','02-plc-brand.png','03-modbus-address.png','04-wiring-shock.png','05-pnp-voltage.png','06-new-year-2027.png','07-stop-button.png']
HEAD=[[ 'STAR-LA ORU', 'WINDING VOLTAGE?'],['UNGA PLANT-LA','ENDHA PLC?'],['40001 → MESSAGE-LA','ENNA ADDRESS?'],['IDHA YAARU WIRING','PANNADHU?!'],['SENSOR ON. METER','ENNA KAATTUM?'],['2027-LA ENNA','KATHUKKA POREENGA?'],['STOP BUTTON NC.','LADDER-LA ENDHA CONTACT?']]
OPTIONS=[['A 415 V','B 240 V','C 720 V','D 120 V'],['Mitsubishi','Siemens','Allen-Bradley','Delta','Omron'],['A 40001','B 1','C 0','D 40000'],['COMMENT-LA SOLLUNGA'],['A 0 V','B 12 V','C 24 V','D 230 V'],['PLC','VFD','MODBUS','PANEL WIRING','HMI'],['A NO –| |–','B NC –|/|–']]
def font(n):return ImageFont.truetype(str(FONT),n)
def fit(d,strings,size,width):
 while any(d.textlength(s,font=font(size))>width for s in strings):size-=1
 return font(size)
def centered(d,text,x,y,f,fill=BLACK):
 d.text((x,y),text,font=f,fill=fill,anchor='mm')
def rows(d,opts):
 if len(opts)==4: r=[opts[:2],opts[2:]]
 elif len(opts)==5:r=[opts[:3],opts[3:]]
 else:r=[opts]
 if len(r)==1:
  ys=[(849,1009)]
 else:ys=[(833,917),(933,1017)]
 for row,(top,bottom) in zip(r,ys):
  n=len(row);gap=16;w=(960-(n-1)*gap)/n
  f=fit(d,row,44 if n<3 else 37,w-26)
  for i,o in enumerate(row):
   x0=int(60+i*(w+gap));x1=int(x0+w)
   d.rounded_rectangle((x0,top,x1,bottom),radius=20,fill=CHIP,outline=BLUE,width=3)
   centered(d,o,(x0+x1)/2,(top+bottom)/2,f,BLUE)
def image(n):
 im=Image.new('RGB',(1080,1080),'white');d=ImageDraw.Draw(im)
 # House header aligns with the reference and keeps all type inside 60px margin.
 hf=font(43);parts=[('FACTORY DECODE ',BLACK),('TAMIL',BLUE)];length=sum(d.textlength(s,font=hf) for s,c in parts);x=(1080-length)/2
 for t,c in parts:d.text((x,78),t,font=hf,fill=c,anchor='lm');x+=d.textlength(t,font=hf)
 d.rectangle((0,128,1080,272),fill=YELLOW)
 f=fit(d,HEAD[n-1],61,960)
 centered(d,HEAD[n-1][0],540,164,f)
 centered(d,HEAD[n-1][1],540,235,f)
 art=Image.open(ROOT/'render'/f'{n:02}.png').convert('RGB')
 # Blender renders at 960 x 520. Set image within 60px content margins.
 if n in [3,6]:
  art=art.resize((900,488),Image.Resampling.LANCZOS)
  im.paste(art,(90,273))
 elif n==7:
  im.paste(art,(60,293))
 else: im.paste(art,(60,292))
 d=ImageDraw.Draw(im)
 if n==1:
  # Crisp label lettering: type directly onto the rendered tag and conductor label areas.
  d.rounded_rectangle((220,465,337,559),radius=8,fill='#F6F6F6',outline='#CED2D4',width=2)
  centered(d,'415 V',278,494,font(30))
  centered(d,'SUPPLY',278,533,font(23))
  for x,t in [(459,'L1'),(607,'L2'),(755,'L3')]:
   d.rounded_rectangle((x-20,709,x+20,744),radius=5,fill='#F0F3F4')
   centered(d,t,x,726,font(27))
 if n==3:
  d.rounded_rectangle((450,608,614,646),radius=7,fill='#F0F2F3')
  centered(d,'RS-485',532,627,font(29))
  # five neutral cells: exactly the requested frame with blank address.
  vals=['01','03','[ ? ]','00','01'];ws=[116,116,178,116,116];gap=8;start=(1080-sum(ws)-gap*4)//2
  for v,w in zip(vals,ws):
   d.rounded_rectangle((start,754,start+w,816),radius=8,fill='#F3F4F6',outline='#75808C',width=2)
   centered(d,v,start+w/2,785,font(34));start+=w+gap
 if n==5:
  for text,x,y,w in [('PNP NO',280,361,152),('+24 V',251,579,122),('SIGNAL',251,638,130),('0 V',251,700,100)]:
   d.rounded_rectangle((x-w/2,y-16,x+w/2,y+16),radius=5,fill='#F0F2F3')
   centered(d,text,x,y,font(26))
  d.rectangle((699,400,792,455),fill='#DCE4DB')
  centered(d,'?',746,428,font(48))
 if n==6:
  centered(d,'HAPPY NEW YEAR 2027',540,784,font(49),RED)
 if n==7:
  # Code-set labels on the real terminal positions, clear at phone size.
  d.rounded_rectangle((185,522,265,569),radius=4,fill=RED)
  centered(d,'NC',225,545,font(29),'#FFFFFF')
  for t,x,y,w in [('11',188,573,30),('12',260,573,30),('X1',466,579,43),('COM',544,579,67),('+24 V',180,752,112),('0 V',587,761,75)]:
   d.rounded_rectangle((x-w/2,y-13,x+w/2,y+13),radius=4,fill='#F0F2F3')
   centered(d,t,x,y,font(23))
  # right-hand ladder placeholder isolated from the physical wiring; no contact symbol.
  # overlay in unused right half of the render
  d.rounded_rectangle((690,412,1008,661),radius=18,fill='#FFFFFF',outline='#ABB3BA',width=3)
  d.line((718,445,718,625),fill=BLACK,width=7)
  d.line((980,445,980,625),fill=BLACK,width=7)
  d.line((718,536,778,536),fill=BLACK,width=6);d.line((868,536,904,536),fill=BLACK,width=6);d.line((943,536,980,536),fill=BLACK,width=6)
  d.arc((899,511,936,561),90,270,fill=BLACK,width=5);d.arc((911,511,948,561),270,90,fill=BLACK,width=5)
  for x in range(778,868,17):
   d.line((x,495,min(868,x+10),495),fill=BLACK,width=4);d.line((x,577,min(868,x+10),577),fill=BLACK,width=4)
  for y in range(495,577,17):
   d.line((778,y,778,min(577,y+10)),fill=BLACK,width=4);d.line((868,y,868,min(577,y+10)),fill=BLACK,width=4)
  centered(d,'X1',823,462,font(34));centered(d,'?',823,536,font(47))
 rows(d,OPTIONS[n-1]);p=OUT/NAMES[n-1];im.save(p,optimize=True)
 print(p.name,p.stat().st_size)
def sheet():
 im=Image.new('RGB',(4*360+5*16,2*360+3*16),'#E5E7EB')
 for i,n in enumerate(NAMES):
  cell=Image.open(OUT/n).resize((360,360),Image.Resampling.LANCZOS);im.paste(cell,(16+(i%4)*376,16+(i//4)*376))
 im.save(OUT/'contact-sheet.jpg',quality=94,subsampling=0)
if __name__=='__main__':
 for n in map(int,sys.argv[1:]):image(n)
 if all((OUT/n).exists() for n in NAMES):sheet()

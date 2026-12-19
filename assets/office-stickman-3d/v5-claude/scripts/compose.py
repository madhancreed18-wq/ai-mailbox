from PIL import Image, ImageChops
def cut(f):
    im=Image.open(f).convert('RGB');bg=Image.new('RGB',im.size,im.getpixel((2,2)))
    d=ImageChops.difference(im,bg).convert('L').point(lambda v:255 if v>12 else 0)
    bb=d.getbbox();m=Image.new('L',im.size,0);m.paste(d)
    # replace bg with white
    out=Image.composite(im,Image.new('RGB',im.size,'white'),d.point(lambda v:v))
    return out.crop(bb) if bb else out
def match(ref_path,files,out,cols=5,rows=1,row=0,fig_h=None,ref_crop=None):
    ref=Image.open(ref_path).convert('RGB')
    if ref_crop: ref=ref.crop(ref_crop)
    cw=ref.width/cols;rh=ref.height/rows
    top=ref.crop((0,int(row*rh),ref.width,int((row+1)*rh)))
    fh=fig_h or int(rh*0.82)
    W=Image.new('RGB',(ref.width,int(rh)*2),'white');W.paste(top,(0,0))
    for i,f in enumerate(files):
        im=cut(f);sc=fh/im.height;im=im.resize((max(1,int(im.width*sc)),fh),Image.LANCZOS)
        W.paste(im,(int(i*cw+(cw-im.width)/2),int(rh+(rh-fh)/2)))
    W.save(out,quality=88)

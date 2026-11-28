import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
FD="/usr/share/fonts/opentype/inter/"
def F(n,s): return ImageFont.truetype(FD+n+".otf",s)
A="/home/user/madeira-ativa/ativa/"; U="/tmp/claude-0/-home-user-madeira-ativa/0b37284d-3138-54e5-9d8f-2bc5464a548a/images/"
def thumb(img,kicker,l1,l2,acc,ink,out,crop=None):
    im=Image.open(img).convert("RGB")
    if crop: im=im.crop(crop)
    W,H=1280,720; r=max(W/im.size[0],H/im.size[1]); im=im.resize((int(im.size[0]*r)+1,int(im.size[1]*r)+1),Image.LANCZOS)
    x=(im.size[0]-W)//2; y=(im.size[1]-H)//2; im=im.crop((x,y,x+W,y+H)).convert("RGBA")
    g=Image.new("L",(W,1)); g.putdata([int(235*max(0,1-i/(W*0.72))) for i in range(W)])
    sh=Image.new("RGBA",(W,H),(0,0,0,255)); sh.putalpha(g.resize((W,H))); im.alpha_composite(sh)
    d=ImageDraw.Draw(im)
    d.text((60,150),kicker,font=F("Inter-Black",40),fill=acc)
    d.text((54,300),l1,font=F("InterDisplay-Black",118),fill=ink,anchor="ls")
    d.text((54,430),l2,font=F("InterDisplay-Black",118),fill=acc,anchor="ls")
    im.convert("RGB").save(out,quality=88); print(out)
O="out/"
thumb(A+"hero/day_levada.jpg","HOW THEY WERE BUILT","550 years","by hand","#ffd229","#f5f2ea",O+"thumb_levadas_1280x720.jpg")
thumb(U+"12.jpg","THE WATER MILLS OF MADEIRA","A turbine","before turbines","#C9A227","#EAE3D2",O+"thumb_mills_1280x720.jpg")
thumb(A+"hero/day_cloudfall_ridge.jpg","SPORT & OUTDOORS","One island,","one big gym","#ffd229","#f5f2ea",O+"thumb_sport_1280x720.jpg")

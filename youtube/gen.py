import json, math, os, subprocess
from PIL import Image, ImageDraw, ImageFont, ImageFilter
OUT='/tmp/claude-0/-home-user-madeira-ativa/00f7f610-6adf-5325-acfb-3bae284816dd/scratchpad/youtube'
A='/home/user/madeira-ativa/ativa'; B='/home/user/azenhaai/bulldozer'
G='#16382A'; C='#EAE3D2'; Y='#C9A227'; G2='#0E2619'
F='/usr/share/fonts/opentype/inter/'
def f(w,s): return ImageFont.truetype(F+{'b':'InterDisplay-Bold.otf','x':'Inter-ExtraBold.otf','m':'InterDisplay-Medium.otf','r':'Inter-Regular.otf' if os.path.exists(F+'Inter-Regular.otf') else 'InterDisplay-Medium.otf'}[w],s)

def wheel(d,cx,cy,R,lw,col=C,hub=Y):
    d.ellipse([cx-R,cy-R,cx+R,cy+R],outline=col,width=lw)
    for a in (90,30,150):
        r=math.radians(a); dx,dy=R*math.cos(r),R*math.sin(r)
        d.line([cx-dx,cy-dy,cx+dx,cy+dy],fill=col,width=lw)
    for x,y in [(cx+R*math.cos(math.radians(a)),cy+R*math.sin(math.radians(a))) for a in range(30,390,60)]:
        d.ellipse([x-lw/2,y-lw/2,x+lw/2,y+lw/2],fill=col)
    h=R*4/22.7; d.ellipse([cx-h,cy-h,cx+h,cy+h],fill=hub)

# 1 avatar
im=Image.new('RGB',(800,800),G); d=ImageDraw.Draw(im); wheel(d,400,400,284,42); im.save(f'{OUT}/01_avatar_800.png')

# 2 banner
W,H=2560,1440; im=Image.new('RGB',(W,H),G); d=ImageDraw.Draw(im)
for i in range(0,W,6):  # subtle levada-contour lines outside safe zone
    pass
import random; random.seed(3)
for k in range(14):
    y0=80+k*95; pts=[(x, y0+28*math.sin(x/260+k*0.7)+14*math.sin(x/97+k)) for x in range(0,W+20,20)]
    d.line(pts,fill='#1F4A37',width=3)
sx,sy,sw,sh=(W-1546)//2,(H-423)//2,1546,423
d.rectangle([sx-40,sy-30,sx+sw+40,sy+sh+30],fill=G)
wheel(d,sx+190,sy+sh//2,165,26)
d.text((sx+410,sy+70),'Azenha.AI',font=f('x',132),fill=C)
d.text((sx+414,sy+235),'Data stories from Madeira',font=f('m',58),fill=C)
d.text((sx+414,sy+315),'Trails · Ultra races · Culture · Portuguese',font=f('m',40),fill=Y)
im.save(f'{OUT}/02_banner_2560x1440.png')
g=im.copy(); dg=ImageDraw.Draw(g)
dg.rectangle([sx,sy,sx+sw,sy+sh],outline='#ff4d4d',width=4); dg.rectangle([(W-1855)//2,(H-423)//2,(W+1855)//2,(H+423)//2],outline='#4da6ff',width=3)
dg.text((sx+10,sy+sh+10),'safe zone 1546×423 (all devices)',font=f('m',30),fill='#ff4d4d'); g.save(f'{OUT}/02b_banner_safezone_check.png')

# 3 Ativa: PR6 profile
lv=[l for l in json.load(open(f'{A}/levadas.json'))['levadas'] if l['code']=='PR 6'][0]
P=lv['profile']; D=lv['distance_km']; n=len(P)
def profile_frame(t, W=1920,H=1080, title=True):
    im=Image.new('RGB',(W,H),G); d=ImageDraw.Draw(im)
    L,R_,T,Bm=170,W-120,250,H-170; lo,hi=900,1300
    X=lambda i:L+(R_-L)*i/(n-1); Yy=lambda v:Bm-(Bm-T)*(v-lo)/(hi-lo)
    for v in range(900,1301,100):
        d.line([L,Yy(v),R_,Yy(v)],fill='#24503C',width=2); d.text((L-110,Yy(v)-18),f'{v} m',font=f('m',30),fill='#8FB3A0')
    for k in range(0,4): xx=L+(R_-L)*k/D; d.text((xx-20,Bm+20),f'{k} km',font=f('m',30),fill='#8FB3A0')
    d.text((R_-110,Bm+20),f'{D} km',font=f('m',30),fill=C)
    m=max(2,int(t*(n-1))+1); pts=[(X(i),Yy(P[i])) for i in range(m)]
    poly=pts+[(pts[-1][0],Bm),(L,Bm)]
    d.polygon(poly,fill='#2C5E46'); d.line(pts,fill=C,width=7,joint='curve')
    x,y=pts[-1]; d.ellipse([x-14,y-14,x+14,y+14],fill=Y)
    d.text((x+18 if x<W-300 else x-150,y-70),f'{P[m-1]} m',font=f('b',40),fill=Y)
    if title:
        d.text((L,70),'PR 6 · Levada das 25 Fontes',font=f('x',64),fill=C)
        d.text((L,160),f'One way {D} km · ascent {lv["ascent_m"]} m · descent {lv["descent_m"]} m · {lv["official"]["difficulty"]} · ~3 h (official)',font=f('m',34),fill='#B8CDBF')
    if t>=1:
        d.text((X(0)+10,Yy(P[0])-70),'Rabaçal (ER 105)',font=f('b',34),fill=C)
        d.text((X(n-1)-300,Yy(P[-1])-110),'25 Fontes',font=f('b',34),fill=C)
    d.text((L,H-70),'Elevation: EU-DEM via opentopodata · Trail: © OpenStreetMap · azenha.ai/ativa',font=f('m',26),fill='#7FA391')
    return im
profile_frame(1).save(f'{OUT}/10_ativa_pr6_profile.png')
# return-trip graphic
im=Image.new('RGB',(1920,1080),G); d=ImageDraw.Draw(im)
RT=P+P[::-1]; m2=len(RT); L,R_,T,Bm=170,1800,250,910; lo,hi=900,1300
X=lambda i:L+(R_-L)*i/(m2-1); Yy=lambda v:Bm-(Bm-T)*(v-lo)/(hi-lo)
for v in range(900,1301,100): d.line([L,Yy(v),R_,Yy(v)],fill='#24503C',width=2); d.text((L-110,Yy(v)-18),f'{v} m',font=f('m',30),fill='#8FB3A0')
a=[(X(i),Yy(RT[i])) for i in range(n)]; b=[(X(i),Yy(RT[i])) for i in range(n-1,m2)]
d.polygon(a+[(a[-1][0],Bm),(L,Bm)],fill='#2C5E46'); d.polygon(b+[(b[-1][0],Bm),(b[0][0],Bm)],fill='#5A4A1C')
d.line(a,fill=C,width=7); d.line(b,fill=Y,width=7)
d.text((L,70),'Out and back: the climb comes last',font=f('x',64),fill=C)
d.text((L,160),f'Official round trip 8.6 km · −{lv["descent_m"]} m out, +{lv["descent_m"]} m back (EU-DEM profile)',font=f('m',34),fill='#B8CDBF')
d.text((X(4),Bm+30),'OUT · downhill',font=f('b',36),fill=C); d.text((X(n+6),Bm+30),'BACK · uphill',font=f('b',36),fill=Y)
d.text((L,1010),'Elevation: EU-DEM via opentopodata · azenha.ai/ativa',font=f('m',26),fill='#7FA391')
im.save(f'{OUT}/11_ativa_pr6_roundtrip.png')
# animated profile MP4 (8 s, 30 fps + 2 s hold)
fr=f'{OUT}/_frames'; os.makedirs(fr,exist_ok=True)
for k in range(300):
    t=min(1,k/240); t=1-(1-t)**2
    profile_frame(t).save(f'{fr}/{k:04d}.png')
subprocess.run(['ffmpeg','-y','-loglevel','error','-framerate','30','-i',f'{fr}/%04d.png','-c:v','libx264','-pix_fmt','yuv420p','-crf','18',f'{OUT}/12_ativa_pr6_profile_anim.mp4'],check=True)
subprocess.run(['rm','-rf',fr])

# 4 Ativa thumbnail (placeholder photo -> replace with own frame)
bg=Image.open(f'{A}/hero/day_levada.jpg').convert('RGB'); s=720/bg.height; bg=bg.resize((int(bg.width*s),720)); x0=(bg.width-1280)//2; bg=bg.crop((x0,0,x0+1280,720))
ov=Image.new('RGBA',(1280,720),(0,0,0,0)); do=ImageDraw.Draw(ov)
for x in range(1280): do.line([x,0,x,720],fill=(14,38,25,int(235*max(0,1-x/900))))
im=Image.alpha_composite(bg.convert('RGBA'),ov); d=ImageDraw.Draw(im)
d.rounded_rectangle([50,50,250,130],18,fill=Y); d.text((72,58),'PR 6',font=f('x',62),fill=G)
d.text((50,160),'25 FONTES',font=f('x',120),fill=C)
d.text((54,300),'the climb is',font=f('b',64),fill=C); d.text((54,375),'on the way BACK',font=f('x',64),fill=Y)
# mini profile
pts=[(60+i*560/(n-1),640-(P[i]-950)*0.42) for i in range(n)]
d.line(pts,fill=C,width=6); d.text((640,600),'+275 m',font=f('x',56),fill=Y)
im.convert('RGB').save(f'{OUT}/20_thumb_ativa_pr6.jpg',quality=92)

# 5 BullDozer cultural map
s=json.load(open(f'{B}/src/data/surveys/wvs-secular.json'))['data']; e=json.load(open(f'{B}/src/data/surveys/wvs-emancipative.json'))['data']
S={o['iso']:o['value'] for o in s if o.get('iso')}
pts=[(o['entity'],o['group'],o['value'],S[o['iso']]) for o in e if o.get('iso') in S]
col={'Europe':'#60a5fa','Asia':'#34d399','Africa':'#fb923c','Americas':'#facc15'}
HL={'Germany','USA','Japan','China','Russia','Egypt','Brazil','Nigeria','Iran','South Korea','Czech Republic','UK','Pakistan'}
def cmap(W=1920,H=1080,title='The cultural map of the world',labels=True,hl=HL):
    im=Image.new('RGB',(W,H),'#0F1720'); d=ImageDraw.Draw(im)
    L,R_,T,Bm=200,W-140,200,H-170; x0,x1,y0,y1=0.2,0.72,0.14,0.62
    X=lambda v:L+(R_-L)*(v-x0)/(x1-x0); Yy=lambda v:Bm-(Bm-T)*(v-y0)/(y1-y0)
    for v in [0.2,0.3,0.4,0.5,0.6,0.7]: d.line([X(v),T,X(v),Bm],fill='#1E2A36',width=2); d.text((X(v)-28,Bm+14),f'{v:.1f}',font=f('m',26),fill='#7A8CA0')
    for v in [0.2,0.3,0.4,0.5,0.6]: d.line([L,Yy(v),R_,Yy(v)],fill='#1E2A36',width=2); d.text((L-70,Yy(v)-15),f'{v:.1f}',font=f('m',26),fill='#7A8CA0')
    for nm,g,x,y in pts:
        r=13 if nm in hl else 9; d.ellipse([X(x)-r,Yy(y)-r,X(x)+r,Yy(y)+r],fill=col[g],outline='#0F1720',width=2)
    for nm,g,x,y in pts:
        if labels and nm in hl:
            off={'South Korea':(-190,-16),'USA':(-80,-50),'Czech Republic':(16,-34)}.get(nm,(16,-16))
            d.text((X(x)+off[0],Yy(y)+off[1]),nm,font=f('b',28),fill='#E6EDF3')
    d.text((L+(R_-L)/2-330,Bm+55),'Survival  →  Self-expression values',font=f('b',34),fill='#C9D4DF')
    tl=Image.new('RGBA',(700,60),(0,0,0,0)); ImageDraw.Draw(tl).text((0,0),'Traditional  →  Secular values',font=f('b',34),fill='#C9D4DF'); tl=tl.rotate(90,expand=1)
    im.paste(tl,(40,int(T+(Bm-T)/2-350)),tl)
    d.text((L,50),title,font=f('x',60),fill='#E6EDF3')
    d.text((L,130),f'{len(pts)} countries · World Values Survey wave 7 (2017–2022)',font=f('m',30),fill='#9FB0C2')
    lx=R_-600
    for i,(g,c) in enumerate(col.items()): d.ellipse([lx+i*150,140,lx+i*150+22,162],fill=c); d.text((lx+i*150+30,132),g,font=f('m',28),fill='#C9D4DF')
    d.text((L,H-55),'Source: World Values Survey wave 7, SACSECVAL & RESEMAVAL · azenha.ai/bulldozer/stories/cultural-map',font=f('m',24),fill='#6B7C8F')
    return im,d,X,Yy
im,d,X,Yy=cmap(); im.save(f'{OUT}/30_bulldozer_cultural_map.png')
# quadrant explainer
im,d,X,Yy=cmap(title='Four extremes, three countries',labels=False,hl={'Czech Republic','Egypt','Germany'})
for nm,txt,dx,dy in [('Czech Republic','Most secular',20,-50),('Egypt','Most traditional AND most survival',20,10),('Germany','Most self-expression',-330,30)]:
    p=[q for q in pts if q[0]==nm][0]; d.text((X(p[2])+dx,Yy(p[3])+dy),f'{nm}: {txt}',font=f('b',30),fill=Y)
im.save(f'{OUT}/31_bulldozer_extremes.png')
# thumbnail
im=Image.new('RGB',(1280,720),'#0F1720'); d=ImageDraw.Draw(im)
X=lambda v:560+680*(v-0.2)/0.52; Yy=lambda v:680-620*(v-0.14)/0.48
for v in [0.3,0.4,0.5,0.6,0.7]: d.line([X(v),40,X(v),690],fill='#1A2531',width=2)
for nm,g,x,y in pts:
    r=12; d.ellipse([X(x)-r,Yy(y)-r,X(x)+r,Yy(y)+r],fill=col[g],outline='#0F1720',width=2)
ov=Image.new('RGBA',(1280,720),(0,0,0,0)); do=ImageDraw.Draw(ov)
for x in range(1280): do.line([x,0,x,720],fill=(15,23,32,int(245*max(0,min(1,(820-x)/300)))))
im=Image.alpha_composite(im.convert('RGBA'),ov); d=ImageDraw.Draw(im)
d.text((60,70),'WHERE DOES',font=f('x',96),fill='#E6EDF3'); d.text((60,175),'YOUR COUNTRY',font=f('x',96),fill='#E6EDF3'); d.text((60,280),'SIT?',font=f('x',96),fill=Y)
d.rounded_rectangle([60,430,640,505],16,fill='#60a5fa'); d.text((82,438),'THE CULTURAL MAP',font=f('x',50),fill='#0F1720')
d.text((62,540),'63 countries · World Values Survey',font=f('b',36),fill='#C9D4DF')
im.convert('RGB').save(f'{OUT}/40_thumb_bulldozer_cultural_map.jpg',quality=92)
print('ok')

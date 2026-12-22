import sys,subprocess,os; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H+'/../../engine')
from icons import icons
I=icons(['flag:pt','flag:br','noto:high-speed-train'])
html=f'''<!doctype html><meta charset=utf-8><style>*{{margin:0;box-sizing:border-box}}body{{width:1280px;height:720px;overflow:hidden;font-family:"Inter Display",Inter;position:relative;color:#fff;letter-spacing:-.03em}}
.h{{position:absolute;top:0;width:640px;height:720px}}.w{{position:absolute;width:640px;text-align:center;font-weight:900;top:345px;font-size:118px}}.f{{position:absolute;width:150px;height:150px;top:540px}}
.t{{position:absolute;left:0;width:1280px;top:34px;text-align:center;font-weight:900;font-size:108px}}.t span{{background:#0d2a22;border-radius:28px;padding:8px 44px 16px}}.i{{position:absolute;left:530px;top:190px;width:220px;height:220px;border-radius:50%;background:#0d2a22;padding:42px;border:10px solid #ffc53d}}</style>
<div class=h style="left:0;background:#17803f"></div><div class=h style="left:640px;background:#ffd83a"></div>
<div class=t><span>Which is Portugal?</span></div><div class=w style="left:0;top:400px">comboio</div><div class=w style="left:640px;top:400px;color:#12271f">trem</div>
<div class=i>{I["noto:high-speed-train"]}</div><div class=f style="left:565px;top:545px;font-size:150px;font-weight:900;text-align:center;line-height:150px;background:#0d2a22;border-radius:50%;color:#ffc53d">?</div>'''
open(H+'/thumb.html','w').write(html); out=H+'/../../out/papagaio_portugal_or_brazil_quiz/thumb_pt_or_br_1280x720.jpg'
js=f"const{{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch();const p=await b.newPage({{viewport:{{width:1280,height:720}}}});await p.goto('file://{H}/thumb.html');await p.screenshot({{path:'{os.path.abspath(out)}',type:'jpeg',quality:93}});await b.close()}})()"
subprocess.run(['node','-e',js],check=True)

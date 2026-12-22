import os, sys, json; H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H); import data as D, subprocess
o = os.path.abspath(H + "/../../out/ativa_miut_by_the_numbers"); f = o + "/thumb.html"; open(f, "w").write(open(H + "/thumb.html").read().replace("__P__", json.dumps(D.PROF["Legend"])))
js = "const{chromium}=require('playwright');(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:1280,height:720}});await p.goto('file://%s');await p.evaluate(()=>document.fonts.ready);await p.screenshot({path:'%s/thumb_miut_1280x720.jpg',type:'jpeg',quality:92});await b.close()})()" % (f, o)
subprocess.run(["node", "-e", js], check=True)

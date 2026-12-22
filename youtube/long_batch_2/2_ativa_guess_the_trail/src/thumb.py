import sys,os; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H); from data import *
p=trail("PR 2")["p"]; n=len(p)-1; pts=[(-20+1320*i/n, 724-(v-400)*.5) for i,v in enumerate(p)]; d="M"+"L".join(f"{x:.1f} {y:.1f}" for x,y in pts)
open(H+"/thumb.html","w").write(f'''<!doctype html><meta charset=utf-8><style>*{{margin:0}}body{{width:1280px;height:720px;overflow:hidden;background:#143322;font-family:"Inter Display",Inter}}</style>
<svg width=1280 height=720 viewBox="0 0 1280 720"><rect width=1280 height=720 fill="#143322"/><g transform="scale(.6667)"><path d="{contours()}" fill=none stroke="#235238" stroke-width=4 /></g>
<path d="{d}L1300 720L-20 720Z" fill="#2b6343"/><path d="{d}" fill=none stroke="#ffd229" stroke-width=20 stroke-linejoin=round stroke-linecap=round />
<text x=44 y=152 font-size=136 font-weight=900 fill="#f5f2ea" letter-spacing=-2>NAME THIS TRAIL</text>
<text x=470 y=640 font-size=410 font-weight=900 fill="#ffd229" text-anchor=middle>?</text></svg>''')

import os,re,json,subprocess,sys
R=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'))
files=[]
for base in ['youtube','marketing/weekly/out']:
    for dp,dn,fn in os.walk(f'{R}/{base}'):
        if '/src' in dp: continue
        for f in fn:
            if f.endswith('.mp4') and f!='bg.mp4' and not f.endswith('_v.mp4'):
                files.append(os.path.relpath(f'{dp}/{f}',R))
LG=r'(en|pt|de|ru)'
groups={}
for p in sorted(files):
    d,b=os.path.split(p)
    m=list(re.finditer(rf'_{LG}(?=[_.])',b))
    if m and not b.endswith('_multitrack.mp4'):
        mm=m[-1]; key=d+'/'+b[:mm.start()]+'_{lg}'+b[mm.end():]; lg=mm.group(1)
    else: key=p; lg='—'
    groups.setdefault(key,{})[lg]=p
json.dump(groups,open(sys.argv[1],'w'),indent=0,ensure_ascii=False)
print(len(files),len(groups))
from collections import Counter
print(Counter(k.split('/')[1] if k.startswith('youtube/') and k.count('/')>1 else k.split('/')[0]+'/'+k.split('/')[1] for k in groups))

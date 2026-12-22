import json, urllib.request, subprocess, sys, os
def ortts(text, path, voice='Charon', model='google/gemini-2.5-flash-tts', instr=None, fmt='pcm'):
    b={'model':model,'input':text,'voice':voice,'response_format':fmt}
    if instr: b['instructions']=instr
    r=urllib.request.Request('https://openrouter.ai/api/v1/audio/speech',data=json.dumps(b).encode(),headers={'Content-Type':'application/json','Authorization':'Bearer x'})
    try:
        x=urllib.request.urlopen(r,timeout=60); d=x.read(); return x.headers.get('Content-Type'),d
    except urllib.error.HTTPError as e: return 'ERR',e.read()
if __name__=='__main__':
    P='Say this in European Portuguese as spoken in Lisbon, Portugal (not Brazilian), clearly and naturally: '
    for n,(t,kw) in enumerate([(P+'O autocarro.',{}),('O autocarro.',{'instr':'European Portuguese accent from Lisbon, Portugal. Not Brazilian. Clear, natural.'})]):
        ct,d=ortts(t,'',**kw); print(n,ct,len(d),d[:200] if ct=='ERR' else '')
        open(f'test/g{n}.pcm','wb').write(d)

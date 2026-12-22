"""pt-PT word audio: Gemini TTS through OpenRouter, cached by text+voice; checks for real PCM."""
import wave,time,os,hashlib,json,sys
from ortts import ortts
INS='European Portuguese as spoken in Lisbon, Portugal, not Brazilian. Clear, natural, friendly.'
C=os.path.join(os.path.dirname(os.path.abspath(__file__)),'ptcache'); os.makedirs(C,exist_ok=True)
def pt(text,voice='Charon',ver=0):
    f=f"{C}/{hashlib.md5(f'{text}|{voice}|{ver}'.encode()).hexdigest()[:12]}.wav"
    if os.path.exists(f): return f
    for k in range(5):
        ct,d=ortts(text,'',voice=voice,instr=INS)
        if ct!='ERR' and len(d)>8000:
            d=d[:len(d)//2*2]; w=wave.open(f,'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(24000); w.writeframes(d); w.close()
            open(f+'.txt','w').write(text); return f
        print('retry',text,str(d[:220]),file=sys.stderr); time.sleep(3+4*k)
    raise SystemExit('no audio for '+text)

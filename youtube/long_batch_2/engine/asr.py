import subprocess, numpy as np
from faster_whisper import WhisperModel
_M={}
def pcm(path):
    r=subprocess.run(['ffmpeg','-v','error','-i',path,'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True)
    return np.frombuffer(r.stdout,dtype=np.float32)
def asr(path,lang='en',size='small',words=False,**k):
    if size not in _M: _M[size]=WhisperModel(size,device='cpu',compute_type='int8')
    s,_=_M[size].transcribe(pcm(path) if isinstance(path,str) else path,language=lang,word_timestamps=words,**k)
    return list(s)

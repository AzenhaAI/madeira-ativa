import sys,json; sys.path.insert(0,sys.argv[1]); from asr import asr,pcm
a=pcm(sys.argv[1]+"/out/ativa_miut_by_the_numbers/audio.m4a")
for x,y in ((151,158),(193,212),(222,232),(282,295),(308,315),(355,391)):
    for s in asr(a[x*16000:y*16000]): print(round(x+s.start,1),s.text)

import sys,json
from faster_whisper import WhisperModel
m=WhisperModel(sys.argv[1],device="cpu",compute_type="int8")
import numpy as np,wave
wf=wave.open(sys.argv[2]);a=np.frombuffer(wf.readframes(wf.getnframes()),np.int16).astype(np.float32)/32768
segs,_=m.transcribe(a,language="es",word_timestamps=True,beam_size=5,vad_filter=False)
out=[]
for s in segs:
    print(f"[{s.start:6.2f}-{s.end:6.2f}] {s.text}")
    for w in s.words: out.append({"text":w.word.strip(),"start":round(w.start,3),"end":round(w.end,3)})
json.dump(out,open(sys.argv[3],"w"),ensure_ascii=False)

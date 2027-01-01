import soundfile as sf,numpy as np, time,json
from pathlib import Path
from faster_whisper import WhisperModel
from scipy.signal import resample_poly
m=WhisperModel('../../voice/asr-small',device='cpu',compute_type='int8',cpu_threads=4)
lines=[l.split('|') for l in Path('story').read_text().strip().splitlines()]
for n in range(3):
 for i in range(0,len(lines),6):
  f=Path('asr%d-%02d.json'%(n,i))
  if f.exists():continue
  l=lines[i:i+6]
  while not Path('takes/%s-%d.wav'%(l[-1][0],n)).exists():time.sleep(1)
  time.sleep(.08)
  y=[];r=[]
  for k,p,t in l:
   x=sf.read('takes/%s-%d.wav'%(k,n))[0]; x=resample_poly(x,1,3)
   y.append(np.zeros(6400));a=sum(len(v) for v in y)/16000
   y.append(x);r.append(dict(k=k,start=a,end=a+len(x)/16000,ref=t))
  out=m.transcribe(np.concatenate(y).astype('f'),language='vi',beam_size=3,temperature=0,condition_on_previous_text=False,word_timestamps=True)[0]
  words=[dict(w=w.word,a=w.start,b=w.end,q=w.probability) for seg in out for w in seg.words]
  for d in r:
   d['hyp']=' '.join(w['w'].strip() for w in words if d['start']-.18<=(w['a']+w['b'])/2<d['end']+.22)
   print(n,d['k'],d['hyp'],flush=True)
  f.write_text(json.dumps(r,ensure_ascii=False))

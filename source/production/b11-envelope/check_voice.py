import pathlib, json, re,unicodedata, numpy as np, soundfile as sf
from scipy.signal import resample_poly
from faster_whisper import WhisperModel
P=pathlib.Path(__file__).parent
M=WhisperModel(str(P.parents[1]/'voice/asr-small'), device='cpu',compute_type='int8',cpu_threads=2)
def tokens(s):
 table={0:'không',1:'một',2:'hai',3:'ba',4:'bốn',5:'năm',6:'sáu',7:'bảy',8:'tám',9:'chín',10:'mười',15:'mười lăm',20:'hai mươi',50:'năm mươi'}
 s=unicodedata.normalize('NFC',s.casefold())
 s=re.sub(r'(\d+)h(\d+)',r'\1 giờ \2',s)
 s=re.sub(r'\b\d+\b',lambda m:table.get(int(m[0]),m[0]),s)
 s=re.sub(r'\bhành lang bê\b','hành lang b',s)
 return re.findall(r'[^\W_]+',s)
def dist(a,b):
 v=list(range(len(b)+1))
 for i,x in enumerate(a,1):
  n=[i]
  for j,y in enumerate(b,1):n.append(min(n[-1]+1,v[j]+1,v[j-1]+(x!=y)))
  v=n
 return v[-1]
out=[]
for i in range(1,7):
 d=P/'film'/f'part{i}'
 q=json.loads((d/'request.json').read_text());c=json.loads((d/'cues.json').read_text())
 sr=16000;a=np.zeros(round(sr*q['seconds']),np.float32)
 for j,v in enumerate(c):
  y,orig=sf.read(d/'voice'/f'{j:02d}.wav',dtype='float32')
  y=resample_poly(y,1,orig//sr)
  z=round(v['start']*sr);a[z:z+len(y)]=y
 text=' '.join(s.text.strip() for s in M.transcribe(a,language='vi',beam_size=5,temperature=0,condition_on_previous_text=False)[0]);e=dist(tokens(text),tokens(q['story']))
 out.append(dict(scene=i,edits=e,units=len(tokens(q['story'])),transcript=text,expected=q['story']))
 print(i,e,len(tokens(q['story'])),text,flush=True)
 (P/'whole-scene-asr.json').write_text(json.dumps(out,ensure_ascii=False,indent=2))

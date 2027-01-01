"""Compare narration cuts before the clock is committed. Never retime speech."""
from pathlib import Path
import numpy as np, json,sys,soundfile as sf, re,unicodedata
from faster_whisper import WhisperModel
from timecode import save
root=Path(__file__).resolve().parents[1]
model=WhisperModel(str(root/'voice/asr-small'),device='cpu',compute_type='int8',cpu_threads=4)
def tokens(s):
 numbers='không một hai ba bốn năm sáu bảy tám chín mười'.split()
 return [numbers[int(w)] if w.isdecimal() and len(w)<=2 and int(w)<=10 else w for w in re.findall(r'[^\W_]+',unicodedata.normalize('NFC',s).casefold())]
def edits(a,b):
 row=list(range(len(b)+1))
 for i,x in enumerate(a,1):
  nxt=[i]
  for j,y in enumerate(b,1):nxt.append(min(nxt[-1]+1,row[j]+1,row[j-1]+(x!=y)))
  row=nxt
 return row[-1]
def audition(d):
 read=lambda x:json.loads((d/x).read_text())
 h=read('direction.json');lines=read('story.json')['lines']
 rows=read('audition.json')['all_takes']
 cache={};vi=h[0]['take'].split('-')[0];sr=16000
 from scipy.signal import resample_poly
 def get(i,key):
  k=lines[i]['id']+'-'+key
  if k not in cache:
   y,r=sf.read(d/'takes'/(k+'.wav'),dtype='float32')
   cache[k]=np.concatenate([resample_poly(y,1,r//sr),np.zeros(round((.04+h[i]['pause'])*sr),'f')])
  return cache[k]
 report=[]
 for start in range(0,len(lines),6):
  end=min(len(lines),start+6)
  if end==len(lines)-1:end+=1
  if len(lines)>1 and start==len(lines)-1:break
  target=' '.join(l['text'] for l in lines[start:end])
  base=[a['take'] for a in h[start:end]]
  best=None;trials=[]
  candidates=[base]+[['%s-%d'%(vi,j)]*len(base) for j in range(3)]
  for j,l in enumerate(lines[start:end]):
   if not any(x['line']==l['id'] and x['errors'] and x['take']==l['id']+'-'+base[j] for x in rows):continue
   for alt in range(3):
    row=base.copy();row[j]=vi+'-'+str(alt);candidates.append(row)
  for keys in dict.fromkeys(map(tuple,candidates)):
   y=np.concatenate([np.zeros(4480,'f')]+[get(i,k) for i,k in enumerate(keys,start)])
   t=' '.join(s.text.strip() for s in model.transcribe(y,language='vi',temperature=0,beam_size=5,condition_on_previous_text=False)[0])
   e=edits(tokens(t),tokens(target))
   trials.append(dict(keys=keys,transcript=t,edits=e));print(d,start,keys,e,t,flush=True)
   if best is None or e<best['edits']:best=trials[-1]
   if e==0:break
  report.append(dict(start=start,target=target,best=best,trials=trials))
  for i,k in enumerate(best['keys'],start):h[i]['take']=k
 save(d/'context.json',report);save(d/'direction.suggested.json',h)
for p in sys.argv[1:]:audition(Path(p))

"""Blind local ASR + acoustic diagnostics. Scores are technical, NOT ear review."""
import argparse, json, re, subprocess, math, hashlib, unicodedata, pathlib,wave
import numpy as np
from faster_whisper import WhisperModel
p=argparse.ArgumentParser();p.add_argument('project',type=pathlib.Path);p.add_argument('--reference-dir',type=pathlib.Path);p.add_argument('--reuse-asr',action='store_true');a=p.parse_args();d=a.project.resolve();root=pathlib.Path(__file__).resolve().parent.parent
s=json.loads((d/'story.json').read_text());model=None if a.reuse_asr else WhisperModel(str(root/'voice/asr-small'),device='cpu',compute_type='int8',cpu_threads=4)
def decode(path,ss=None,dur=None):
 cmd=['ffmpeg','-v','error'];cmd+=['-ss',str(ss)] if ss is not None else [];cmd+=['-i',str(path)];cmd+=['-t',str(dur)] if dur else [];return np.frombuffer(subprocess.check_output(cmd+['-ac','1','-ar','16000','-f','f32le','-']),np.float32)
def tokens(t):
 # ASR may format spoken numbers as digits. Keep tones and words intact.
 number={'0':'không','1':'một','2':'hai','3':'ba','4':'bốn','5':'năm','6':'sáu','7':'bảy','8':'tám','9':'chín','10':'mười'}
 return [number.get(x,x) for x in re.findall(r'[^\W_]+',unicodedata.normalize('NFC',t).lower())]

def distance(a,b):
 prev=list(range(len(b)+1))
 for i,x in enumerate(a,1):
  cur=[i]
  for j,y in enumerate(b,1):cur.append(min(cur[-1]+1,prev[j]+1,prev[j-1]+(x!=y)))
  prev=cur
 return prev[-1]
def acoustic(y):
 if len(y)<640:return {}
 hop=160;win=480;f0=[];rms=[]
 for i in range(0,len(y)-win,hop):
  f=y[i:i+win].astype(float);f-=f.mean();r=np.sqrt(np.mean(f*f));rms.append(r)
  if r<.009:continue
  c=np.correlate(f,f,'full')[win-1:];k0,k1=40,228;seg=c[k0:k1];j=int(np.argmax(seg))+k0
  if c[0] and c[j]/c[0]>.40 and j<k1-2:
   f0.append(16000/j)
 pitch=float(12*np.log2(np.percentile(f0,90)/np.percentile(f0,10))) if len(f0)>8 else 0
 rms=np.array(rms);vr=rms[rms>.009];var=float(20*np.log10(np.percentile(vr,90)/max(.0001,np.percentile(vr,15)))) if len(vr)>4 else 0
 return {'pitch_p90_p10_semitones':round(pitch,2),'speech_energy_spread_db':round(var,2),'nonquiet_fraction':round(float(np.mean(rms>.009)),3),'duration':len(y)/16000}
refs=[]
if a.reference_dir:
 for name,ss,dur in [('Tình hình thế giới sẽ như thế nào trong năm 2027.mp3',475,11),('Kết bạn trong thời buổi này  Giang Ơi Radio.mp3',240,14)]:
  f=a.reference_dir/name
  if f.exists():refs.append(dict(file=name,offset=ss,analysis=acoustic(decode(f,ss,dur))))
rows=[];out=d/'takes'
if a.reuse_asr:
 old=json.loads((d/'audition.json').read_text())
 refs=old['reference_metrics']
 for x in old['all_takes']:
  line=next(l for l in s['lines'] if l['id']==x['line'])
  meta=json.loads((out/(x['take']+'.json')).read_text())
  assert meta['text']==line['text'] and x['text']==line['text'] and x['voice']==meta['voice']
  assert hashlib.sha256((out/(x['take']+'.wav')).read_bytes()).hexdigest()==meta['sha256']
  olderr=x['errors'];x['errors']=distance(tokens(line['text']),tokens(x['transcript']))
  x['score']+=100*(x['errors']-olderr);rows.append(x)
for line in ([] if a.reuse_asr else s['lines']):
 for f in sorted(out.glob(line['id']+'-*.wav')):
  m=json.loads(f.with_suffix('.json').read_text());assert m['text']==line['text']
  y=decode(f);ss,info=model.transcribe(y,language='vi',beam_size=4,word_timestamps=True,condition_on_previous_text=False,temperature=0,vad_filter=False)
  segments=list(ss);trans=' '.join(x.text.strip() for x in segments);w=[dict(word=q.word.strip(),start=float(q.start),end=float(q.end),probability=float(q.probability)) for x in segments for q in (x.words or [])]
  er=distance(tokens(line['text']),tokens(trans));v=acoustic(y);fit=len(y)/16000<=line['latest_end']-line['at']
  # Prioritize exact words, no truncation, a single voice, then prefer plausible
  # prosodic energy and pitch variation without claiming human listener quality.
  penalty=100*er+500*(not fit)+max(0,2.5-v.get('pitch_p90_p10_semitones',0))*2+max(0,v.get('pitch_p90_p10_semitones',0)-15)+max(0,6-v.get('speech_energy_spread_db',0))*.4
  rows.append(dict(line=line['id'],take=f.stem,voice=m['voice'],text=line['text'],transcript=trans,errors=er,fit=bool(fit),score=round(penalty,3),words=w,acoustic=v));print(f.stem,er,trans,flush=True)
groups=[]
for voice in s['voices']:
 best=[min((x for x in rows if x['line']==l['id'] and x['voice']==voice),key=lambda x:(x['score'],x['take'])) for l in s['lines']]
 groups.append((sum(x['score'] for x in best),voice,best))
score,v,best=min(groups,key=lambda x:x[0])
# We never count automated transcription/metrics as human audition.
report=dict(selected_voice=v,selected=best,all_takes=rows,reference_metrics=refs,objective_errors=sum(x['errors'] for x in best),fit=all(x['fit'] for x in best),human_audition='not_checked',method='Blind ASR, sample durations, acoustic range; no reference identity cloning')
(d/'audition.json').write_text(json.dumps(report,ensure_ascii=False,indent=2))
print('CHOSEN',v,score,report['objective_errors'],flush=True)

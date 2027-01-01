import sys,re,json,subprocess as sp,hashlib,pathlib, numpy as np
from faster_whisper import WhisperModel
from scipy.signal import resample_poly
P=pathlib.Path(__file__).parent
film=P/'film';root=P.parents[1];final=root/'Chiec-phong-bi-trong-NET-KE-B11.mp4'
def run(*args):return sp.check_output(list(map(str,args)))
info=json.loads(run('ffprobe','-v','error','-show_streams','-show_format','-of','json',final))
v=next(x for x in info['streams'] if x['codec_type']=='video');a=next(x for x in info['streams'] if x['codec_type']=='audio')
tl=json.loads((film/'timeline.json').read_text());expected=tl['duration']
assert v['width']==1920 and v['height']==1080 and int(v['nb_frames'])==round(expected*30)
assert a['channels']==2 and a['sample_rate']=='48000'
def fmt(ts):
 k=round(ts*1000);return f'{k//3600000:02}:{k//60000%60:02}:{k//1000%60:02},{k%1000:03}'
# derive master SRT from actual individual native mix speech timings, not estimated script.
blocks=[];idx=0
for i,(offset,duration) in enumerate(tl['parts'],1):
 s=json.loads((film/f'part{i}'/'speech.json').read_text())
 for x in s:
  idx+=1
  blocks.append(f"{idx}\n{fmt(offset+x['start'])} --> {fmt(offset+x['caption_end'])}\n"+'\n'.join(x['lines']))
(film/'Chiec-phong-bi-trong.srt').write_text('\n\n'.join(blocks)+'\n')
def tokens(s):
 import unicodedata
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
pcm=np.frombuffer(run('ffmpeg','-v','error','-xerror','-i',final,'-vn','-ac','1','-ar','16000','-f','f32le','-'),np.float32)
print('decoded samples',len(pcm),'duration',len(pcm)/16000,'peak',float(abs(pcm).max()),flush=True)
# Compare final encoded audio against decoded native segment audio with offset residual search.
sync=[]
for i,(offset,duration) in enumerate(tl['parts'],1):
 p=np.frombuffer(run('ffmpeg','-v','error','-i',film/f'part{i}'/'final.mp4','-vn','-ac','1','-ar','16000','-f','f32le','-'),np.float32)
 # pick three active 0.8s regions, search +/- 120ms; ambient low enough for correlation.
 for q in [.2,.5,.8]:
  start=max(0,min(round((duration*q)*16000),len(p)-12800));x=p[start:start+12800]
  if np.sqrt(np.mean(x*x))<.02:continue
  frm=round(offset*16000)+start;W=round(.12*16000);lo=max(0,frm-W);hi=min(len(pcm),frm+len(x)+W)
  y=pcm[lo:hi]
  if len(y)<len(x):continue
  from scipy.signal import correlate
  cor=correlate(y,x,mode='valid',method='fft');best=int(np.argmax(cor));z=y[best:best+len(x)]
  coeff=float(np.corrcoef(x,z)[0,1]);lag=(lo+best-frm)/16000
  sync.append(dict(scene=i,offset_s=round(lag,5),correlation=round(coeff,4)))
print('sync probes',sync,flush=True)
q=dict(duration=expected,frames=int(v['nb_frames']),dimensions=[v['width'],v['height']],fps=v['r_frame_rate'],audio_codec=a['codec_name'],audio_duration=float(a['duration']),peak=float(abs(pcm).max()),sha256=hashlib.sha256(final.read_bytes()).hexdigest(),cues=idx,sync=sync,visual_review='encoded sampled frames plus native proof sheets; no full real-time human viewing',voice_review='ASR and acoustic diagnostics; no human listening certification')
(film/'delivery-qa.json').write_text(json.dumps(q,ensure_ascii=False,indent=2))
# Independent unprimed recognition with VAD, avoids hallucinations after long silence.
model=WhisperModel(str(root/'voice/asr-small'),device='cpu',compute_type='int8',cpu_threads=3)
asr=[]
for i,(offset,duration) in enumerate(tl['parts'],1):
 part=pcm[round(offset*16000):round((offset+duration)*16000)]
 expected_text=json.loads((film/f'part{i}'/'request.json').read_text())['story']
 transcript=' '.join(s.text.strip() for s in model.transcribe(part,language='vi',beam_size=5,temperature=0,condition_on_previous_text=False,vad_filter=True,vad_parameters={'min_silence_duration_ms':400})[0])
 e=dist(tokens(transcript),tokens(expected_text))
 asr.append(dict(scene=i,errors=e,units=len(tokens(expected_text)),transcript=transcript,expected=expected_text))
 print(i,e,len(tokens(expected_text)),transcript,flush=True)
 (film/'final-asr.json').write_text(json.dumps(asr,ensure_ascii=False,indent=2))
q['asr_errors']=sum(x['errors'] for x in asr);q['asr_units']=sum(x['units'] for x in asr);(film/'delivery-qa.json').write_text(json.dumps(q,ensure_ascii=False,indent=2))
print('FINALQA',q,flush=True)

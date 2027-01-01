import json,subprocess as sp,numpy as np,pathlib,sys,hashlib,re,unicodedata
from faster_whisper import WhisperModel
root=pathlib.Path(__file__).resolve().parents[1]
model=WhisperModel(str(root/'voice/asr-small'),device='cpu',compute_type='int8',cpu_threads=3)
def run(*args):return sp.check_output(list(map(str,args)))
def tokens(s):return re.findall(r'\w+',unicodedata.normalize('NFC',s).lower().replace('3','ba'))
def distance(a,b):
 row=list(range(len(b)+1))
 for i,x in enumerate(a,1):
  nxt=[i]
  for j,y in enumerate(b,1):nxt.append(min(nxt[-1]+1,row[j]+1,row[j-1]+(x!=y)))
  row=nxt
 return row[-1]
for file in sys.argv[1:]:
 f=pathlib.Path(file);d=f.parent;six=f.name=='preview.mp4';script=(d/'story.txt').read_text() if six else json.loads((d/'request.json').read_text())['story']
 info=json.loads(run('ffprobe','-v','error','-show_streams','-of','json',f))['streams']
 v,a=[next(s for s in info if s['codec_type']==k) for k in ['video','audio']]
 pcm=np.frombuffer(run('ffmpeg','-v','error','-xerror','-i',f,'-ac','1','-ar','16000','-f','f32le','-'),np.float32)
 text=' '.join(s.text.strip() for s in model.transcribe(pcm,language='vi',temperature=0,beam_size=5,condition_on_previous_text=False)[0])
 arr=np.frombuffer(run('ffmpeg','-v','error','-xerror','-i',f,'-vf','fps=4,scale=90:160,format=gray','-f','rawvideo','-'),np.uint8).reshape(-1,160,90)[:,25:122].astype('i2')
 delta=np.mean(abs(np.diff(arr,axis=0))>12,axis=(1,2))
 low=np.where(delta<.01)[0]/4
 log=sp.run(['ffmpeg','-hide_banner','-i',str(f),'-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr.split('Summary:')[-1]
 q=dict(file=f.name,sha256=hashlib.sha256(f.read_bytes()).hexdigest(),frames=int(v['nb_frames']),dimensions=[v['width'],v['height']],fps=v['r_frame_rate'],audio=a['codec_name'],channels=a['channels'],drift_ms=round(1000*abs(float(a['duration'])-float(v['duration']))),lufs=float(re.search(r'I:\s+([-.0-9]+)',log)[1]),peak_db=float(re.search(r'Peak:\s+([-.0-9]+)',log)[1]),asr=text,script=script,edits=distance(tokens(text),tokens(script)),units=len(tokens(script)),low_change_seconds=list(low),intervals=len(delta),approved=False)
 print(q,flush=True);(d/'qc.json').write_text(json.dumps(q,indent=2,ensure_ascii=False))
 if q['drift_ms']>50 or q['channels']!=2 or q['fps']!='30/1' or np.max(abs(pcm))<.1:raise ValueError('stream check failed')

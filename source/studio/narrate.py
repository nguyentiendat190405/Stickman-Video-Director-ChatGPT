"""Vietnamese speech + sample-accurate phrase spans and B5 levels, CPU only."""
import time,sys,os,json,hashlib,resource,argparse,socket,math
from pathlib import Path
from local_only import restrict_network
restrict_network()
start=time.monotonic()
root=Path(__file__).resolve().parent.parent
os.environ.update(HF_HUB_CACHE=str(root/'voice/cache'),HF_HUB_OFFLINE='1',HF_HUB_DISABLE_TELEMETRY='1',OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',GRADIO_ANALYTICS_ENABLED='False')
attempts=[]
def guard(event,args):
    if event=='socket.connect' and args[0].family in (socket.AF_INET,socket.AF_INET6):
        attempts.append(event)
        raise PermissionError('Narration is offline')
sys.addaudithook(guard)
import onnxruntime as ort
ort.disable_telemetry_events()
import numpy as np
import soundfile as sf
from vieneu import Vieneu
def stamp(samples):
    ms=round(samples*1000/48000)
    return f'{ms//3600000:02d}:{ms//60000%60:02d}:{ms//1000%60:02d},{ms%1000:03d}'
def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('brief',type=Path);ap.add_argument('out',type=Path)
    a=ap.parse_args()
    data=json.loads(a.brief.read_text(encoding='utf-8'))
    lines=data['lines'];fps=int(data.get('fps',30))
    assert 1<=fps<=60 and lines and len(set(t['id'] for t in lines))==len(lines)
    assert all(t['text'].strip() and t.get('caption',t['text']).strip() for t in lines)
    folder=a.out.resolve()
    folder.mkdir(exist_ok=False,parents=True)
    tts=Vieneu(mode='v3turbo',device='cpu',backend='onnx',precision='int8',threads=4)
    hz=tts.sample_rate
    assert hz==48000 and data['voice'] in tts._preset_voices
    load=time.monotonic()-start
    cursor=0;total_gen=0;audio_samples=0;captions=[];cues=[];blocks=[]
    with sf.SoundFile(str(folder/'narration.wav'),mode='w',samplerate=hz,channels=1,subtype='PCM_16') as track:
        for n,t in enumerate(lines,1):
            seed=int.from_bytes(hashlib.sha256((data['voice']+'|'+t['id']+'|'+t['text']).encode()).digest()[:4],'big')
            np.random.seed(seed)
            t0=time.monotonic()
            audio=np.asarray(tts.infer(t['text'],voice=data['voice']),dtype=np.float32).reshape(-1)
            elapsed=time.monotonic()-t0;total_gen+=elapsed
            if len(audio)<hz//8 or not np.all(np.isfinite(audio)) or np.max(np.abs(audio))<0.002:raise ValueError(t['id'])
            audio=audio/max(1.,float(np.max(np.abs(audio)))/.96)
            begin=cursor;cursor+=len(audio);audio_samples+=len(audio)
            track.write(audio)
            caption=t.get('caption',t['text'])
            cues.append({'start':begin/hz,'end':cursor/hz,'text':caption})
            captions.append(f"{n}\n{stamp(begin)} --> {stamp(cursor)}\n{caption}\n\n")
            blocks.append(dict(t,seed=seed,start_sample=begin,end_sample=cursor,inference_s=round(elapsed,4)))
            gap=round(min(.8,max(0,float(t.get('pause_s',.16 if n<len(lines) else .1))))*hz)
            track.write(np.zeros(gap,dtype=np.float32));cursor+=gap
    (folder/'vi.srt').write_text(''.join(captions),encoding='utf-8')
    def put(file,value):(folder/file).write_text(json.dumps(value,ensure_ascii=False,indent=2),encoding='utf-8')
    put('captions.json',cues)
    metrics={'voice':data['voice'],'sample_rate':hz,'fps':fps,'preset_count':len(tts._preset_voices),'load_s':round(load,3),'synthesis_s':round(total_gen,3),'speech_s':round(audio_samples/hz,3),'duration_s':cursor/hz,'rtf':round(total_gen*hz/audio_samples,3),'peak_RSS_MiB':round(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1024,2),'blocked_python_connections':len(attempts),'network':'Linux worker socket creation denied, telemetry disabled','timing':'phrase boundaries, not word alignment'}
    print(json.dumps(metrics,ensure_ascii=False),flush=True);put('timing.json',dict(metrics,lines=blocks))
if __name__=='__main__':main()

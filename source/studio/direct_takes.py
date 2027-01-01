"""Reusable local Vietnamese audition stage. Keep one speaker per film; directions are never spoken."""
from narrate import Vieneu
import argparse,json,hashlib,pathlib,numpy as np,soundfile as sf
p=argparse.ArgumentParser();p.add_argument('project',type=pathlib.Path);a=p.parse_args();d=a.project.resolve();s=json.loads((d/'story.json').read_text());out=d/'takes';out.mkdir(exist_ok=True)
v=Vieneu(mode='v3turbo',device='cpu',backend='onnx',precision='int8',threads=4)
for vi,voice in enumerate(s['voices']):
 assert voice in v._preset_voices
 for line in s['lines']:
  for n,temp in enumerate([.58,.74,.88]):
   name=f"{line['id']}-{vi}-{n}"; meta=out/(name+'.json'); wav=out/(name+'.wav')
   if meta.exists() and wav.exists():
    old=json.loads(meta.read_text())
    if old.get('text')==line['text'] and old.get('voice')==voice and old.get('temp')==temp and old.get('sha256')==hashlib.sha256(wav.read_bytes()).hexdigest():continue

   seed=int.from_bytes(hashlib.sha256((voice+'|'+line['text']+'|'+str(n)).encode()).digest()[:4],'big')
   np.random.seed(seed)
   # Full semantic utterance, no unnatural token-by-token speed tricks.
   y=np.asarray(v.infer(line['text'],voice=voice,temperature=temp),dtype=np.float32).reshape(-1)
   assert np.isfinite(y).all() and abs(y).max()>.005
   y=y/max(1,abs(y).max()/.94)
   sf.write(wav,y,48000)
   meta.write_text(json.dumps(dict(id=line['id'],text=line['text'],voice=voice,temp=temp,seed=seed,seconds=len(y)/48000,sha256=hashlib.sha256(wav.read_bytes()).hexdigest()),ensure_ascii=False,indent=2))
   print(name,round(len(y)/48000,2),flush=True)

import sys,json,os
from pathlib import Path
r=Path.cwd();sys.path.insert(0,str(r.parent.parent/'studio'))
from narrate import Vieneu
import soundfile as sf,numpy as np,time
v=Vieneu(mode='v3turbo',device='cpu',backend='onnx',precision='int8',threads=3)
lines=[l.split('|') for l in Path('story').read_text().strip().splitlines()]
Path('takes').mkdir(exist_ok=True)
for n,temp in enumerate([.58,.74,.87]):
 for id,p,t in lines:
  if not Path('takes/'+id+'-'+str(n)+'.wav').exists():
   voice='Hải Đăng' if id in ['c4','c5','c6','c8'] else 'Quang Sơn' if id in ['c7','c9','c10','c11'] else 'Thiện Minh'
   t0=time.time(); y=v.infer(t,voice=voice,temperature=temp)
   sf.write('takes/'+id+'-'+str(n)+'.wav',y,48000)
   print(id,n,round(len(y)/48000,2),round(time.time()-t0,2),voice,flush=True)

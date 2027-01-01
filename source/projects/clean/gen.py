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
   voice='Hải Đăng' if id in 'a9 a10 a11 b6 b7 b9 c14 c15 d16 e9'.split() else 'Thái Sơn' if id in 'a12 a13 b8 b10 b11 d17 d18'.split() else 'Mai Anh' if id in 'e7 e8 f5 f6 f7 f8 f9'.split() else 'Thiện Minh'
   t0=time.time(); y=v.infer(t,voice=voice,temperature=temp)
   sf.write('takes/'+id+'-'+str(n)+'.wav',y,48000)
   print(id,n,round(len(y)/48000,2),round(time.time()-t0,2),voice,flush=True)

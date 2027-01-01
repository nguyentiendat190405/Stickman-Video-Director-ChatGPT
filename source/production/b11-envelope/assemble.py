import json, pathlib, sys, shutil, math, wave, subprocess as sp
import numpy as np
P=pathlib.Path(__file__).resolve().parent
ROOT=P.parents[1]
rows=json.loads((P/'dialogue.json').read_text())
provisional='--provisional' in sys.argv
def read(p):return json.loads(p.read_text())
def save(p,x):p.write_text(json.dumps(x,ensure_ascii=False,indent=2))
groups={}
for role in 'NMH':
 chosen=json.loads((P/'voices-selected.json').read_text()).get(role,role) if (P/'voices-selected.json').exists() and not provisional else role
 d=P/chosen
 if provisional:
  for l in read(d/'story.json')['lines']:groups[l['id']]=d/'takes'/(l['id']+'-0-1.wav')
 else:
  picks=read(d/'direction.json')
  for l,p in zip(read(d/'story.json')['lines'],picks):
   groups[l['id']]=d/'takes'/(l['id']+'-'+p['take']+'.wav')
def getdur(f):
 with wave.open(str(f)) as w:return w.getnframes()/w.getframerate()
def lips(f):
 with wave.open(str(f)) as w:
  rate=w.getframerate(); pcm=np.frombuffer(w.readframes(w.getnframes()),dtype=np.int16).astype(float)/32768
 hop=rate//30; vals=[np.sqrt(np.mean(pcm[a:a+hop]**2)) for a in range(0,len(pcm),hop)]
 ref=max(.02,np.percentile(vals,90)); return [round(min(1.,float(v/ref)),2) for v in vals]
def breaks(s):
 if len(s)<=38:return [s]
 words=s.split();opts=list(range(2,len(words)-1))
 if not opts:return [s]
 i=min(opts,key=lambda i:abs(len(' '.join(words[:i]))-len(' '.join(words[i:]))) - (6 if words[i-1].endswith((',',':',';','.')) else 0))
 return [' '.join(words[:i]),' '.join(words[i:])]
out=P/('proof-timeline' if provisional else 'film')
out.mkdir(exist_ok=True)
# Story beats, longer pauses reserved for clues and physical action, never uniform silence.
extra={0:1.35,1:.55,3:1,4:.75,5:.35,6:.45,7:2.2,10:1.5,12:.45,13:.8,15:1.15,19:1.45,21:.45,25:1.0,29:.65,32:1.3,33:1.0,35:.55,36:1.35,37:.65,38:.35,39:.3,40:.65,41:2.4,42:1.05,43:.3,44:.85,47:1.15,49:.55,50:1.85,51:.45,52:.35,53:1.35,54:1.1,55:1.6,56:2.35,57:.6,60:.45,61:1.1,63:1.5,65:2.0}
g=[];offsets=[];offset=0
for sc in range(1,7):
 subset=[r for r in rows if r['scene']==sc]
 t=.32 if sc==1 else .12
 scene_dir=out/f'part{sc}';scene_dir.mkdir(exist_ok=True);(scene_dir/'voice').mkdir(exist_ok=True)
 cues=[]
 for i,r in enumerate(subset):
  f=groups[r['id']];dur=getdur(f);z=round(t+dur+.04,4)
  row={**r,'start':round(t,4),'end':z,'wideLines':breaks(r['text']),'lips':lips(f)}
  cues.append(row);g.append({**row,'start':round(t+offset,4),'end':round(z+offset,4)})
  if not provisional:shutil.copyfile(f,scene_dir/'voice'/f'{i:02d}.wav')
  t=z+r['pause']+extra.get(int(r['id'][1:]),0)
 limit=math.ceil(t*2)/2
 save(scene_dir/'request.json',dict(style='B11',ratio='16:9',seconds=limit,story=' '.join(r['text'] for r in subset)))
 save(scene_dir/'cues.json',cues);offsets.append((offset,limit));offset+=limit
# Events are attached to exact speech cue fractions; timer clicks sparse keep speech focused.
def qs(i,f):return g[i]['start']+(g[i]['end']-g[i]['start'])*f
events=[]
def fx(i,f,kind,pan,gain):events.append([round(qs(i,f),4),kind,pan,gain])
fx(0,.40,'ding',0,.18);fx(4,.4,'click',-.3,.32);fx(6,.3,'paper',-.25,.85);fx(6,.8,'paper',-.12,.4)
fx(9,.09,'click',.13,.85);fx(14,.47,'click',.38,.28)
fx(22,.42,'paper',.4,.5);fx(25,.5,'paper',.3,.5);fx(33,.04,'click',.1,.65)
fx(34,.46,'paper',-.22,.65);fx(36,.60,'paper',-.12,.22);fx(50,.8,'paper',-.1,.3)
fx(52,.30,'thud',.55,1.5);fx(52,.83,'paper',.3,.72);fx(53,.48,'paper',.15,1.9);fx(53,.65,'paper',0,1.1)
fx(54,.81,'paper',0,.6);fx(61,.22,'click',-.14,.45);fx(63,.85,'click',-.13,.7)
template=(P/'scene-template.cjs').read_text()
for sc,(o,limit) in enumerate(offsets,1):
 d=out/f'part{sc}';save(d/'effects.json',[[round(sec-o,4),k,p,a] for sec,k,p,a in events if o<=sec<o+limit])
 s=template.replace('__FULL_CUES__',json.dumps(g,ensure_ascii=False,separators=(',',':'))).replace('__OFFSET__',str(o))
 (d/'scene.cjs').write_text(s)
save(out/'timeline.json',dict(duration=offset,parts=offsets,cues=g,events=events))
print('duration',offset,'parts',offsets)

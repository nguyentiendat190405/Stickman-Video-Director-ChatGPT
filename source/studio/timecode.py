import json,sys,math,wave,shutil,subprocess
from pathlib import Path
root=Path(__file__).resolve().parents[1]
def save(f,x): f.write_text(json.dumps(x,ensure_ascii=False,indent=2))
def clock(d,style,ratio='9:16'):
 plan=json.loads((d/'direction.json').read_text())
 story=json.loads((d/'story.json').read_text())
 lines=story['lines']
 if len(lines)!=len(plan) or ' '.join(l['text'] for l in lines)!=(d/'script.txt').read_text().strip():raise ValueError('Script changed')
 out=d/'film';t=.28;cues=[];fx=[];clips=[]
 for i,(line,r) in enumerate(zip(lines,plan)):
  key=line['id']+'-'+r['take']
  if not key.replace('-','').isalnum():raise ValueError(key)
  f=d/'takes'/(key+'.wav');m=json.loads(f.with_suffix('.json').read_text())
  import hashlib
  if m['text']!=line['text'] or m['sha256']!=hashlib.sha256(f.read_bytes()).hexdigest() or m['voice']!=story['voices'][int(r['take'].split('-')[0])]:raise ValueError('Stale audio')
  with wave.open(str(f)) as a:dur=a.getnframes()/a.getframerate()
  z=round(t+dur+.04,4)
  if r['accent'].casefold() not in line['text'].casefold():raise ValueError('stress')
  c=dict(text=line['text'],start=t,end=z,accent=r['accent'],intent=r['intent'])
  if 'lines' in r:
   if ' '.join(r['lines'])!=line['text']:raise ValueError('break')
   c['lines']=r['lines']
  for off,kind,pan,gain in r.get('fx',[]):fx.append([round(t+off,4),kind,pan,gain])
  clips.append(f);cues.append(c);t=round(z+r['pause'],4)
 if style=='B6':return cues,clips,fx
 duration=math.ceil(t*2)/2
 subprocess.run(['node',str(root/'vendor/scripts/autopilot.mjs'),'simulate',str(out),'--script',str(d/'script.txt'),'--ratio',ratio,'--style',style,'--seconds',str(duration)],check=True)
 (out/'voice').mkdir()
 for i,f in enumerate(clips):shutil.copyfile(f,out/'voice'/f'{i:02}.wav')
 save(out/'cues.json',cues);save(out/'effects.json',fx)
 print(cues)
if __name__=='__main__':clock(Path(sys.argv[1]).resolve(),*sys.argv[2:])

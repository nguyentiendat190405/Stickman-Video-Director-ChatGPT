from timecode import *
import numpy as np
d=Path(sys.argv[1]);p=d/'film'
cues,files,fx=clock(d,'B6')
p.mkdir()
sec=math.ceil(cues[-1]['end']+json.loads((d/'direction.json').read_text())[-1]['pause'])
sr=48000;mix=np.zeros((sr*sec,2));caps=[]
for c,f in zip(cues,files):
 with wave.open(str(f)) as w:
  assert w.getframerate()==sr and w.getnchannels()==1 and w.getsampwidth()==2
  a=np.frombuffer(w.readframes(w.getnframes()),'<i2')/32768.
  a*=min(.84/max(abs(a)),.13/np.mean(a*a)**.5)
  k=round(c['start']*sr);mix[k:k+len(a)]=a[:,None]
 blocks=c.get('lines',[c['text']]);start=c['start']
 for part in blocks:
  end=start+(c['end']-c['start'])*len(part.split())/len(c['text'].split())
  caps.append(dict(text=part,start=start,end=end,y=.79));start=end
for at,name,pan,gain in fx:
 path=(root/'sfx'/(name+'.ogg')).resolve()
 if not path.is_relative_to(root/'sfx') or not 0<=at<sec or abs(pan)>1 or not 0<=gain<=.5:raise ValueError(name)
 y=np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',str(path),'-ar','48000','-ac','1','-f','f32le','-']),'<f4')
 k=round(at*sr);y=y[:len(mix)-k];mix[k:k+len(y)]+=y[:,None]*gain*np.sqrt([(1-pan)/2,(1+pan)/2])
with wave.open(str(p/'mix.wav'),'wb') as w:
 w.setnchannels(2);w.setframerate(sr);w.setsampwidth(2);w.writeframes((np.clip(mix,-.89,.89)*32767).astype('<i2').tobytes())
save(p/'captions.json',caps);save(p/'timing.json',dict(cues=cues,alignment='phrase'))
save(p/'project.json',dict(style='B6',renderer='b6-studio-62',ratio='9:16',width=1080,height=1920,duration=sec,story='story.txt',scene='shots.json',captions='captions.json',voice={'path':'mix.wav'},formats={'9:16':'shots.json'}))
shutil.copy(d/'script.txt',p/'story.txt')
import hashlib
def hashfile(f):return hashlib.sha256(f.read_bytes()).hexdigest()
save(p/'mix-lock.json',dict(audio=hashfile(p/'mix.wav'),takes=[hashfile(x) for x in files],direction=hashfile(d/'direction.json')))

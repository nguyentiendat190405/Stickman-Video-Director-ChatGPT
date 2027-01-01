from timecode import *
import numpy as np
d=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else root/'projects/B6'
p=d/'film';p.mkdir(exist_ok=False)
story=json.loads((d/'story.json').read_text())
save(d/'direction.json',[dict(take='0-0',accent=a,intent=i,pause=g) for a,i,g in zip(['ô','lại','áo mưa','sẵn','cười','bán'],['đề nghị','bất ngờ','nhận áo','nghi ngờ','ngừng','vỡ lẽ'],[1.15,.85,.55,.4,.27,.88])])
cues,files,_=clock(d,'B6')
sec=math.ceil(cues[-1]['end']+.95)
sr=48000;n=sr*sec;v=np.zeros(n);caps=[]
for c,f,split in zip(cues,files,[5,0,4,2,0,0]):
 with wave.open(str(f)) as w:
  assert w.getframerate()==sr and w.getnchannels()==1
  a=np.frombuffer(w.readframes(w.getnframes()),'<i2')/32768.
  a*=min(.86/max(abs(a)),.135/np.mean(a*a)**.5)
  k=round(c['start']*sr);v[k:k+len(a)]=a
 words=c['text'].split();i=c['start'];j=c['end']
 if split:
  z=i+(.70 if split==2 else (j-i)*split/len(words))
  caps.append(dict(text=' '.join(words[:split]),start=i,end=z,y=.79));i=z
 caps.append(dict(text=' '.join(words[split:]),start=i,end=j,y=.79))
b=json.loads((root/'boards/rain.json').read_text())
u=cues[1]['start']-.61;coat=cues[2]['end']+.12
old=[0,6.77,7.52,11.15,11.6,12.9,13.94,15]
new=[0,u,cues[1]['start'],coat,cues[3]['start'],cues[5]['start']-.12,cues[5]['start']+.66,sec]
def scale(t):return round(float(np.interp(t,old,new)),5)
def remap(x):
 if isinstance(x,dict):
  if 'keys' in x:
   for k in x['keys']:k[0]=scale(k[0])
  elif 'start' in x:x['start']=scale(x['start'])
  for key,y in x.items():
   if not key.startswith('rain'):remap(y)
 if isinstance(x,list):
  for y in x:remap(y)
remap(b)
save(p/'shots.json',b);save(p/'captions.json',caps);save(p/'words.json',caps)
save(p/'project.json',dict(style='B6',renderer='b6-studio-62',ratio='9:16',width=1080,height=1920,duration=sec,story='story.txt',scene='shots.json',captions='captions.json',voice={'path':'mix.wav'},formats={'9:16':'shots.json'}))
(p/'story.txt').write_text((d/'script.txt').read_text())
save(p/'timing.json',dict(cues=cues,contacts=[u,coat],alignment='phrase'))
print(sec,new)
audio=np.repeat(v[:,None],2,axis=1)
def add(y,t,gain=1,pan=0):
 i=int(t*sr);y=y[:n-i]
 audio[i:i+len(y),0]+=y*gain*np.sqrt((1-pan)/2)
 audio[i:i+len(y),1]+=y*gain*np.sqrt((1+pan)/2)
import subprocess
root=root/'sfx'
def sample(name,sec):
 y=np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',str(root/(name+'.ogg')),'-t',str(sec),'-ar','48000','-ac','1','-f','f32le','-']),'<f4')
 return y/max(.00001,np.mean(y*y)**.5)
t=np.arange(n)/sr
for name,pan in [('1',-.56),('2',.56)]:
 y=sample('ylmir-rain/'+name,sec)
 level=np.interp(t,[0,.42,.69,5.74,6.65,7.11,7.35,12.8,12.85,sec-.12,sec],[.002,.021,.009,.009,.019,.019,.008,.008,.006,.007,0])
 add(y*level,0,1,pan)
for tt,name,vol,pan in [(4.92,'cloth2',.021,-.3),(6.72,'cloth2',.021,.03),(7.91,'cloth1',.023,.4),(8.56,'metalClick',.014,.52),(10.23,'cloth4',.035,.16),(11.08,'cloth3',.024,-.23),(13.32,'cloth2',.011,.38)]:
 add(sample('kenney-rpg/'+name,.7),scale(tt),vol,pan)
audio=np.clip(audio,-.91,.91)
with wave.open(str(p/'mix.wav'),'wb') as f:
 f.setnchannels(2);f.setsampwidth(2);f.setframerate(sr);f.writeframes((audio*32767).astype('<i2').tobytes())
import hashlib
def hashfile(f):return hashlib.sha256(f.read_bytes()).hexdigest()
save(p/'mix-lock.json',dict(audio=hashfile(p/'mix.wav'),takes=[hashfile(x) for x in files],direction=hashfile(d/'direction.json')))

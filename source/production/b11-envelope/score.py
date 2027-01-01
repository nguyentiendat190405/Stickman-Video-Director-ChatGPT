"""Original scene-synchronous foley/ambience and minimal tonal score. No external music."""
import numpy as np, soundfile as sf,json,pathlib
from scipy.signal import butter,sosfilt
p=pathlib.Path(__file__).parent/'film';tl=json.loads((p/'timeline.json').read_text());c=tl['cues'];sr=48000;dur=tl['duration'];n=round(sr*dur);rng=np.random.default_rng(7321)
def T(i,f=0):return c[i]['start']+(c[i]['end']-c[i]['start'])*f
def at(start,y):
 a=max(0,round(start*sr));z=min(n,a+len(y));mix[a:z]+=y[:z-a]
mix=np.zeros((n,2),np.float32)
# Muted room air - not a constant music loop.
for start,stop,volume in [(T(5),T(33),.0028),(T(33),T(41,.8),.0035),(T(42),T(53,.38),.0028),(T(57),dur-.9,.002)]:
 length=round((stop-start)*sr);t=np.arange(length,dtype=np.float32)/sr
 air=sosfilt(butter(2,[75,360],fs=sr,btype='bandpass',output='sos'),rng.standard_normal(length)).astype(np.float32)
 air/=max(.001,np.std(air));hum=(np.sin(2*np.pi*50*t)+.25*np.sin(2*np.pi*100*t))*.001
 env=np.minimum(1,np.minimum(t,stop-start-t)*2).clip(0)
 y=(air*volume+hum)*env;at(start,np.stack([y,y*.91],1))
# Discrete clock clicks. Quieter under narration, louder in the actual pauses.
def tick(t,amp,heavy=False):
 x=np.arange(int(.085*sr))/sr
 a=(.7*np.sin(2*np.pi*(920 if heavy else 1320)*x)+.22*np.sin(2*np.pi*2390*x)+.15*rng.normal(size=len(x)))*np.exp(-x*72)*np.minimum(1,x*1600)
 y=a*amp
 at(t,np.stack([y*.87,y],1))
def spoken(t):return any(x['start']<=t<=x['end'] for x in c)
for begin,end,delta,gain in [(T(9,.09),T(19,1),.95,.009),(T(29),T(33),.78,.011),(T(33),T(41,1)+1.1,.72,.015),(T(42),T(50,1),.64,.017)]:
 for j,t in enumerate(np.arange(begin+.5,end,delta)):
  tick(t,gain*(.55 if spoken(t) else 1.1),j%2==0)
# Original low-frequency suspense pulse, gradually accelerating and cut at the question.
for begin,end,interval,amp in [(T(26),T(33),1.5,.008),(T(33),T(41,.02),1.15,.012),(T(45),T(51,.4),.87,.012)]:
 for t in np.arange(begin,end,interval):
  x=np.arange(int(.55*sr))/sr
  y=(np.sin(2*np.pi*51*x)+.18*np.sin(2*np.pi*102*x))*np.exp(-x*7)*np.minimum(1,x*50)*amp
  at(t,np.stack([y,y],1))
# Cloth/metal chair and paper rip: additional dry close sounds at the critical action.
def foley(start,length,lo,hi,amp,center=0):
 x=np.arange(int(length*sr))/sr
 y=sosfilt(butter(2,[lo,hi],fs=sr,btype='bandpass',output='sos'),rng.normal(size=len(x)))
 y=y/max(.001,np.max(abs(y)))*np.sin(np.pi*x/length)**.45*amp
 at(start,np.stack([y*np.sqrt(1-center),y*np.sqrt(1+center)],1))
foley(T(52,.28),.54,140,2200,.07,.38)
foley(T(53,.47),.28,750,6500,.09,.16)
foley(T(54,.73),.24,360,4100,.055,0)
# Sparse ORIGINAL piano-like struck tones; no recognizable theme.
def note(start,f,amp,length=3.7):
 x=np.arange(round(length*sr))/sr
 y=sum(np.sin(2*np.pi*f*h*x + h*.3)*np.exp(-x*(1.4+.5*h))/h**1.35 for h in [1,2,3,4,6])
 y*=amp*np.minimum(1,x*190)*np.minimum(1,(length-x)*5)
 at(start,np.stack([y,y*.9],1))
note(T(56,.87)+.65,65.406,.018,3.2)
note(T(63,.78),82.407,.013,3.5);note(T(65,.72),48.999,.018,3.0)
mix[:960]*=np.linspace(0,1,960)[:,None];mix[-6000:]*=np.linspace(1,0,6000)[:,None]
sf.write(p/'original-ambience.wav',mix,sr,subtype='PCM_16')
print('Original foley & score',dur,float(np.max(np.abs(mix))))

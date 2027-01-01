import numpy as np, soundfile as sf,runpy,json,glob,math,os
from pathlib import Path
from scipy.signal import resample_poly,butter,sosfilt,chirp
foley=runpy.run_path('../../vendor/scripts/b-finish.py')['foley']
rng=np.random.default_rng(1932);R=48000
C=json.load(open('cues.json'));c={x['id']:x for x in C};A=lambda k:c[k]['start'];Z=lambda k:c[k]['end'];N=round(C[-1]['next']*R)
root=Path('../../production/audio')
def read(f):
 x,s=sf.read(str(f),dtype='float32');return x if s==R else resample_poly(x,R//math.gcd(s,R),s//math.gcd(s,R),axis=0)
out=np.zeros((N,2),'f');activity=np.zeros(N,'f')
def add(beg,x,level=None,pan=0,fade=.004):
 i=round(beg*R);x=x[:N-i].copy()
 if len(x)<2:return
 if x.ndim==1:x=x[:,None]
 if level:x*=level/max(.002,np.mean(x*x)**.5)
 l=min(round(fade*R),len(x)//2)
 if l:x[:l]*=np.linspace(0,1,l)[:,None];x[-l:]*=np.linspace(1,0,l)[:,None]
 out[i:i+len(x)]+=x*np.sqrt([1-pan,1+pan])
for j,o in enumerate(C):
 v=read('voice/%02d.wav'%j)
 add(o['start'],v)
 i=round(o['start']*R);activity[i:i+len(v)]=1
activity=np.interp(np.arange(N),np.arange(0,N,480),sosfilt(butter(2,3.8,fs=100,output='sos'),activity[::480]))
score=read(glob.glob('../../production/music-105*.wav')[0])
def music(start,end,off,vol=.024,fade=.18):
 i,j=round(start*R),round(end*R);x=score[round(off*R):round(off*R)+j-i].copy();x*=vol/np.mean(x*x)**.5
 x*=np.clip(1.35-.53*activity[i:i+len(x)],.7,1.34)[:,None]
 add(start,x,fade=fade)
music(0,Z('a4'),0,.031,.024)
music(A('b1'),A('b10')+.84,18.1,.026,.34)
music(A('b11'),A('c3'),44,.02)
music(A('c4'),A('c7'),26,.014)
music(A('c9'),A('c12'),40,.017)
music(A('c12'),A('d1'),3.4,.024,.19)
music(A('d1'),A('d4'),51,.023)
music(A('d5'),A('d8')+1.25,75,.028)
music(A('d9'),Z('d14'),47,.022,.085)
music(A('e1'),A('e3'),21,.024)
music(A('e3'),A('e10')-.27,71,.032,.23)
music(A('e12'),Z('e13'),31,.022)
music(A('f1'),A('f4'),6.3,.021)
music(A('f5'),A('f10'),33,.021)
music(A('f10'),A('f12'),45,.016)
music(A('f13'),A('f17')-.17,89,.028)
def fx(t,k,level=.041,pan=0):
 add(t,foley(k,rng),level,pan)
def sample(t,f,level,pan=0,off=0,dur=4,rate=1):
 x=read(root/f)[round(off*R):round((off+dur)*R)]
 if rate!=1:x=resample_poly(x,100,round(rate*100),axis=0)
 add(t,x,level,pan,.004)
def rpg(t,f,vol=.036,pan=0,**args):sample(t,'kenney-rpg/'+f+'.ogg',vol,pan,**args)
def imp(t,f,vol=.03,pan=0,j=0,**args):sample(t,'kenney-impact/'+f+'_00'+str(j)+'.ogg',vol,pan,**args)
def feet(t,d,rate=8,vol=.026):
 for a in np.arange(0,d,1/rate):
  imp(t+a,'footstep_grass',vol*rng.uniform(.61,1.1),rng.uniform(-.78,.78),int(rng.integers(5)),dur=.21,rate=rng.uniform(.88,1.4))
def film(t,d):
 for j in range(round(d*18)):fx(t+j/18,'click',.013 if j%3 else .021,.28)
def crash(t,vol):
 fx(t,'thud',vol);imp(t,'impactWood_heavy',vol*.69,j=2)
 for j in range(9):imp(t+.024*j+rng.uniform(.0,.047),'impactPlank_medium',vol*.32,pan=rng.uniform(-.69,.69),j=j%5,rate=.66+.18*(j%4))
 rpg(t+.16,'creak2',vol*.6,rate=.78)
def wind(t,d):
 y=sosfilt(butter(2,[160,840],fs=R,btype='bandpass',output='sos'),rng.standard_normal(round(d*R)))
 add(t,y,.006,fade=.21)
for t in np.arange(1,6.28,.35):imp(t,'footstep_grass',.027,j=int(4*t)%5)
imp(6.82,'impactMetal_heavy',.046,0,2);fx(6.82,'thud',.061)
film(A('a4'),2);wind(A('a5'),4);feet(A('a7')+.22,2.1,15)
for k in ['b1','b6','c2','d8','e1','e12','f2','f4','f7','f13']:fx(A(k),'paper',.033)
for j in range(5):fx(A('b1')+.19*j,'paper',.017)
rpg(A('b2'),'cloth1');imp(A('b4')+.4,'impactWood_medium');fx(A('b5')+.23,'pop',.027)
feet(A('b6'),3.3,14,.015);rpg(A('b7')+.43,'cloth2',.018);fx(A('b8')+.3,'splash',.025)
feet(A('b9'),4.2,19,.022);crash(A('b10')+1.31,.072);imp(A('b10')+2.29,'impactMetal_medium',.049,.34,1)
for j in range(6):fx(A('b11')+.53*j,'step',.023)
rpg(A('c1'),'doorOpen_1',.039,-.4);rpg(A('c1')+1.8,'doorClose_2',.04,-.4);imp(A('c2')+.91,'impactWood_medium',.043)
imp(A('c6')+1.29,'impactWood_medium',.05,-.23);fx(A('c9')+.32,'ding',.049,.42)
film(A('c12'),2.35);feet(A('c13'),4.63,7)
rpg(A('d1')+.2,'metalLatch');rpg(A('d3')+1.63,'metalClick',.05)
sfx=read(glob.glob('../../production/music-19*.wav')[0])
def sliceFX(t,x,y,vol,pan=0):add(t,sfx[round(x*R):round(y*R)],vol,pan)
for k,j in [('d4',.21),('d15',.42),('e5',.31),('e6',.34)]:
 sliceFX(A(k)+j,1.18,2.14,.093 if k=='d15' else .057,-.22)
 if k.startswith('e'):sliceFX(A(k)+1.24,1.2,1.48,.045,-.26)
feet(A('d4')+.44,7.9,17,.019);feet(A('d9'),1.55,6)
wind(A('d10'),8.8);rpg(A('d12')+.4,'metalLatch',.032)
for j,q in enumerate([.94,1.42,1.91]):sliceFX(A('d17')+q,[4.1,4.65,5.2][j],[4.44,4.96,5.61][j],.057,-.12)
for q in [2.94,3.32,3.7]:imp(A('d17')+q,'impactMetal_medium',.05,-.1,1,rate=.91)
feet(A('d19'),1.55,19,.032);film(A('d20')+.37,3.77)
fx(A('e1')+1.34,'whoosh',.031);rpg(A('e2')+.15,'creak1');imp(A('e2')+1.76,'impactMetal_heavy',.045)
sample(A('e2')+1.62,'looneybits-engine-start/generic_car_startengine.wav',.046)
a=A('e3');dt=A('e10')+.83-a;z=np.arange(round(dt*R))/R
phi=np.cumsum((48+8*np.sin(3*z)+3*np.sin(12*z)+6*z/dt)*2*np.pi/R)
add(a,sum(np.sin(j*phi)/j**.72 for j in range(1,13))*(.86+.13*np.sin(z*42)),.026,pan=-.2)
sample(a+2,'yaroslav-car-pass/car1.wav',.022)
for x in np.arange(1,dt-.4,.76):
 rpg(a+x,'creak1',.014,-.33,rate=rng.uniform(.7,1.24));imp(a+x,'impactWood_heavy',.023)
feet(A('e7'),2.9,12,.021)
fx(A('e9')+.58,'whoosh',.041)
t=A('e10')+.83;z=np.arange(R)/R
add(t-1,chirp(z,1430,1,517)*np.sin(z*np.pi)**.4*(1+.51*np.sin(210*z)),.029)
crash(t,.116);sliceFX(t,5.96,7.59,.058);fx(t+.14,'whoosh',.042);fx(t+1.07,'thud',.092,.56)
for j in range(7):fx(A('e12')+j*.22,'click',.02)
rpg(A('e14')+.36,'creak3',.035);rpg(A('f1')+.29,'bookFlip1');rpg(A('f2')+.14,'bookFlip2')
sample(A('f3')+.69,'supergeek-laughter/ogalaughter_2.ogg',.036,off=.7,dur=1.95)
feet(A('f5'),2,8)
for k in ['f7','f8','f15']:
 for j in range(9):fx(A(k)+j*.124,'click',.019,.16)
fx(A('f9')+.54,'bell',.032);rpg(A('f10')+.23,'bookFlip2')
imp(A('f12')+.73,'impactWood_heavy',.065);fx(A('f12')+.73,'thud',.069)
rpg(A('f13')+.45,'handleCoins',.03)
for j in range(9):fx(A('f13')+.37+.46*j,'coin',.015)
t=Z('f18')+.07
for j in range(3):
 fx(t+.286*j,'coin',.108/(1+3*j));fx(t+.286*j,'click',.06/(1+3*j))
z=np.arange(R)/R;add(t,np.sin(2*np.pi*2648*z)*np.exp(-6.5*z),.028)
sf.write('mix.wav',np.tanh(out*.95),R,subtype='PCM_24')
print(N/R,out.max(),flush=True)

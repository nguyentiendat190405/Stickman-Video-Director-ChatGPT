import numpy as np, soundfile as sf,runpy,json,glob,math,os
from pathlib import Path
from scipy.signal import resample_poly,butter,sosfilt,chirp
foley=runpy.run_path('../../vendor/scripts/b-finish.py')['foley']
rng=np.random.default_rng(6262);R=48000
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
score=read(glob.glob('../../production/music-148*.wav')[0])
def music(start,end,off,vol=.024,fade=.18):
 i,j=round(start*R),round(end*R);x=score[round(off*R):round(off*R)+j-i].copy();x*=vol/np.mean(x*x)**.5
 x*=np.clip(1.35-.53*activity[i:i+len(x)],.7,1.34)[:,None]
 add(start,x,fade=fade)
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
from beats import catches
music(0,E0:=Z('a7')-.21,0,.025)
music(A('a9'),A('b1'),43,.018)
music(A('b1'),A('b14'),18,.027)
music(A('b15'),A('c6')+.34,56,.024)
music(A('c7'),A('c14'),77,.023)
music(A('c14'),Z('d5'),27,.023)
music(A('d7'),A('d9'),82,.027)
music(A('d12'),A('e1'),93,.026)
music(A('e4'),A('e7'),56,.016)
music(A('e7'),A('e10'),7,.014)
music(A('e10'),Z('e12')+.18,111,.018)
music(A('f2'),A('f5'),62,.019)
music(A('f5'),A('f9'),115,.017)
music(Z('f9')+.2,N/R,148-(N/R-Z('f9')-.2),.028)
def slide(t,d,a,b,v=.03):
 z=np.arange(round(d*R))/R
 add(t,chirp(z,a,d,b)*np.sin(np.pi*z/d)**.71,v)
def clink(t,j):
 z=np.arange(22080)/R;y=(np.sin(z*6.283*(1010+j*125))+np.sin(z*6.283*(2468+j*86))*.52)*np.exp(-14*z)
 add(t,y,.022,.23);fx(t,'click',.031,.23)
def roll(t,d):
 for i in range(12):imp(t+d*(i/12)**.79,'impactMetal_medium',.019*(1-.052*i),-.58+i*.11,j=i%4,dur=.113,rate=1.54-i*.062)
fx(A('a2')+.26,'pop',.028);rpg(A('a3')+.36,'cloth2')
clink(A('a4')+.63,0)
fx(E0,'ding',.073,-.27)
for j in range(2):slide(E0-.48+.21*j,.162,112,94,.043)
slide(Z('a8')+.21,.31,800,153);fx(Z('a8')+.52,'thud',.09);fx(A('a9')-.35,'whoosh')
fx(A('a11')+.38,'pop');rpg(A('b1')+.19,'cloth1');fx(A('b3')-.22,'paper')
for i in range(5):fx(A('b4')+i*.31,'click',.021)
fx(A('b5')+.33,'pop');fx(A('b9')+.12,'thud',.046)
fx(A('b12')+.57,'whoosh');imp(A('b12')+.71,'impactWood_medium',.072,rate=1.42);fx(A('b12')+.71,'pop',.06)
feet(A('b12')+.99,1.1,12,.032);rpg(A('b15')+.58,'creak2')
for i in range(9):rpg(A('c1')+.48*i,'cloth'+str(i%2+1),.03,rate=1+i*.06)
fx(A('c3')+.5,'ding');feet(A('c4'),2.1,5)
rpg(Z('c5')-.17,'doorClose_2');rpg(A('c6')+.31,'doorOpen_1');slide(A('c6')+.36,.33,212,710)
rpg(Z('c7')-.29,'doorClose_2');fx(Z('c8')-.49,'whoosh');fx(Z('c8')-.27,'thud',.088);rpg(Z('c8')-.26,'cloth2',.057)
rpg(A('c10')+.2,'creak1');fx(A('c12')+.08,'ding')
for a in [A('c13'),Z('c13')-.81,A('e11')+.53,A('e12')+.29]:
 fx(a,'paper');rpg(a+.09,'cloth2',.038,rate=1.54)
clink(A('d1')+.51,2)
for k in ['d3','d4','d5']:fx(A(k)+.61,'step')
slide(Z('d6')-.12,.53,363,1122,.043);fx(Z('d6')+.21,'whoosh')
for i,q in enumerate(catches(A,Z)):clink(q,i)
roll(A('d13')+.1,2.18)
for i in range(3):
 x=sosfilt(butter(2,[3100,10100],fs=R,btype='bandpass',output='sos'),rng.standard_normal(20500))
 add(A('d15')+.46+i*.65,x,.023,fade=.059)
for i in range(5):imp(A('e1')+.24+.43*i,'impactWood_medium',.021+.006*i,-.64,j=1,rate=.71)
for i in range(3):imp(Z('e2')+.13+i*.39,'impactWood_heavy',.074,-.62,j=2,rate=1.14)
fx(A('e4')+.04,'whoosh');rpg(A('e4')+.52,'bookFlip2');rpg(A('e6')+.12,'doorOpen_1');rpg(Z('e12')-.23,'creak2')
fx(A('e13')+.43,'whoosh');rpg(A('e13')+.46,'doorOpen_1')
for i in range(17):rpg(A('e13')+.69+i*.109,'cloth'+str(i%2+1),.023,rate=.79+.18*(i%4))
fx(A('e14')+.19,'thud',.071);roll(A('e15'),Z('e16')-A('e15')-.22);imp(Z('e16')-.12,'impactMetal_medium',.021,-.31,rate=1.64)
rpg(A('f2')+.47,'cloth1');fx(Z('f2')-.09,'pop',.037)
imp(Z('f4')+.12,'impactWood_medium',.033);rpg(Z('f9')+.22,'bookFlip2');fx(Z('f9')+.89,'ding',.04)
sf.write('mix.wav',np.tanh(out*.95),R,subtype='PCM_24')

import os,sys,time,json,math,subprocess as sp
from pathlib import Path
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[1]
STUDIO=ROOT/'vendor/assets/b6/studio'
sys.path[:0]=[str(STUDIO),str(ROOT/'vendor/scripts/b6_author')]
os.chdir(STUDIO)
import studio as st
from stage import Stage
from PIL import Image
class Film:
 def __init__(self,W,scene):self.width=W;self.height=W*9//16;self.scene=scene;self.tracks={}
 def frame(self,lib,t):
  s=Stage('sky',1);self.scene(s,t)
  self.shots=s.shots
  return st.Plan.frame(self,lib,t)
def test(s,t):
 s.box([0,0,-.05],[16,15,.1],'D38B4C','wood');s.box([0,1.5,2],[16,.12,5],'FFD78D','paper')
 for i,r in enumerate(st.CAST):s.actor(r,[(i-2)*1.42,0,0],'smile',lean=.1*math.sin(t))
 s.shot(0,'cast',[0,0,1.1],7.3,9,0,.09)
if __name__=='__main__':
 w=int(sys.argv[1]);p=Film(w,test);scr=st.Screen('rock',w,1,p)
 for i in range(16):
  t=time.time();im=Image.frombytes('RGBA',(w,p.height),bytes(scr.render(i/20)));print(i,time.time()-t,scr.count,flush=True)
  if i==0:im.save(HERE/'cast.png')

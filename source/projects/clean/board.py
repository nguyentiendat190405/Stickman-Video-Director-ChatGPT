from lens import *
from math import sin,cos,pi,sqrt
C=json.loads((HERE/'cues.json').read_text());Q={c['id']:c for c in C}
A=lambda k:Q[k]['start']
E=lambda k:Q[k]['end']
cl=lambda x:max(0,min(1,x))
def sm(x):x=cl(x);return x*x*(3-2*x)
def mix(a,b,h):return a+(b-a)*h
white='FFF3D7';dark='33243C';wood='A65535';oak='EB974D';teal='1C9C99';gold='FFBB22';red='F34235';navy='2B4A72'
pal=[teal,'E44F50','7A68A8',gold,'F1854A','387AB4','FFE7B7','78B653']
def scene(s,t):
 global B,R,O,L,T,P,U,K,H,J,D,k,n,u,z,amp,cam
 B=s.box;R=s.rod;O=s.ball;L=s.stroke;T=t
 c=next((v for v in C if v['next']>t),C[-1]);k=c['id'];n=int(k[1:]);u=cl((t-A(k))/(c['next']-A(k)));z=t-A(k)
 amp=c['amp'][min(max(0,round(z*30)),len(c['amp'])-1)] if 0<=z<E(k)-A(k) else 0
 P=lambda a,b:sm((t-a)/(b-a));U=lambda a,b:P(A(a),A(b));K=lambda a,b:sm((u-a)/(b-a))
 H=lambda a,b:sin(pi*K(a,b));J=lambda a,b:sin(pi*P(a,b));D=lambda a,b:sin(pi*cl((t-a)/b))
 def shot(x,h,w,y=0,az=0,el=.095,roll=0):
  for item in s.items:
   if item.get("material")=="glass":
    item["material"]="cel"
    for name in ["at","via","end"]:
     if name in item:
      v=item[name];v[0]+=.48*sin(az)+.043*(x-v[0]);v[2]+=.37*sin(el)+.043*(h-v[2])
  s.shot(0,k,[x,y,h],w,8.7,az,el,blur=.002,light=1.18,roll=roll,shadow=11)
 cam=shot
 room()
 globals()['act_'+k[0]](s)
def kid(s,r,x,y=0,h=0,f='smile',ln=0,b=0,l=None,a=None,eye=0,g=-.1,walk=0,tilt=0,size=1):
 speaking=k in dict(edd='a9 a10 a11 b6 b7 b9 c14 c15 d16 e9',kit='a12 a13 b8 b10 b11 d17 d18',ivy='e7 e8 f5 f6 f7 f8 f9')[r].split()
 i={'edd':0,'kit':1.7,'ivy':2.8}[r];q=T*5+i
 if speaking:
  ln+=.045*sin(2*q);tilt+=.052*sin(q)
  if amp>.052:f='gasp' if f in ('caught','strain','doubt','teeth','gasp') else 'laugh'
  elif amp>.022:f='grin'
 ln+=.021*sin(q*.65);blink=cl(1-abs((T+i)%3.86-2.65)*11)
 if r=="kit":eye*=.38
 s.actor(r,[x,y,h],f,lean=ln,tilt=tilt+.026*sin(q*.7),bend=b,stride=.03+.24*walk*sin(T*14),phase=walk*cos(T*14),size=size,look=min(1,max(-1,eye+.06*sin(2*q))),gaze=g,blink=blink,left=l or [x-.36+ln*.52-.21*walk*sin(14*T),y-.1,h+.68-b+.05*sin(q)],right=a or [x+.36+ln*.52+.21*walk*sin(14*T),y-.1,h+.68-b-.04*sin(q)])
 if r=='kit':
  cx=x+size*(.136*ln+.608*sin(ln)+.3*sin(.81*ln));cz=h+size*(.696-b+.009*sin(4.67*T+x)+.012*abs(walk*cos(T*14))+.608*cos(ln)+.288*cos(.81*ln)+.026+.016*g)
  dy=y-.481*size;rot=-ln*.59+tilt+.026*sin(q*.7)
  def pt(dx,dz):dx+=.175*(eye+.06*sin(2*q));return [cx+size*(dx*cos(rot)-dz*sin(rot)),dy,cz+size*(dx*sin(rot)+dz*cos(rot))]
  for side in [-1,1]:
   mid=.12*side
   for a0 in range(4):
    ang=pi/2*a0
    def on(v,r):return pt(mid+r*cos(v),r*sin(v))
    s.bow(on(ang,.112),on(ang+pi/4,.155),on(ang+pi/2,.112),.007,dark,material="glass")
  L(pt(-.019,.008),pt(.019,.008),.008,dark,material="glass")
def room():
 B([0,3.8,3],[26,.1,7],'FFDEA2','paper')
 B([0,3.71,.54],[25,.12,1.08],'83C4B1','wood');B([0,3.62,1.1],[25,.18,.07],white)
 B([0,3.64,.09],[25,.2,.18],wood)
 for i in range(17):B([0,3.5-.53*i,-.054],[24,.528,.1],['E29A55','F0AD60','ECA05B'][i%3],'wood')
 for i in [-.86,4.9,-5.3]:
  B([i,3.6,2.35],[2.3,.14,2.12],wood);B([i,3.5,2.35],[2.13,.08,1.96],'8BE5FF','glow')
  for j in range(6):O([i-.78+j*.32,3.44,1.62+.13*sin(j*2+T*.5)],[.26,.05,.12+.14*abs(sin(j+T*.22))],white)
  B([i,3.39,2.37],[.062,.08,1.94],white);B([i,3.39,2.37],[2.14,.08,.057],white);B([i,3.34,1.33],[2.46,.5,.11],oak,'wood')
  for j in [-1,1]:
   for l in range(3):O([i+j*(1.1-.095*l),3.26,2.49],[.11,.12,1.19-.11*l],'FF8845' if l%2 else 'FFAC4E','thread')
 for x in [-3,2.7]:
  B([x,3.36,2.08],[1.15,.38,.08],wood,'wood')
  for i in range(5):
   h=.32+.14*cos(i*3);B([x-.4+i*.14,3.33,2.12+h/2],[.129,.21,h],pal[i],'paper')
  plant(x+.37,3.27,2.12)
 O([-.12,.04,.008],[2.73,1.48,.014],'F6DCA0','thread');O([-.12,.04,.018],[2.58,1.34,.013],'ED7B53','thread')
 O([-.12,.04,.031],[2.42,1.23,.01],'F5B968','thread')
def plant(x,y,h):
 R([x,y,h],[x,y,h+.18],.11,white,r2=.148)
 for i in [-1,0,1]:
  O([x+i*.095,y,h+.24],[.082,.09,.16-.04*abs(i)],['528F3B','84BA3C','3DAC59'][i])
def bed():
 for i in [-1,1]:
  for j in [-1,1]:B([2.55+i*1.15,1.42+j*.49,.23],[.135,.15,.46],wood,'wood')
 B([2.55,1.42,.46],[2.59,1.28,.16],wood,'wood');B([2.55,1.42,.615],[2.55,1.25,.18],white)
 B([2.08,1.42,.706],[1.66,1.33,.1],teal,'thread');B([2.08,.786,.58],[1.66,.08,.26],teal,'thread')
 for i in range(4):B([1.42+i*.39,.738,.58],[.045,.02,.25],white)
 O([3.37,1.42,.781],[.4,.43,.11],white)
def chair(x,y):
 for j in [-1,1]:
  for i in [-1,1]:B([x+i*.31,y+j*.28,.35 if j<0 else .73],[.075,.073,.7 if j<0 else 1.46],wood,'wood')
 B([x,y,.71],[.82,.75,.1],oak,'wood');B([x,y+.28,1.29],[.72,.12,.25],oak,'wood')
def cloth(x,y,h,j,sz=1,theta=0):
 c=pal[j%8]
 O([x,y,h],[.4*sz,.23*sz,.136*sz],c,'thread')
 B([x,y-.13*sz,h],[.61*sz,.25*sz,.183*sz],c,'thread',tilt=theta+.13*sin(j*3.5))
 for i in [-1,1]:B([x+i*.303*sz,y-.155*sz,h-.057*sz],[.156*sz,.15*sz,.26*sz],c,'thread',tilt=-i*.56+theta)
def pile(x,y,h,num,w=1):
 for j in range(num):cloth(x+.115*w*sin(j*2),y-.044*cos(j),h+j*.139*w,j,w*(1+.14*cos(j)))
def can(x,y,h=.108,rot=0):
 R([x,y-.153,h],[x,y+.153,h],.098,red);R([x,y-.16,h],[x,y-.154,h],.091,'E6F1F6','steel');O([x+.05*sin(rot),y-.165,h+.05*cos(rot)],.022,dark)
def bowl(x,y,h,j,tilt=0):
 a=sin(tilt);b=cos(tilt)
 def pt(v):return [x+a*v,y,h+b*v]
 R(pt(0),pt(.165),.124,white,r2=.274);R(pt(.128),pt(.171),.249,red if j%2 else teal,r2=.279);R(pt(.17),pt(.19),.28,white);R(pt(.19),pt(.192),.243,'CB7B46' if j==5 else 'EAB77D')
def stack(x,y,h):
 for i in range(6):bowl(x+.025*i,y,h+i*.118,i)
def phone(x,y,h,on=False,tilt=0):
 B([x,y,h],[.236,.07,.411],dark,tilt=tilt);B([x,y-.042,h],[.195,.02,.342],'72F2FF' if on else navy,'glow' if on else 'cel',tilt=tilt)
 if on:
  O([x,y-.065,h+.06],.059,gold)
  for i in range(2):B([x,y-.064,h-.055-i*.046],[.146-i*.04,.012,.021],white)
def act_a(s):
 bed();chair(-2.05,1);pile(-2.03,.87,.86,8,1.27);stack(1.73,-.37,.07)
 for i in range(6):can(-2.64+.81*i,-.67+.42*cos(i*4.6),.11,i)
 for i in range(3):cloth(-2.3+.32*i,-.1+.11*i,.19+i*.086,i+3)
 jump=P(A('a9')-.49,A('a9'));pop=D(A('a9')-.43,.61)
 drop=P(E('a8')+.22,E('a8')+.53);bang=D(E('a8')+.52,.43)
 buzz=J(E('a7')-.2,A('a8')+.23)
 x=-.75;h=1.28+.036*sin(T*3)+buzz*.038*sin(T*70)-.22*drop-.26*jump
 px=x-.12+.43*(1-drop)+.47*jump;py=-.64-.1*drop
 if n<=11:phone(px,py,h,T>E('a7')-.2,.08*sin(T*4)+.3*drop)
 kid(s,'edd',x,-.13,.31*pop,'strain' if bang>.05 else 'caught' if n>=8 else 'dry',-.16+.25*jump,.43*(1-jump)+.14*bang,l=[x-.47,-.34,.5+.95*jump+.14*sin(T*7)],a=[px,py+.028,h-.11],eye=.8,g=-.43+.53*jump)
 kj=P(A('a11')+.27,A('a11')+.63);y=.75
 if n<12:phone(.41,-.43,.91-kj*.67,False,-.16-.65*kj)
 kid(s,'kit',y,0,.17*D(A('a11')+.34,.54),'flat' if n<9 else 'doubt' if n<11 else 'gasp' if n==12 else 'teeth',.18-.33*kj,.46*(1-kj),l=[.46,-.38,.83+.48*kj+.056*sin(T*7)],a=[1.17,-.15,.34+.89*kj+.18*sin(T*6)*kj],eye=-.92,g=-.5+.6*kj)
 if n==1:cam(-.14,1.17,7.83-.91*u,.34,-.12+.13*u,.23)
 elif n<=3:cam(-1.97,1.48,3.8-.77*U('a2','a4'),1,.18-.2*u,.11)
 elif n<=5:cam(1.79,.64,2.84-.53*U('a4','a6'),-.44,.13,.21)
 elif n==6:cam(0,1.01,5.91-.26*u,0,.11,.24)
 elif n<=8:cam(-.67,1.22-.105*bang,2.45-.43*U('a7','a9')+.21*bang,-.3,-.045,.09,.034*bang)
 elif n==9:cam(0,1.34,4.14-.17*u)
 elif n<=11:cam(-.58,1.48,2.82-.45*U('a10','a12'),-.04,.12,.06)
 else:cam(.62,1.53,2.58+.47*u,0,-.08,.063,.036*sin(u*pi))
def kfast(t):return any(A(a)-.5<t<Q[b]['next'] for a,b in [('a7','a9'),('b11','b13'),('e11','e15'),('f2','f3'),('f9','f9')])
def cupboard(x,y,op=0,tape1=0,tape2=0,filled=0):
 B([x,y+.32,1.24],[1.57,.11,2.48],'673342','wood')
 for d in [-1,1]:
  B([x+.75*d,y,1.24],[.11,.82,2.48],wood,'wood')
  B([x,y,1.24+d*1.195],[1.75,.96,.14],oak,'wood')
 if filled and op>.02:
  pile(x,y,.25,round(14*filled),1.12)
 for d in [-1,1]:
  a=-d*op*1.47
  def door(X,Y,h,w,l,v,c):
   B([x+d*.73+X*cos(a)-Y*sin(a),y-.48+X*sin(a)+Y*cos(a),h],[w,l,v],c,'wood',yaw=a)
  door(-d*.36,0,1.26,.708,.095,2.2,oak)
  door(-d*.36,-.06,1.26,.578,.052,2.043,wood)
  door(-d*.36,-.1,1.26,.515,.046,1.945,'D67D3A')
  door(-d*.6,-.15,1.22,.068,.078,.265,gold)
 for d,tape in [(-1,tape1),(1,tape2)]:
  if tape>.005:
   B([x+d*.62*(1-tape),y-.71-.023*d,1.3-.68*(1-tape)],[.133,.029,1.84*tape],'FFF2A7','paper',tilt=-d*.741)
def act_b(s):
 if n>=14:
  cupboard(0,0);cam(0,1.28,5.85-1.63*P(A('b14'),A('c1')),0,-.17+.2*U('b14','c1'),.05 if n==14 else -.07);return
 bed();pile(-2.55,.41,.19,10,1.16);stack(2.29,.12,.03)
 h=P(A('b3')-.51,A('b3')+.36)-P(A('b12')-.5,A('b12'));lift=D(A('b3')-.33,.65);jump=D(A('b1'),.83)
 if h>.01:
  Z=1.21-2*(1-h)+.13*lift
  B([0,.03,Z],[1.86,.08,1.45],wood);B([0,-.032,Z],[1.72,.05,1.34],white,'paper')
  for j in range(5):
   if T<A('b4')+j*.31:continue
   p=[(-.69,-.48),(-.69,.51),(.7,.51),(.7,-.48),(-.69,-.48),(-.69,-.24)]
   L([p[j][0],-.083,Z+p[j][1]],[p[j+1][0],-.083,Z+p[j+1][1]],.016,navy)
  if n>=5:
   for j in range(3):
    B([-.37,-.09,Z-.174+.119*j],[.426-.075*j,.025,.1],pal[j],tilt=.13*sin(j))
    if n>5 or u>.48:B([.35,-.09,Z-.187+j*.133],[.366,.035,.117],teal)
   L([0,-.11,Z-.35],[0,-.11,Z+.39],.015,red)
 slap=A('b12')+.71;hi=D(slap-.323,.646);run=P(slap+.27,slap+1.48)
 for d,r in [(-1,'edd'),(1,'kit')]:
  x=d*(.79+.61*h+4*run-.21*hi)
  talk=n in ([6,7,9] if d<0 else [8,10,11])
  tilt=.07*sin(5*T)+(.13*H(.18,.85) if talk else 0)
  f='idea' if n<3 else ('sly' if d<0 else 'doubt') if n<=8 else 'grin' if n<12 else 'proud'
  strike=[d*(abs(x)-.43-.14*h+.18*sin(4*T)), -.27,1.12+.16*sin(T*5)]
  if d<0 and n in (4,5,6,7):
   strike=[-.66+.29*sin(T*4),-.17,1.21+.28*cos(T*4)]
   L(strike,[strike[0]-.24,-.22,strike[2]-.099],.031,red)
  if n>=12:strike=[d*(abs(x)-.37)*(1-hi),-.24,.89+.82*hi+.12*sin(14*T)*(1-hi)]
  away=[x+d*(.42+.15*sin(5*T)),-.12,.76+.56*talk+.21*sin(T*6)]
  kid(s,r,x,-.04,.32*jump+.18*hi+.1*abs(sin(14*T))*run,f,d*(.39*run-.095-.16*hi)+tilt,b=.16*H(.01,.4) if n==1 else 0,l=away if d<0 else strike,a=strike if d<0 else away,eye=-.85*d,walk=1 if run else 0,tilt=tilt)
 if hi>.94:
  for i in range(5):
   a=pi*i/4;L([.09*cos(a),-.3,1.73+.09*sin(a)],[.196*cos(a),-.3,1.73+.196*sin(a)],.027,gold)
 if n==1:cam(0,1.19,5.37-u*.66)
 elif n==2:cam(.05,1.41,3.9+.22*u,0,.126)
 elif n==3:cam(0,1.22,5.42-.24*u)
 elif n in (4,5):cam(-.45+.29*U('b4','b6'),1.27,3.84-.91*U('b4','b6'),0,.041)
 elif n in (6,7,9):cam(-1.24,1.5,2.86-.32*u-.31*(n==9),0,.07)
 elif n in (8,10,11):cam(1.23,1.44,2.58+.34*u,0,-.043)
 else:cam(0,1.32,3.78+2.36*run-.41*hi)
def act_c(s):
 chair(-2.22,.43)
 gather=P(A('c1'),E('c2'));go=U('c4','c5');load=P(A('c5'),A('c5')+.54)
 x=-1.44+.45*gather+1.45*go
 num=round(8*gather)
 pile(-2.22,.42,.85,8-num,1.19)
 for i in range(3-round(3*gather)):cloth(-1.68-i*.43,-.46,.155,i)
 knock1=P(A('c6')+.28,A('c6')+.55)-P(A('c7')+.1,E('c7'))
 knock2=P(E('c8')-.48,E('c8')-.26)-P(A('c9')+.58,E('c9'))
 op=1-P(A('c5')+.45,E('c5'))+.84*knock1+knock2
 shock=D(A('c6')+.44,.58)+D(E('c8')-.27,.49)
 t1=P(A('c13'),A('c13')+.55);t2=P(E('c13')-.83,E('c13')-.19)
 cupboard(1.42,1.36,op,t1,t2,load)
 brace=P(A('c9'),E('c9'))-P(A('c14')-.44,A('c14')+.15)
 x+=.21*load-.49*knock1-.53*knock2+.34*brace-.83*P(A('c14')-.44,A('c14')+.15)
 h=.071*abs(sin(T*12))*(1-load)+.13*shock
 ln=-.11-.22*H(.04,.81)*(n<3)+.19*sin(T*6)*(n==4)+.4*load-.24*brace-.59*shock-.38*(n>=14)
 b=.24*abs(sin(T*3))*(n<3)+.19*brace+.16*shock
 tx=x+.23+.59*load;tz=.71+h+.23*load-b+.035*sin(T*6)
 if num and load<.99:pile(tx,-.43+.96*load,tz,num-round(load*num),.95)
 hand=[tx-.39,-.61,tz];other=[tx+.37,-.61,tz]
 if n>=5:
  hand=[x-.32,-.21,.87+.52*shock+.11*sin(T*5)];other=[x+.59,.43,1.27+.35*shock+.11*sin(T*6)]
  if n>=11 and n<14:
   v=U('c11','c12');hand=[x-.39-.27*H(.05,.8),-.33,.75+.51*v+.09*sin(6*T)]
   if v>.4:
    R(hand,[hand[0],-.48,hand[2]],.168,gold);R([hand[0],-.49,hand[2]],[hand[0],-.5,hand[2]],.082,white)
  if n==13:
   d,t1a=(-1,t1) if t2==0 else (1,t2);other=[1.42+d*.62*(1-2*t1a),.44,.62+1.36*t1a]
  if n>=14:other=[x+.44,-.09,1.23+.18*sin(5*T)]
 if n==8 and knock2>.52:cloth(x+.16,-.48,1.56+.11*sin(T*12),1,.94,.23)
 f='strain' if shock>.05 or 9<=n<=11 else 'caught' if n in [6,8,15] else 'idea' if n==12 else 'proud' if n in [3,14] else 'teeth'
 kid(s,'edd',x,-.007,h,f,ln,b,hand,other,.85,-.54 if n<=2 else .15,walk=1 if n==4 else 0)
 if n<=2:cam(-1.53,1.13,4.92-.91*U('c1','c3'),0,-.14,.21)
 elif n==3:cam(-2.2,.92,3.79-.62*u,.39,.19)
 elif n==4:cam(x+.53,1.17,5.26-.42*u,0,-.13,.16,.029*sin(T*6))
 elif n<=9:cam(1,1.34-.1*shock,5.09-.45*u-.82*(n==8),.3,.15*(1-u),.11,.073*shock)
 elif n==12:cam(.6,1.31,3.15-.61*u,.08,-.14)
 elif n==13:cam(1.31,1.34,3.89,.52,.036)
 elif n>=14:cam(.44,1.44,4.43-1.4*U('c14','d1'),0,.034)
 else:cam(1,1.21,4.49-.43*u,.2,.1)
from beats import catches
def act_d(s):
 bed()
 if n<=12:
  step1=P(A('d3'),A('d3')+.71);step2=P(A('d4'),A('d4')+.67);step3=P(A('d5'),E('d5')+.24)
  slip=P(E('d6')-.12,A('d8')+.64);snap=P(E('d6')-.17,A('d7')+.03)
  slide=snap*.22+slip*.78
  x=-2.13+.71*step1+.69*step2+.49*step3+1.32*slide
  progress=step1+step2+step3
  walk=abs(sin(pi*progress))
  dip=sum(D(q,.35) for q in catches(A,E));wave=J(A('d7'),E('d11'))
  x+=wave*.18*sin(4*T)
  ln=.06+.07*sin(T*5)-.84*snap+.72*slip-.1*dip
  h=.1*walk;b=.31*slide*(1-P(A('d11'),A('d12')))+.06*dip+.27*(1-K(.05,.6))*(n==1)
  X=x+.52-.78*snap+.55*slip;Z=.72+h-b+.037*sin(6*T)+.33*snap-.15*slip
  sx=-.11+1.52*slide
  O([sx,-.09,.066],[.285,.173,.064],navy);O([sx+.09,-.095,.112],[.123,.151,.065],teal)
  B([sx+.044,-.234,.127],[.118,.022,.045],white)
  f='strain' if n<=2 else 'proud' if n<=4 else 'doubt' if n==5 else 'caught' if n<=6 else 'gasp' if n<=8 else 'teeth' if n<=11 else 'proud'
  kid(s,'kit',x,0,h,f,ln,b,[X-.21,-.42,Z+.064],[X+.21,-.42,Z+.064],eye=.84 if n<=6 else .41,g=-.8 if n==5 else .92 if n>=7 and n<=11 else -.17,walk=walk+.9*J(E('d6'),A('d8')))
  for j,ct in enumerate(catches(A,E)):
   a=E('d6')+.01+j*.045;v=cl((T-a)/(ct-a));arc=4*v*(1-v);dx=(j-2.5)*.55
   rng=cl((ct-T)/.84)
   bx=mix(X,-.18+1.43*v,rng*sm(6*v))+arc*dx+.018*j
   bz=Z+.118*j+arc*(1.67+.119*j)+.13*arc*sin(T*3+j)
   bowl(bx,-.48-.11*arc,bz,j,arc*(.53*sin(j*5+T*3)+.31*dx))
  if n<=2:cam(x+.46,1.18,4.92-.86*U('d1','d3'),0,.071,.17)
  elif n<=4:cam(x+.51,1.16,4.52+.4*walk,0,.08,.12)
  elif n<=6:cam(-.14,.295,2.41-.58*u,-.04,-.14,.24,.041*slide)
  elif n<=8:cam(.24,1.78+.13*slip,7.17+1.04*slip,0,.08*sin(T),.078,-.105*D(A('d7'),1.84))
  elif n<=11:cam(X,1.62-.123*dip,6.38-2.27*U('d9','d12'),0,.06*sin(T),.04,.023*dip)
  else:cam(X-.09,1.36,3.29-.3*u)
 elif n==13:
  q=1-(1-u)**2;can(-.65+2.89*q,.31+.95*q,.114+.041*D(A('d13'),.34),-24*q)
  cam(.04+2.19*q,.4,3.39-.84*u,.4,.06,.05)
 else:
  spray=P(A('d15')+.18,A('d15')+.58);cloud=J(A('d15')+.28,A('e1'))
  arm=.7+.51*spray+.057*sin(11*T)
  kid(s,'edd',-.98,0,0,'doubt' if n==14 else 'proud' if n<=16 else 'strain',-.11*spray,a=[-.47,-.23,arm],eye=.81)
  R([-.47,-.235,arm-.13],[-.47,-.235,arm+.24],.094,teal);B([-.45,-.26,arm+.285],[.161,.116,.083],white)
  B([-.47,-.337,arm+.03],[.106,.017,.137],gold)
  cough=max(0,sin(T*11))**2*cloud
  kid(s,'kit',.85,.21,0,'doubt' if n==14 else 'strain' if cough>.04 else 'caught',-.23*cough,.17*cough,l=[.52,-.23,1.35-.12*cough],a=[1.34+.16*cloud*sin(T*11),-.05,1.21+.32*cloud*cos(T*11)],eye=-.84)
  for j in range(25):
   age=(T-A('d15')-.47-.077*j)
   if not 0<age<3.3:continue
   size=(.018+.18*age)*sin(pi*age/3.3)
   O([-.38+age*(1.08+.43*sin(j*9)),.55 if j%3==0 else -.55,arm+.287+age*(.54*cos(j*7)-.094)],[size*1.28,size*.79,size],['FFFCEB','C1EBD3','F3FBC9'][j%3],'paper')
  if n==14:cam(0,1.23,4.71-u*.51)
  elif n==15:cam(-.44+.46*u,1.46,3.41+.72*u,0,.04)
  elif n==16:cam(-.69,1.43,2.66)
  else:cam(.75,1.38-.072*cough,3.43-.47*u,.18,0,.104,.041*cough)
def fruit(x,y,h):
 R([x,y,h],[x,y,h+.26],.255,oak,'wood',r2=.38)
 for i in range(3):R([x,y,h+.04+i*.097],[x,y,h+.062+i*.097],.285+.048*i,wood)
 for j in range(6):O([x+.22*cos(j*2),y+.16*sin(j*2),h+.272+.061*(j%2)],.123,[red,gold,'70BB42'][j%3])
 O([x,y,h+.454],.114,red)
 for d in [-1,1]:L([x+d*.346,y,h+.25],[x+d*.192,y,h+.63],.019,wood)
 L([x-.192,y,h+.63],[x+.192,y,h+.63],.02,wood)
def book(x,y,h,a):
 def box(i,j,w,l,c,d=0):
  B([x+i*cos(a)+j*sin(a),y-d,h-i*sin(a)+j*cos(a)],[w,.043,l],c,'paper',tilt=a)
 box(0,0,.767,.531,navy)
 for d in [-1,1]:
  box(d*.187,0,.348,.48,white,.034)
  for j in range(4):box(d*.19,-.066-.041*j,.23-j*.024,.011,navy,.07)
  box(d*.185,.153,.278,.034,red,.072)
  box(d*.185,.057,.166,.09,teal,.072)
 # Two small arrows, clearly inverted before the turn.
 for d in [-1,1]:
  def pt(i,j):return [x+(d*.186+i)*cos(a)+j*sin(a),y-.11,h-(d*.186+i)*sin(a)+j*cos(a)]
  L(pt(0,-.025),pt(0,.117),.013,red)
  for e in [-1,1]:L(pt(e*.055,.058),pt(0,.117),.014,red)
def act_e(s):last(s)
def act_f(s):last(s)
def last(s):
 f=k[0]=='f'
 entry=P(A('e6'),E('e6'));desk=P(A('e4'),A('e4')+.62)
 release=P(A('e13')+.44,A('e13')+.72)
 first=1-P(A('e11')+.24,E('e11'));second=1-P(A('e12')+.35,E('e12'))
 cupboard(.34,1.31,release,first,second,1-P(A('e13')+.68,A('e14')+.28))
 for d in [-1,1]:B([-3.12+d*.719,2.91,1.3],[.13,.31,2.86],wood)
 B([-3.12,2.91,2.69],[1.5,.32,.14],wood)
 B([-3.12,2.91,1.31],[1.38,.12,2.67],navy)
 a=1.51*entry
 B([-3.81+.69*cos(a),2.81-.69*sin(a),1.31],[1.38,.16,2.62],oak,'wood',yaw=-a)
 O([-3.81+1.19*cos(a),2.69-1.19*sin(a),1.26],.083,gold)
 bed()
 if not f and n<4:
  for d,r in [(-1,'edd'),(1,'kit')]:
   q=sum(D(E('e2')+j,.26) for j in [.13,.52,.91])
   kid(s,r,.78*d,0,q*.16,'caught' if n==2 else 'doubt',-.095*d+.14*q,.07*q,eye=-.8 if n<3 else -d*.97,tilt=.066*d*sin(T*4))
  if n==1:cam(-1.16+.85*u,1.29,7.22-u,.41,-.125)
  elif n==2:cam(-3.12,1.36,3.45-.43*u-.15*q,2.74,0,.065,.019*q)
  else:cam(0,1.55,3.56-.47*u)
  return
 mom=-3.03+.91*entry;ym=2.51-2.64*entry
 setdown=U('f4','f5')
 bx=mom+.47+.11*setdown;by=ym-.79+.07*setdown;bh=.68+.27*setdown+.28*J(A('f4'),A('f5'))+.071*sin(T*8)*entry*(1-entry)
 if entry>.021:
  kid(s,'ivy',mom,ym,.069*abs(sin(T*11))*(entry<1),'doubt' if k in ('e16','f1','f2') else 'smile' if k not in ('f6','f9') else 'sly',.055+.097*J(A('f4'),A('f5')),.03,l=[mom-.41-.09*sin(T*4),ym-.14,.76+.65*(k in ['e7','f6','f9'])+.104*sin(T*5)],a=[bx,by,bh+.62] if setdown<.99 else [mom+.47,ym-.14,1.07+.18*sin(T*4)],eye=.89,g=-.81 if k in ('e16','f1') else -.12,walk=float(entry<1),tilt=.13*sin(T*3)*(k=='f6'),size=1.072)
  fruit(bx,by,bh)
 shift=2.79*(1-desk)
 B([-.43,-.54-shift,.886],[2.68,.772,.119],oak,'wood')
 for d in [-1,1]:B([-.43+1.22*d,-.52-shift,.45],[.12,.63,.89],wood,'wood')
 B([-.35,-.51-shift,.97],[.45,.28,.046],teal)
 flip=P(E('f9')+.16,E('f9')+.91)
 x=-.84-.49*(1-desk);rise=.29*J(A('e4'),A('e4')+.83)
 face='caught' if k in ('e10','e12','e13','f8','f9','f10') else 'strain' if k in ('e14','e15','e16') else 'dry' if f else 'proud'
 if k=='f12':face='teeth'
 kid(s,'edd',x,0,rise,face,.13*sin(T*2.86)-.1*release,.126*desk,[x-.33,-.35,1.05+rise],[x+.33,-.35,1.05+rise],eye=-.87 if entry and not release or f else .75,g=-.79 if k in ('e4','e5','f9','f10') else .12,tilt=.19*sin(3*T)*(k=='f9'))
 book(x,-.414,1.109+rise+.152*sin(flip*pi),pi*(1-flip)+.026*sin(T*4))
 crush=P(A('e13')+.84,A('e14')+.43)
 if crush<.88:
  kid(s,'kit',.48+.88*(1-desk),-.012,rise-.28*crush,'gasp' if release>.1 else 'doubt' if k in ['e10','e11','e12'] else 'smile',-.06-.17*crush,.117+.26*crush,[.14,-.34,1.02+.51*release],[.84,-.34,1.02+.48*release],-.94,.66 if release else -.32)
  book(.47,-.399,1.09-.22*crush,.12*sin(T*4)+crush)
 if release:
  for j in range(17):
   v=P(A('e13')+.55+j*.083,A('e14')+.18+j*.056)
   if v<=.014:continue
   xx=.38+(.46*sin(j*2.18)+.025*j)*v;yy=.61-1.41*v-.093*cos(j)
   hh=mix(1.93,.991+.065*j,v)+1.96*v*(1-v)
   cloth(xx,yy,hh,j,1.25-.025*j,1.12*sin(pi*v)+.14*sin(j))
 wave=P(A('f2')+.42,E('f2'))-P(E('f3')+.12,A('f4')+.42)
 if wave:
  wrist=[1.11+.23*sin(T*9)*wave,-1.22,1.36+wave*1.17]
  L([.76,-.48,1.25],[1.09,-1.19,1.76],.028,dark);L([1.09,-1.19,1.76],wrist,.03,dark);O(wrist,.078,dark)
 if T>=A('e15'):
  q=1-(1-P(A('e15'),E('e16')-.14))**2
  can(2.27-4.28*q,.99-1.99*q,.117,-43*q)
 if k=='e4':cam(-.22,1.26,5.23-1.31*u,.01,.05)
 elif k=='e5':cam(-.74,1.38,2.063+.52*u,-.26,.03)
 elif k=='e6':cam(-2.69+.76*u,1.31,5.38-.33*u,1.33-entry,.067)
 elif k in ('e7','e8','f5','f6','f7','f8'):cam(-1.94,1.53,3.39-.37*u+.17*(n%2),-.14,.041)
 elif k in ('e9','e10'):cam(-.86+.69*(n==10),1.52,2.75+.78*(n==10),0,-.072,.12)
 elif k in ('e11','e12'):cam(.34,1.77,3.59-.48*u,.7,.05,.13,.043*H(.42,.95))
 elif k in ('e13','e14'):cam(.28,1.52-.12*D(A('e14'),.38),5.42+.36*u,0,-.04,.104,.067*D(A('e14'),.37))
 elif k in ('e15','e16'):cam(2.21-4.03*q,.356,3.21-.87*q,-.96,.074,.12)
 elif k in ('f2','f3'):cam(.71,2.02,4.1-.25*u,-.49,.126,.1)
 elif k in ('f9','f10'):cam(-.86,1.382,2.75-.42*u,-.32,.045)
 else:cam(-.55,1.37,6.12+.51*u if k!='f12' else 6.85+.95*u,-.16,-.06,.13)

// B11 original scene authored against Nét Kể's locked native actor + ink APIs.
// Timeline indices are the spoken units, mapped to measured audio durations.
const CUES=__FULL_CUES__, OFFSET=__OFFSET__
module.exports=({d,actor,forearm,ink,tall,w,h},lt)=>{
 const t=lt+OFFSET,{g,R,O,P,L,at,fade,grad,spot,glow,poly,txt}=d
 const {sin,cos,ease:E,clamp,mix,noise}=ink
 const c=CUES, qs=(i,f=0)=>mix(c[i].start,c[i].end,f)
 const Q=(i,a,b)=>E(qs(i,a),qs(i,b),t)
 const active=c.findIndex((v,i)=>t<(c[i+1]?.start??v.end+3))
 const k=active<0?65:active, cue=c[k], p=clamp((t-cue.start)/(cue.end-cue.start)), u=t-cue.start
 const role=t>=cue.start&&t<cue.end?cue.role:'none'
 const voiceEnergy=cue.lips?.[Math.max(0,Math.floor((t-cue.start)*30))]??0
 const beat=(m=1)=>sin(t*8.6)*.5+sin(t*12.1)*.3+sin(t*17.2)*.2
 const blink=(phase)=>Math.pow(Math.max(0,cos(t*1.57+phase+.18*sin(t*.7))),160)
 const startClock=qs(9,.09), zero=qs(55,.82)
 const elapsed= t<startClock?180:t<qs(33,0)?Math.max(20,Math.ceil(mix(180,20,clamp((t-startClock)/(qs(33,0)-startClock))))):Math.ceil(20*(1-clamp((t-qs(33,0))/(zero-qs(33,0)))))
 const sweat=Q(41,.28,.95)*(1-Q(53,.1,.45))
 const panic=Q(45,.1,.9), rise=Q(52,.0,.43)*(1-Q(63,.3,.98))
 const slouch=Q(57,.0,.6), stand=Q(61,.0,.6)
 const slide=Q(6,.21,.89), pick=Q(34,.3,.88), stop=Q(36,.40,.80)
 const drop=Q(50,.63,1), grab=Q(52,.75,1), rip=Q(53,.29,.81), fall=Q(54,.01,.78)
 const recPick=Q(61,.08,.47), recTurn=Q(61,.48,.78), recStop=Q(63,.62,.9)
 const e={x:mix(430,482,slide),y:374,rot:-.06,held:false}
 if(pick>0){e.x=mix(482,422,pick);e.y=mix(374,321,pick);e.rot=mix(-.06,-.18,pick);e.held=true}
 if(drop>0){e.x=mix(422,482,drop);e.y=mix(321,374,drop);e.rot=mix(-.18,-.06,drop);e.held=drop<1}
 if(grab>0){e.x=mix(482,578,grab);e.y=mix(374,298,grab);e.rot=mix(-.06,.025,grab);e.held=true}
 if(rip>0){e.y=mix(298,287,rip)}
 const timer={x:333+35*recPick,y:369-72*recPick,flip:recTurn}
 const hx=709-110*rise,hy=219-92*rise+31*slouch,hs=1.12
 const mx=240+18*pick,my=219-8*pick-80*stand,ms=1.12
 const mRest=[mx+50, my+119],hRest=[hx-60,hy+128]
 const mReach=Q(6,.02,.21)*(1-Q(6,.9,1))
 const mLift=Q(34,.0,.30)*(1-drop)
 const timerReach=Q(9,0,.09)*(1-Q(9,.30,.65))+recPick
 let mR=[mix(mRest[0],e.x-63*cos(e.rot),mReach),mix(mRest[1],e.y-63*sin(e.rot),mReach)]
 if(mLift>0){mR=[mix(mR[0],e.x-63*cos(e.rot),mLift),mix(mR[1],e.y-63*sin(e.rot),mLift)]}
 if(timerReach>0){mR=[mix(mR[0],timer.x-27,Math.min(1,timerReach)),mix(mR[1],timer.y-17,Math.min(1,timerReach))]}
 const mGesture=role==='M'&&[8,10,39,40,41,62,63].includes(k)?sin(Math.PI*p)**2:0
 const mL=[mx-56-20*mGesture+3*sin(t*1.2),my+118-57*mGesture]
 const hApproach=Q(52,.40,.75)
 const hLeft=[mix(hRest[0],e.x-62,hApproach),mix(hRest[1],e.y,hApproach)]
 const hRight=[mix(hx+48, e.x+62,hApproach),mix(hRest[1]+9,e.y,hApproach)]
 if(rip>0){hLeft[0]=e.x-62-65*rip;hRight[0]=e.x+62+62*rip;hLeft[1]=e.y-18*rip;hRight[1]=e.y-18*rip}
 const relax=Q(56,.2,.8)
 const scrapsDrop=Q(56,.16,.72)
 hLeft[0]=mix(hLeft[0],hx-56,relax);hLeft[1]=mix(hLeft[1],hy-10,relax)
 hRight[0]=mix(hRight[0],hx+56,relax);hRight[1]=mix(hRight[1],hy-10,relax)
 const gesture=role==='H'&&k>=20&&k<=32?(.22+.57*sin(Math.PI*p)**2):0
 if(gesture&&hApproach===0){hLeft[0]-=35*gesture;hLeft[1]-=76*gesture;hRight[0]+=21*gesture;hRight[1]-=35*gesture}
 const adjust=Q(14,.10,.44)*(1-Q(14,.62,.95))
 const gazeDrop=Q(43,.0,.36)*(1-Q(43,.42,.85))
 const mMouth=role==='M'&&voiceEnergy>.16?(voiceEnergy>.65?'talk':'o'):[50,51,62,63].includes(k)?'smile':'flat'
 const hMouth=role==='H'?(voiceEnergy>.16?(voiceEnergy>.35?'talk':'o'):panic>.25?'hmm':'grin'):k>=57?'hmm':k>=54?'shock':k>=40?'hmm':k>=14?'grin':'flat'
 const arm=(point,x,y,s,bend)=>[(point[0]-x)/s,(point[1]-y)/s,bend,1]
 const sideLight={strength:.82,angle:-.18,edge:1,side:1}
 const M={x:mx,y:my,s:ms,turn:.54,body:.12,style:'crop',outfit:'coat',cloth:'#344755',skin:'#edbe90',hair:'#302b2d',cel:true,sideLight,gaze:pick>.1&&stop<.85?.58:.68,down:pick>.1&&stop<.85?.7:.04,tilt:-.03+sin(t*1.1)*.015-.05*stop+.03*mGesture,blink:blink(.5),brow:k>=40?-.28:.12+(.08*beat()),lid:role==='M'?.08:.13,mouth:mMouth,armL:arm(mL,mx,my,ms,-15),armR:arm(mR,mx,my,ms,13),frontArm:'R',afterProps:true,legs:stand>.03}
 const H={x:hx,y:hy,s:hs,turn:-.53,body:-.12,style:'part',outfit:'shirt',tie:'#606d72',cloth:'#8d806d',skin:'#f0c9a2',hair:'#422e2b',cel:true,sideLight:{strength:.9,angle:.18,edge:0,side:-1},glasses:{frame:'#392b27',weight:2,glint:.17+adjust*.45},gaze:-.7+.4*gazeDrop,down:.05+.85*gazeDrop+.3*panic,tilt:.03+.11*panic+.12*slouch+.025*sin(t*2.5)-.055*gesture,blink:blink(2),brow:k>=54?-.65:k>=40?-.85:.36+.14*sin(t*2),lid:k>=54?0:k>=40?.04:.13,mouth:hMouth,armL:arm(hLeft,hx,hy,hs,-18),armR:arm(hRight,hx,hy,hs,19),frontArm:'L',afterProps:true}
 if(adjust>.01)H.adjust={side:'R',reach:adjust,arc:25,bend:35}
 if(rise>.05)H.legs=true
 const palette={wall:'#34363a',edge:'#12151b',desk:'#495359',gold:'#f5d392',shadow:'#17151b'}
 function text(s,x,y,sz,col='#e0d3c1'){txt(s,x,y,sz,col,0)}
 function env(x,y,s=1,a=0,cut=0){
  at(x,y,a,s,()=>{
   O(0,15,71,8,'#15131879',null)
   if(cut===0){
    P('M-65 -28 L65 -28 L65 26 L-65 26Z',grad(-64,-25,65,26,'#805631','#d9ae71','#b2834f'),'#513b2b',2)
    P('M-65 -28 L0 8 L65 -28Z','#caa06a','#85613b',1.2)
    L([-65,26,-8,-1,0,8,8,-1,65,26],'#85613b',1.4)
    O(0,7,8,6,'#702b20','#512219',1)
    for(let i=0;i<16;i++)L([-61+noise(i)*110,-23+noise(i+90)*43,-58+noise(i)*110,-23+noise(i+90)*43],'#6b492d40',.8)
   }else{
    P(cut<0?'M-64 -28 H0 L-7 -20 L3 -10 L-5 0 L4 9 L-6 18 L0 27 H-64Z':'M0 -28 H64 V27 H0 L-6 18 L4 9 L-5 0 L3 -10 L-7 -20Z',grad(-64,-25,65,26,'#9e7544','#d6b178'),'#6e4c31',1.8)
    L(cut<0?[-63,-28,-10,2]:[12,0,64,-28],'#886643',1.3)
   }
  })
 }
 function stopwatch(x,y,s=1,front=true){
  at(x,y,0,s,()=>{
   O(0,20,36,9,'#100f146b',null)
   R(-35,-23,70,46,grad(-34,-23,34,23,'#c5c9c7','#4d5459','#969b98'),'#12151a',2.2,9)
   R(-29,-19,58,34,'#242b2c','#131719',1.2,5)
   R(-8,-30,16,9,'#979c9a','#24272e',1.4,2)
   R(23,-27,8,7,'#838886','#24272e',1,2)
   if(front){
    R(-25,-15,50,26,'#a9b2a3','#333b38',1.3,3)
    let ss=String(elapsed%60).padStart(2,'0'),mm=String(Math.floor(elapsed/60)).padStart(2,'0')
    text(mm+':'+ss,0,-2,13,'#273b34')
   }else{
    R(-24,-13,48,23,'#434a4a','#22292c',1,3)
    for(let n=0;n<5;n++)L([-18,-6+n*3,-7,-6+n*3],'#8f9992',.7)
    O(17,0,3.6,3.6,recStop>.6?'#673733':'#ec4a42','#7b3a37',1)
    if(recStop<.6&&Math.floor(t*2)%2===0)glow(17,0,13,'#ef2f3d99')
   }
   L([-25,-19,19,-19],'#eef1df55',1.2)
  })
 }
 function paper(x,y,s=1,rot=0){at(x,y,rot,s,()=>{O(0,28,55,7,'#18171949',null);P('M-50 -37 L46 -37 L51 34 L-53 34Z','#f8f4e9','#aaa99d',1.8);L([43,-37,50,-30,43,-30,43,-37],'#c9c7bf',1)})}
 function deskProps(){
  if(rip<.02)env(e.x,e.y,1,e.rot)
  else {env(mix(e.x-65*rip,430,scrapsDrop),mix(e.y-18*rip,359,scrapsDrop),1,-.16*rip-.12*scrapsDrop,-1);env(mix(e.x+62*rip,644,scrapsDrop),mix(e.y-18*rip,368,scrapsDrop),1,.19*rip+.11*scrapsDrop,1);paper(mix(e.x,484,fall),mix(e.y,381,fall)-24*sin(Math.PI*fall),mix(.66,1,fall),.31*sin(fall*6.28))}
  stopwatch(timer.x,timer.y,.87,recTurn<.52)
 }
 function chairs(){
  at(232,299,0,1,()=>{R(-70,-79,137,176,grad(-70,0,70,0,'#2b2f32','#515457','#25272c'),'#15191d',4,10);R(-59,-65,115,120,'#313638','#161a1e',2,8);L([-48,96,-60,198,44,198,50,95],'#1a1a1b',7)})
  at(721,299,.88*rise,1,()=>{R(-67,-79,135,176,grad(-60,0,65,0,'#2d3235','#545657','#25272c'),'#16191d',4,10);R(-55,-66,109,122,'#323538','#1b2022',2,8);L([-48,96,-63,198,46,198,50,95],'#171a1d',7)})
 }
 function room(skip){
  R(-800,-500,2600,1800,grad(0,-30,0,590,'#14171b','#414348','#25272b','#101217'),null)
  R(-180,0,1320,324,grad(-100,0,1060,300,'#24282c','#434448','#272b2e'),null)
  for(let j=0;j<6;j++){let y=j*62;L([-300,y,1160,y],'#171b206b',1.2);L([-300,y+1,1160,y+1],'#a3a4a313',.9)}
  for(let j=0;j<90;j++){let x=noise(j*4)*1300-170,y=noise(j*4+1)*322;R(x,y,noise(j+7)*9+2,1,'#12161b24',null)}
  R(786,55,131,268,'#171d21','#11151a',5,3);R(798,69,108,235,'#32383a','#666c6d',1.5,2)
  R(815,89,74,112,grad(815,89,889,201,'#161a1e','#374447'),'#11171c',4)
  L([828,99,847,99,830,137],'#9eaaa83b',3);O(893,248,5,5,'#a5aba7','#15191b',1)
  R(89,68,313,132,'#181d20','#101418',6,3);R(101,79,288,108,grad(101,79,389,187,'#111719','#252e33','#181f21'),'#676869',2)
  L([111,175,181,89,202,89,135,175],'#9aaca41e',9);L([268,81,268,187],'#141819',3)
  R(-200,322,1360,420,grad(0,322,0,540,'#292e30','#181b20','#101216'),null)
  for(let j=0;j<8;j++)L([480+(j-4)*47,322,480+(j-4)*170,720],'#555a552d',1.5)
  O(485,467,319,62,'#00000067',null)
  L([480,-210,480,69],'#171a1c',4)
  P('M417 91 Q438 60 480 59 Q523 60 544 91 L553 105 H409Z',grad(410,65,552,109,'#1c2021','#535b57','#272a2a'),'#090b0d',3)
  O(481,105,71,11,'#f3dba5','#67583d',2)
  glow(481,112,105,'#f4d18b33',.32)
  P('M416 110 L175 424 Q490 476 788 424 L545 110Z','#ffcf8110',null)
  chairs()
  if(skip!=='M')actor(d,M);if(skip!=='H')actor(d,H)
  P('M314 333 L645 333 L817 405 L145 405Z',grad(0,332,0,406,'#777974','#434d50','#313b3e'),'#1a1d20',3)
  P('M145 405 H817 L813 432 H148Z',grad(0,405,0,433,'#3d4547','#20292c'),'#14191e',2.4)
  L([157,408,806,408],'#929b8d58',2)
  P('M177 430 L209 430 L204 556 L175 556Z','#262b30','#121519',3)
  P('M750 430 L785 430 L791 556 L760 556Z','#262b30','#121519',3)
  glow(479,370,221,'#f2cea946',.37)
  for(let j=0;j<45;j++){let x=210+noise(j)*540,y=344+noise(j+10)*55;L([x,y,x+noise(j+15)*42,y+1],'#d5d6ca1f',.6)}
  deskProps()
  if(skip!=='M')at(M.x,M.y,0,M.s,()=>forearm(d,M));if(skip!=='H')at(H.x,H.y,0,H.s,()=>forearm(d,H))
  if(H.adjust?.reach>0){/* native glasses hand is bound by actor */}
  if(sweat>.03){at(hx-47*hs,hy-6,0,hs,()=>fade(sweat,()=>{P('M0 -5 Q-7 6 0 9 Q7 6 0 -5Z','#cfe5db','#768e90',.75)}))}
  R(-60,-60,1080,630,spot(481,272,565,'#12131a00','#17161b11','#0b0a1079','#08090bb2'),null)
 }
 function overhead(){
  R(0,0,960,540,'#142022',null)
  const z=1.22+.035*sin(u*.5)
  at(480,263,0,z,()=>{
   R(-292,-188,584,376,grad(-270,-182,268,185,'#68736f','#394449','#30383d'),'#161d20',6,10)
   R(-277,-175,554,350,null,'#92958a55',2,5)
   glow(0,0,224,'#ffe1a449',.68)
   const ep=[(e.x-480)*1.1,(e.y-374)*2.4-24]
   env(ep[0],ep[1],1.55,e.rot)
   stopwatch((timer.x-480)*1.2+16,21,1.3,recTurn<.5)
   L([-270,145,275,145],'#aab5a548',1)
  })
  R(0,0,960,540,spot(480,257,560,'#00000000','#0a0a1240','#030407c9'),null)
 }
 function safe(){
  R(0,0,960,540,grad(0,0,0,540,'#131a22','#39484a','#14181c'),null)
  const z=1+.055*p;at(480,230,0,z,()=>{
   R(-312,-191,624,448,'#283238','#111417',8,13)
   R(-280,-163,560,373,grad(-280,-160,280,205,'#555f5f','#1b252a','#424950'),'#12171d',7,12)
   R(-240,-134,470,310,'#10191d','#727d78',6,8)
   R(-204,104,390,19,'#5d655f','#252d2e',2)
   if(k<1&&p<.54){
    const a=1-E(.3,.54,p)
    fade(a,()=>at(-3,73,.1*sin(t),1,()=>{P('M-53 -26 L-28 -49 H28 L55 -26 L0 47Z','#7fb0c2','#6b8591',2);poly([-53,-26,-18,-25,0,47,-28,-49],'#b4d6db',null);poly([55,-26,18,-25,0,47,28,-49],'#528c9f',null);poly([-18,-25,18,-25,0,47],'#d2e1e0',null);L([-53,-26,55,-26],'#e6ece5',1.6);glow(0,-16,83,'#9feaff27')}))
   }
   P('M228 -134 L389 -104 V191 L230 176Z',grad(228,-130,389,176,'#5d6a6f','#2c363d'),'#111a20',4)
   O(313,32,45,45,'#343d43','#78858a',3);O(313,32,31,31,'#171f23','#59666a',2)
   L([313,32,338,18],'#c0b9a4',6)
   L([-180,-91,165,-91],'#515e5e55',2)
  })
  R(0,0,960,540,spot(480,240,550,'#0e101500','#10131722','#050709c8'),null)
 }
 function cardPerson(index,x=480,y=212,s=1.7){
  const pp=[{style:'curl',outfit:'shirt',cloth:'#5d4148',tie:'#b09467',moustache:true,hair:'#636162',skin:'#d9ad81'},{style:'crop',outfit:'guard',cloth:'#3e4752',hair:'#26292d',skin:'#d1a47f'},{...H}][index]
  actor(d,{...pp,x,y,s,turn:0,body:0,gaze:0,down:0,tilt:0,blink:blink(index+1),brow:.12,mouth:'flat',sideLight:{side:-1,strength:.7},cel:true,armL:[-42,132,-12],armR:[43,132,12],frontArm:'R',afterProps:false,adjust:null})
 }
 function suspects(){
  R(0,0,960,540,grad(0,0,0,540,'#191b22','#3b4043','#111417'),null)
  for(let j=0;j<3;j++){
   let x=165+j*315, highlight=k===3?j===2:(p<.48?j===0:j===1)
   R(x-138,72,276,358,highlight?'#41484b':'#2c3134','#12171b',3,5)
   glow(x,187,133,highlight?'#efcb8a35':'#879da012')
   cardPerson(j,x,197,1.19)
   R(x-138,395,276,35,'#12171de6',null)
   text(['01','02','03'][j],x,413,20,highlight?'#f0ce9c':'#bfc1b6')
  }
  R(0,0,960,540,spot(480,254,570,'#00000000','#17171c25','#080b0dcf'),null)
 }
 function blueprint(){
  R(0,0,960,540,'#141b20',null)
  R(90,54,780,409,'#202c32','#44595c',2,5)
  for(let x=90;x<870;x+=24)L([x,55,x,463],'#61788313',.8)
  for(let y=54;y<464;y+=24)L([90,y,870,y],'#61788313',.8)
  const e2=E(.05,.65,p)
  L([140,112,820,112,820,415,140,415,140,112],'#889c9f',4)
  L([350,112,350,240,505,240,505,415,350,415,350,332,140,332],'#758e93',4)
  L([640,112,640,240,820,240],'#758e93',4)
  const boxes=[[170,139,152,163],[665,137,127,72],[540,272,243,120]]
  for(let j=0;j<3;j++){let b=boxes[j];R(...b,j===Math.min(2,k-20)?'#7da0a028':'#52666a16','#637c80',1.5,2)}
  fade(e2,()=>{O(235,213,31,31,'#c9b48622','#d3be8e',2);R(220,200,30,26,'#c6b786','#423c35',1,2);L([222,204,247,204],'#514b42',1.3)})
  text('B',730,173,23,'#d1bda1')
  const x=k<23?225: k<26?727:657,y=k<23?210:k<26?172:330
  O(x,y,13+7*sin(t*3)**2,13+7*sin(t*3)**2,null,'#d7ba76',2)
  glow(x,y,65,'#e0c08038')
  R(0,0,960,540,spot(480,265,550,'#00000000','#0b101529','#070a0bba'),null)
 }
 function alibi(){
  const guard=k===23||k===24, boss=k===25
  R(0,0,960,540,grad(0,0,960,540,'#182227','#4a5050','#1b2026'),null)
  R(560,60,334,242,'#142127','#10171c',9,4)
  R(576,77,302,209,grad(570,77,878,286,'#263c4c','#24333b'),'#5a6968',2)
  for(let n=0;n<12;n++){let x=582+n*24,y=170+noise(n)*66;R(x,y,21,116,'#141f29',null);for(let j=0;j<3;j++)R(x+3,y+8+j*18,5,7,'#c9a96b65',null)}
  if(guard){
   R(0,337,960,220,grad(0,337,0,540,'#3d4b4e','#182328'),null)
   at(404,244,-.26,1,()=>cardPerson(1,0,0,1.38))
   R(230,351,420,192,grad(0,351,0,543,'#3d4a4d','#232f34'),'#182125',3);R(319,313,32,71,'#222d31','#0f1a21',2,4);L([340,315,345,295],'#1c2022',3)
   L([335,332,344,332],'#bd8d61',2)
   text('OFF',431,344,22,'#a47958')
  }else if(boss){
   cardPerson(0,365,215,1.4);R(90,354,788,186,'#474b45','#1a201f',3);for(let j=0;j<6;j++)at(535+j*28,352+j*7,-.28+j*.08,1,()=>{R(-50,-30,100,60,'#d2cabb','#756653',2);for(let i=0;i<4;i++)L([-37,-17+i*9,30,-17+i*9],'#8f8777',1.2)});text('$',674,316,34,'#b67b65')
  }else{
   cardPerson(2,252,207,1.5)
   R(480,123,255,332,'#22292a','#737f7e',3,18);R(495,139,225,295,'#d1d1c5','#384140',2,8)
   text('01:50',607,181,25,'#344648')
   for(let i=0;i<6;i++)L([520,221+i*26,680-noise(i)*42,221+i*26],'#7d8b80',3)
   R(520,388,174,25,'#90a28d',null,0,5)
   text('OK',605,401,16,'#263b30')
  }
  R(0,0,960,540,spot(474,253,580,'#0c141900','#14171925','#090b0dc3'),null)
 }
 function cameraEvidence(){
  R(0,0,960,540,'#13171b',null)
  R(76,63,808,374,'#172429','#475457',3,7)
  for(let j=0;j<2;j++)for(let i=0;i<2;i++){
   let x=94+i*395,y=81+j*170
   R(x,y,378,154,grad(x,y,x+378,y+154,'#36494d','#1f2b30','#486060'),'#10191d',3,3)
   P('M'+(x+8)+' '+(y+150)+' L'+(x+130)+' '+(y+26)+' H'+(x+248)+' L'+(x+369)+' '+(y+150)+'Z','#223033','#6e858122',2)
   L([x+130,y+26,x+130,y+151,x+248,y+151,x+248,y+26],'#6f818361',2)
   for(let a=0;a<10;a++)L([x,y+a*15,x+378,y+a*15],'#101a1e30',1)
   if((i+j)%2===1)fade(.7,()=>{R(x,y,378,154,'#11181bc7',null);L([x+160,y+46,x+218,y+106,x+218,y+46,x+160,y+106],'#b55c58',4)})
   O(x+13,y+12,3.2,3.2,'#bb5a4d',null)
   text(String(i+j*2+1),x+352,y+13,12,'#c5c9bd')
  }
  if(k>=47){at(480,261,0,1,()=>{R(-236,-143,472,286,'#1d3035','#a1b8b2',3,3);P('M-207 113 L-71 -120 H75 L207 113Z','#354e52','#678181',2);L([-71,-120,-71,113,75,113,75,-120],'#a1b0a2',2);text('02:15',0,-93,28,'#f5d194');text('B',0,79,31,'#cdd6cc')})}
 }
 function cameraView(){
  let shot='wide'
  if(k===0||k===1) return 'safe'
  if(k===2||k===3) return 'suspects'
  if(k===4) return 'camera'
  if(k===5) return 'M'
  if(k===6) return 'detail'
  if(k===7) return 'overhead'
  if(k===8||k===9) return k===8?'M':'timer'
  if(k===10) return 'OTSM'
  if(k===11||k===12) return 'H'
  if(k===13) return 'wide'
  if(k===14||k===15) return 'H'
  if(k>=16&&k<=19) return k===16?'OTSH':k===17?'Hclose':'H'
  if(k===20) return 'wide'
  if(k===21||k===22||k===23||k===24||k===25) return 'alibi'
  if(k===26||k===27||k===28) return 'blueprint'
  if(k===29) return 'detail'
  if(k===30||k===31||k===32) return 'H'
  if(k===33) return 'timer'
  if(k===34||k===35||k===36) return 'detail'
  if(k===37||k===38||k===39||k===40||k===41) return k===41?'Mclose':'M'
  if(k===42||k===43||k===44) return k===43?'Hclose':'H'
  if(k===45) return 'Hclose'
  if(k===46||k===47) return 'H'
  if(k===48||k===49) return k===49?'camera':'M'
  if(k===50) return 'Mclose'
  if(k===51) return 'Hclose'
  if(k===52||k===53) return 'action'
  if(k===54) return 'paper'
  if(k===55) return 'Hclose'
  if(k===56) return 'paper'
  if(k===57) return 'M'
  if(k===58) return 'wide'
  if(k===59) return 'H'
  if(k===60) return 'M'
  if(k===61||k===62) return 'rec'
  if(k===63) return 'M'
  if(k===64||k===65) return 'end'
  return shot
 }
 const shot=cameraView()
 if(shot==='safe')safe()
 else if(shot==='suspects')suspects()
 else if(shot==='blueprint')blueprint()
 else if(shot==='alibi')alibi()
 else if(shot==='camera')cameraEvidence()
 else if(shot==='overhead')overhead()
 else if(shot==='OTSM'||shot==='OTSH'){
  const onM=shot==='OTSM', target=onM?M:H, other=onM?H:M
  at(480,270,0,1.62+.05*p,()=>{g.translate(-target.x-(onM?47:-47),-target.y-55);room(onM?'H':'M')})
  // Reverse-facing native foreground shoulder; no second copy in the background.
  actor(d,{...other,x:onM?915:45,y:285,s:2.55,turn:0,body:0,tilt:0,style:onM?'part':'crop',back:true,rear:true,glasses:false,adjust:null,skin:'#785c45',cloth:onM?'#4b443c':'#24333b',sideLight:{side:onM?-1:1,strength:1},armL:null,armR:null,frontArm:null,afterProps:false,legs:false})
  R(0,0,960,540,spot(480,280,625,'#00000000','#0c0e1220','#09090a75'),null)
 }
 else{
  const q={wide:[480,268,1.0],M:[mx+28,my+45,1.86],Mclose:[mx+25,my+2,2.86],H:[hx-20,hy+45,1.87],Hclose:[hx-20,hy+1,2.85],detail:[e.x,e.y-12,2.18],timer:[timer.x,timer.y,3.35],action:[485,265,1.17],paper:[mix(e.x,484,fall),mix(e.y,381,fall),2.65],rec:[timer.x,timer.y,3.05],end:[480,262,1.07-.15*Q(65,.0,1)]}[shot]
  const s=q[2]+((shot==='action'||shot==='end')?0:p*.035)
  const roll=k>=42&&k<=46&&shot==='Hclose'?-.022*sin(Math.PI*p):0
  at(480,270,roll,s,()=>{g.translate(-q[0],-q[1]);room()})
 }
 if(shot==='end'&&k===65)fade(E(qs(65,.8),c[65].end+1.65,t)*.93,()=>R(0,0,960,540,'#000000',null))
 // Quiet letterbox, no competing text. Actual Vietnamese captions are native post-production.
 R(0,0,960,15,'#000000',null);R(0,525,960,15,'#000000',null)
}

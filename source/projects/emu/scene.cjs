module.exports=(a,local,opts)=>{
const t=local+0,C=require('./cues.json'),i=C.findLastIndex(o=>o.start<=t+0.00001),c=C[Math.max(0,i)],k=c.id,h=k[0],n=+k.slice(1),u=t-c.start,D=c.next-c.start,p=Math.max(0,u/D)
const {g,at,grad,path:P,box:B,oval:O,line:L,clip,rand,cache,gem,crest,column,drape,sat,ease,mix:M,slip,actor,ink:I,brass:G,cream:W,wine:R,dark:K}=a
const {sin:S,cos:H,PI,abs:A,floor:F,min,max,sqrt}=Math,T=2*PI,step=(x,d=1)=>ease(sat(x/d)),q=(s,d=.3)=>step(u-s,d),v=(m)=>C.find(o=>o.id===m).start,since=m=>t-v(m),wig=(r=3)=>S(t*r),pulse=(z,d=.4)=>S(PI*sat(z/d)),och='#d7a34d',jade='#285658',red='#ae3b26',paper='#fff4d9'
function text(x,y,z,sz,color=I,limit=1160,font='Noto Sans',weight=800,align='center'){
g.save();g.font=weight+' '+sz+'px "'+font+'"';g.textAlign=align;g.fillStyle=color;g.fillText(z,x,y,limit);g.restore()}
function tag(z,X=54,Y=45){let w=z.length*15.9+52;B(X+5,Y+6,w,48,'#3e272934');B(X,Y,w,48,jade);B(X,Y,7,48,'#e8aa49');text(X+w/2+3,Y+33,z,24,W,w-28)}
function sun(x,y,z){O(x,y,z,z,'#ffecad');O(x,y,z*1.15,z*1.15,'#fff0bb38')}
function grass(x,y,s,C='#976132'){at(x,y,s,0,()=>{for(let i=-2;i<=2;i++)P('M0 0 Q'+i*5+' -12 '+i*10+' '+(-25+3*i*i)+'Q'+i*3+' -8 0 0Z',C,null)})}
function gum(x,y,s){at(x,y,s,0,()=>{
P('M-27 0Q13 -110 -52 -158L-112 -204L-65 -186L-117 -260L-22 -173L-33 -265L-8 -191L35 -298L13 -192L105 -247L39 -183L11 -159Q-14 -57 26 0Z','#5c453b','#483737',2)
P('M-17 0Q12 -115 -45 -157L-4 -134L5 -170L-5 -109L6 -14Z','#b1835d',null)
let r=rand(42);for(let j=0;j<3;j++)for(let i=0;i<90;i++){let X=r()*293-158,Y=-235+r()*62+j*-17-34*H(X*.021);O(X,Y,8+r()*29,8+r()*15,['#434e40','#626639','#83823f'][j])}
})}
function mill(x,y,s){
 at(x,y,s,0,()=>{for(let i of [-1,1])L(0,-189,45*i,0,'#654635',5);for(let j=1;j<6;j++){L(-j*7,-192+j*32,j*7+6,-160+j*32,'#6c4930',2);L(j*7,-192+j*32,-j*7-6,-160+j*32,'#6c4930',2)}
 at(0,-190,1,t*.84,()=>{O(0,0,49,49,null,I,1.6);for(let i=0;i<12;i++)at(0,0,1,i*PI/6,()=>{L(0,0,0,52);P('M-1 27L-3 65L16 58L8 24Z','#ebd6af',I,1.8)});O(0,0,8,8,red,I)})})}
function wheat(x,y,s,tilt){at(x,y,s,tilt,()=>{L(0,0,0,-65,'#92602f',2.7);for(let j=0;j<5;j++)for(let d of [-1,1])at(0,-38-j*6,d,0,()=>P('M0 0Q-2 -9 10 -15Q10 -6 0 0','#f8c151','#8b5921',1),1)})}
function land(kind=0){
 cache('prairie'+kind,-80,-40,1450,830,()=>{
 let r=rand(8787)
 B(-80,-40,1450,830,grad(0,-40,0,448,'#59a3aa','#b4d7be','#ffe6a8'))
 sun(963,140,80)
 for(let j=0;j<11;j++){let x=r()*1360,y=40+r()*210;for(let i=0;i<7;i++)O(x+r()*190,y-r()*6,18+r()*64,6+r()*12,'#ffffed75')}
 for(let j=0;j<3;j++){
 let d='M-80 700';for(let x=-80;x<1450;x+=38)d+='L'+x+' '+(238+j*53+S(x*.008+j*8)*36+r()*14);P(d+'L1450 700Z',['#9fa281','#8c8c63','#b28b50'][j],null)}
 for(let j=0;j<90;j++){let x=r()*1450-60;O(x,345+23*H(x*.011),14+r()*49,r()*29+8,j%3?'#68713e':'#535e3a')}
 B(-80,365,1450,435,grad(0,360,0,770,'#e8b75b','#d59050','#9e502f'))
 if(kind==1){P('M-70 408Q440 313 1120 404T730 520Q170 536 -40 464Z','#68a1a0','#f2d899',8);for(let i=0;i<100;i++){let x=r()*1050,y=403+r()*65;L(x,y,x+r()*64,y,'#b4dfcc85',2)}}
 if(kind==0){for(let j=0;j<9;j++)for(let i=0;i<100;i++)wheat(-40+i*15+r()*10,364+11*j+r()*8,.55+r()*.21,r()*.43-.16)
 B(760,270,159,84,'#a05238',I);B(816,309,51,45,'#503833');P('M735 279L832 212L941 279Z','#773e31',I,2);L(749,279,831,222,W,3);L(831,222,926,279,W,3)}
 if(kind!==2){gum(72,446,1.28);gum(1236,434,.87)}
 for(let j=0;j<530;j++){let x=r()*1450-70,y=465+r()*305;O(x,y,1+r()*14,1+r()*2.4,j%2?'#71362339':'#fff1a954')}
 for(let j=0;j<70;j++)grass(r()*1400-50,610+r()*160,.4+r()*1.8,j%2?'#824627':'#91532e')
 },1.52)
 if(!kind)mill(1054,367,.91)
 if(kind===1)for(let j=0;j<10;j++)L(100+j*98+wig(2+j)*14,415+j%4*10,162+j*98+wig(2+j)*14,415+j%4*10,'#f6efba',2)
}
function dust(x,y,s,z,amt=14){at(x,y,s,0,()=>{for(let i=0;i<amt;i++){let b=(A(z)*1.45+i*.618)%1;O(-b*(92+i%4*45),-b*(29+i%5*15),4+b*32,5+22*b,'rgba(255,221,156,'+(.47*(1-b))+')')}})}
function bird(x,y,s,dir=1,run=0,phase=0,peck=0,front=0,blink=0,medal=0){
let z=t*run+phase,j=run?13*A(S(z)):2*S(3*t+phase)
at(x,y,s*dir,0,()=>{
 O(0,0,79,9,'#5428193a')
 for(let d of [-1,1]){let b=run?S(z)*d:0,lift=run?max(0,H(z)*d):0,X=20*d+b*76,Y=-6-lift*56,knee=28*d+b*29-17
 let col=d<0?'#4f4334':'#947951'
 for(let a of [12,7]){let m=a===12?I:col;L(12*d,-118-j,knee,-66-j,m,a);L(knee,-66-j,X,Y,m,a);L(X,Y,X+22,Y+2,m,a-2)}L(X+9,Y+1,X+21,Y-5,I,3)}
 at(0,-127-j,1,.055*S(t*3+phase),()=>{
 cache('plumes',-110,-80,195,161,()=>{
 P('M-94 25Q-92 -48 -24 -52Q29 -59 61 -24Q78 5 38 34L37 48L22 38L20 51L8 39L0 50L-9 41L-24 47L-31 37L-64 45L-60 35L-86 39L-75 28Z',grad(0,-58,0,52,'#998264','#6c513d','#3c3030'),I,3)
 let r=rand(777);for(let i=0;i<95;i++){let X=r()*120-73,Y=r()*61-34;P('M'+X+' '+Y+' q-6 3 -12 13',null,i%3?'#2d1b204c':'#fcd7877f',1+r()*1.6)}
 },2)
 let X=M(56,7,front)+(run?50:0)+9*S(t*2+phase)+63*peck,Y=-134+(run?50:0)+4*H(t*4+phase)+224*peck
 let neck='M35 0 Q'+(X-35)+' '+((Y-24)*.4)+' '+X+' '+Y
 P(neck,null,I,29);P(neck,null,'#375758',23);P(neck,null,'#78a6a1',9)
 if(medal){P('M17 -46L56 -36L39 6Z',red,I,2);gem(39,4,16);crest(39,4,.55)}
 at(X,Y,1,.1*S(t*3+phase)+peck*.73,()=>{
 O(0,0,34,31,'#364448',I,3)
 P('M-27 -15L-38 -31L-18 -26L-24 -42L-4 -29L0 -38L11 -27','#364448',I,2)
 let X=front?0:21;P('M'+(X-9)+' 5l'+(front?20:39)+' 7l'+(front?-12:-31)+' 8Z','#c78b3f',I,2)
 for(let i of front?[-1,1]:[1]){let a=front?14*i:12;if(blink||S(t*3+phase)>.996)L(a-12,-6,a+12,-6,I,4);else{O(a,-6,13.4,14.5,'#fff9e7',I,2);O(a+4*H(phase+2*t),-4,5,6,I);O(a+2,-7,1.6,1.6,W)}}
 })})
 },s)
}
function flock(x,y,s,num,speed=190,dir=1,spread=0){for(let i=0;i<num;i++){let sz=s*(.64+(i%5)*.1),X=x+dir*((t*speed+173*i)%1780-250),Y=y+i%5*15+spread*S(i*9);if(X>-160&&X<1450)bird(X,Y,sz,dir,14+i%4,i*4)}}
function man(id,x,y,s,d,m={},hat=''){
 let r=([.99,1.05,1.09,1.04,.93,1,.95,1.05,.94,.96,.98,1.02,1.07,1.03,1.1,.96])[id]
 let b=m.dip??2.3*S(3*t+x*.01),tilt=m.tilt??.027*wig(3.2),lean=m.lean??0
 actor(id,x,y,s,d,{blink:H(2.4*t+id*3+x*.0001)>.993,dip:b,tilt,...m})
 if(hat)at(x+lean*1.37*d*s,y+s*(-240*r+b),s*d,d*tilt,()=>{
 let straw=hat==='farm',col=straw?'#f8c663':hat==='chief'?'#81714a':'#aea16d'
 P('M-79 -43L-59 -107Q-56 -118 -26 -110L7 -102Q64 -116 67 -99L81 -38Z',col,I,2.4)
 P('M-80 -51Q0 -62 79 -54L84 -34L-79 -29Z',straw?red:'#513729',I,2)
 P('M-125 -62Q-74 -30 33 -40Q127 -50 128 -32Q79 -17 -68 -22Q-117 -28 -125 -62Z',col,I,2.3)
 if(!straw){P('M-119 -56L-82 -98L-62 -40Z','#78623f',I,2);gem(-82,-63,7);if(hat==='chief')crest(-41,-43,.44)}
 else for(let i=-63;i<=63;i+=11)L(i,-64,i*.87,-94,'#9a632e99',1.4)
 },s)
}
function grunt(x,y,s,d,m={},chief=false){man(9,x,y,s,d,m,chief?'chief':'khaki')}
function farmer(x,y,s,d,m={}){man(13,x,y,s,d,m,'farm')}
function gun(x,y,s,theta=0,tripod=false){
 at(x,y,s,theta,()=>{
 if(tripod)for(let dx of [-94,27,104]){L(8,0,dx,118,K,10);L(10,0,dx+2,118,'#80725c',3)}
 P('M-198 -18L-146 -13L-93 -23L-59 -14V9H-126L-198 27Z','#895335',I,4)
 B(-109,-24,157,39,'#3a403f',I,4);B(-81,10,23,29,'#764834',I,3)
 B(36,-23,175,32,'#424a4a',I,4);B(210,-13,34,15,K);B(187,-36,7,14,I)
 for(let j=44;j<212;j+=12)L(j,-21,j,6,I,2)
 L(38,-15,204,-15,'#9a9e88',3)
 B(-88,-47,124,24,'#343434',I,3);O(-26,-47,62,10,'#606562',I,3);O(-26,-48,24,5,K);for(let i=-80;i<36;i+=10)L(i,-38,i,-26,'#998c76',2)
 for(let i=-90;i<32;i+=25)O(i,-6,3,3,'#b29a70')
 })
}
function carry(x,y,s,b,walk){
 at(x,y,s,0,()=>{
 for(let d of [-1,1])grunt(d*190,0,1,-d,{dip:33*b,tilt:.08+.11*b,back:[122,-137+70*b],hand:[54,-138+70*b],walk:walk*.53,lean:7+12*b,angry:.44})
 gun(0,-137+b*70,1.14,.02*walk)
 })
}
function cameraMan(x,y,s,d,walk=0,shock=false){
 man(2,x,y,s,d,{walk,hand:[60,-140],back:[128,-140],wide:shock,mouth:shock?2:0,prop:pt=>{
 B(-26,-54,103,55,'#39353a',I,3)
 P('M75 -42L111 -58V-2L75 -14Z',K,I,2)
 for(let i of [0,49]){O(i,-75,26,26,'#4d4743',I,3);for(let j=0;j<4;j++)O(i+13*H(j*PI/2+t*9),-75+13*S(j*PI/2+t*9),6,6,'#c1ac86')}
 L(30,-15,30+15*H(t*15),-15+15*S(t*15),G,5)
 return pt(0,0)
 }})
}
function fence(x,y,s,crash=-1){
 at(x,y,s,0,()=>{for(let i=-3;i<=3;i++){
 let z=crash<0||A(i)>1?0:sat(crash/1.13),dir=i<0?-1:1
 at(i*158+z*dir*202,-z*(1-z)*531+z*17,1,dir*z*1.47,()=>{
 B(-10,-164,21,164,'#855034',I,2);B(-7,-164,5,160,'#c69053')
 if(i<3)for(let j of [-117,-54]){B(-5,j,158,23,'#b27844',I,2);L(0,j+4,146,j+4,'#dda263',2);O(4,j+10,2,2,I)}
 })}if(crash>=0&&crash<1.25)for(let i=0;i<26;i++){let z=crash;at(S(i*17)*z*340,-54-(202+(i%7)*66)*z+451*z*z,1,i+z*11,()=>B(-12,0,33,6,'#bc7b3e',I))}})}
function rabbit(x,y,s,z){at(x,y,s,-.17+.19*S(z),()=>{
 O(0,-24,41,24,'#b7a082',I,2);O(-40,-19,14,14,W,I,2);O(33,-44,23,24,'#cdb393',I,2)
 for(let j of [0,1])at(23+j*11,-61,1,-.56+j*.46+.19*S(z),()=>{O(0,-22,8,27,'#bfaa88',I,2);O(0,-22,4,18,'#e08e7e')})
 O(42,-47,4,4,K);O(56,-38,4,4,K)
 for(let i of [-1,1])O(i*(21+8*S(z)),0,16,6,'#c1a47e',I,2)})}
function board(){cache('page',0,0,1280,720,()=>{B(0,0,1280,720,'#faf1d8');let r=rand(8);for(let i=0;i<4700;i++)O(r()*1280,r()*720,r()*1.5,.8,'#62381712');for(let i=0;i<3;i++)B(24+i*6,24+i*6,1232-12*i,672-12*i,null,i===1?'#bd9965':'#a8885d',i===1?2:.8)},1.5)}
function room(hall=false){
 cache('room'+hall,-50,-50,1380,830,()=>{
 B(-50,-50,1380,830,grad(0,0,0,720,'#17363e','#49756c','#ac7248'))
 for(let i=0;i<19;i++){L(i*74,0,i*74,480,'#f7e2b92f',2);L(i*74+4,0,i*74+4,480,'#120f231e',3)}
 for(let x of [155,1120]){B(x-116,15,232,380,'#bc8050',I,4);B(x-103,30,206,350,grad(0,20,0,375,'#77adba','#ffe6ac'),I,2);for(let i=0;i<5;i++)B(x-105,64+i*68,213,6,'#8e5a3e');B(x-6,28,13,360,'#8e5a3e')}
 B(-50,375,1380,370,'#814329');for(let i=0;i<14;i++)B(i*100,391,91,95,'#66392a','#b47c4d',3)
 B(-50,500,1380,280,grad(0,500,0,750,'#d09c6d','#754438'))
 for(let i=-12;i<=12;i++)L(640+i*64,500,640+i*133,740,'#5b392d',1.4)
 for(let i=0;i<4;i++)L(0,502+i*59,1280,502+i*59,'#4d2a26',1.5)
 for(let x of [303,971])column(x,488,1.12)
 B(471,50,338,198,'#6b3926',I,3);B(478,58,324,183,'#193a43',G,4);crest(640,125,1.08);text(640,203,hall?'NGHỊ VIỆN':'BỘ QUỐC PHÒNG',24,W,295)
 B(0,0,1280,17,'#67332b',G,5)
 },1.55)
}
function desk(x,y,w){B(x,y,w,155,grad(0,y,0,y+155,'#98583a','#552e29'),I,3);B(x+11,y+20,w-22,117,null,G,2);B(x-12,y-12,w+24,22,'#a4693c',I,3);L(x-8,y-7,x+w+10,y-7,'#ecc98a',3)}
function drawingMap(){
 let z=since('b1');board()
 text(326,122,'TÂY ÚC',51,jade)
 let outline='M138 373L112 347L134 330L118 305L156 282L181 285L196 250L213 248L242 207L268 206L276 191L303 195L333 153L361 181L355 213L395 197L427 224L446 204L461 128L475 138L501 212L514 223L525 260L563 296L569 343L597 366L571 409L563 452L532 468L507 506L458 490L421 472L396 436L377 458L354 416L320 399L279 415L261 445L212 452L181 472L162 457Z'
 clip(B(66,100,580*step(z,1.2),470,null),()=>{P(outline,'#d8d0aa',I,4);clip(P(outline,null,null),()=>{B(53,120,224,400,'#d88e55');L(276,165,276,510,I,3)});P('M483 529L516 526L506 555L490 550Z','#d8d0aa',I,3)})
 let X=209,Y=422;O(X,Y,9+5*wig(5),10+5*wig(5),red);L(209,422,298,530,red,3);text(300,567,'Campion',28,red)
 for(let i=0;i<max(0,min(49,(z-1.7)*7));i++){let x=212+H(i*1.1)*i*1.12,y=417-i*3.4+wig(i)*3;O(x,y,4,5,jade)}
}
if(h==='a'){
 if(t<.98){B(0,0,1280,720,'#141e23');text(640,345,'TÂY ÚC',67,W);text(640,440,'1932',59,G);L(640-210*step(t,.6),370,640+210*step(t,.6),370,G,3)}
 else if(n<=3){
 a.camera(n===3?644:640,n===3?409:360,n===3?1.47:1,()=>{
 land(0);let progress=step(t-.75,5.8),lo=step(t-6.32,.51)
 carry(217+progress*422,543-7*A(wig(9))*(1-progress)+lo*5,1.05,lo,wig(9)*(1-lo))
 if(t>6.82)dust(776,530,1,t-6.82)
 })
 if(n===2){text(640,90,'CUỘC CHIẾN ĐÀ ĐIỂU',65,I);text(640,133,'TÂY ÚC    •    1932',24,jade)}
 if(n===3)tag('10.000 VIÊN ĐẠN')
 }else if(n===4){a.camera(569,381,1.28,()=>{land();cameraMan(311+179*p,530+5*wig(13),1.16,1,wig(10)*.54);grunt(793,550,.99,-1,{hand:[89,-180+wig(9)*15],smirk:1},true)})}
 else if(n===5){a.camera(667,365,2.05,()=>{land();bird(651,640,1.37,1,0,2,0,1,(u>.18&&u<.31)||(u>.61&&u<.73))})}
 else if(n===6){land();flock(0,408,.6,23,160);bird(618,554,1.46,1,0,1,0,1);tag('20.000 CON')}
 else {land();flock(0,462,1.01,17,410);bird(614+770*q(.19,1.55),576,1.4,1,18);dust(620+770*q(.19,1.55),557,1.42,t)}
}
if(h==='b'){
 if(n<=2){drawingMap()
 let z=since('b1'),j=step(z-2.9,.55)
 if(j<.52)grunt(884,537-j*140,1.05,-1,{hand:[-56,-241+S(4*t)*17],walk:.15*wig(8)})
 else farmer(884,537-140*(1-j),1.05,-1,{hand:[90,-129],angle:-.48+.35*wig(3),prop:hoe})
 for(let i=0;i<6;i++)wheat(943+i*39,533,j*(1.1+i*.11),wig(3)*.19)
 }else if(n===3){board();text(380,122,'GIÁ LÚA MÌ',35,red)
 L(113,166,113,495,I,4);L(113,495,630,495,I,4)
 for(let j=0;j<6;j++){let z=step(u-j*.23,.42);B(137+j*81,490-(305-j*50)*z,58,(305-j*50)*z,red)}
 farmer(921,539,1.09,-1,{tilt:p*.26,wide:p>.46,mouth:-1,dip:p*26,hand:[-67,-82],back:[82,-88]})
 }else if(n===4){land(1);farmer(387,560,1.15,1,{lean:17*wig(5),hand:[70,-114+42*wig(5)],angle:-.61+.6*wig(5),prop:hoe});dust(562,551,.63,t)}
 else if(n===5){land(1);for(let i=0;i<4;i++)bird(340+i*200,800-260*step(u-i*.3,.6),1.34,1,0,i,0,1)}
 else if(n===6){drawingMap();let X=1150-p*440;for(let i=0;i<26;i++)bird(X+(i%6)*108,305+F(i/6)*57,.36+i%4*.06,-1,14,i);for(let i=0;i<p*82;i++)O(370+H(i)*134-p*136,318+96*S(i*42)+45*p,6,5,K);tag('THÁNG 10 • 1932',797,79)}
 else if(n<=9){a.camera(n===8?709:640,n===8?379:360,n===8?1.48:1,()=>{land(n===8?1:0);for(let j=0;j<22;j++)wheat(j*54+26,555,1.3,wig(2+j*.13)*.15+(n===9?1.2*step(u-j*.058,.21):0));if(n<9){for(let j=0;j<4;j++)bird(220+260*j,512+9*j,1.01,1,0,j,sat(.49+.57*S(t*5+j*2)))}else flock(0,492,1.13,18,390)})}
 else {let z=since('b10'),drop=step(z-1.72,.57);land()
 if(z<3.8)flock(0,395,.69,14,330)
 fence(646,515,1.15,z-1.31)
 if(z>1.3&&z<2.8)dust(690,530,2,z-1.3)
 if(z>2.5)for(let j=0;j<9;j++){let X=(z-2.6)*258-j*155;if(X<1400&&X>-130)rabbit(X,532+j%2*37-44*A(S(t*11+j)),1.12,t*11+j)}
 farmer(1036,552,1.18,-1,{wide:z>1.1,tilt:.11*wig(4),mouth:z>1.5?2:0,hand:[68,-139+57*drop],back:[-70,-86]})
 at(956-41*drop,388+149*drop,1.18,-.17-1.39*drop,hoe)
 }
}
function hoe(pt){B(-5,-85,11,209,'#aa7345',I,2);P('M-7 108L43 111L53 135L-9 123Z','#697372',I,3);if(pt)return pt(0,0)}
function paperStack(x,y,N){
 for(let j=0;j<N;j++){B(x-56+(j%3)*4,y-6*j,117,7,'#f6e7c3','#744b35',1)}
}
function memo(x,y,s,theta,title,yes){at(x,y,s,theta,()=>{
 B(-196,-236,420,492,'#38252448');B(-210,-250,420,490,paper,I,3);B(-196,-235,392,460,null,G,3)
 crest(0,-170,.9);text(0,-80,title,32,I,359)
 for(let i=0;i<6;i++)L(-158,-42+i*30,151-(i%3)*32,-42+i*30,'#b89e78',5)
 if(yes)at(55,111,1,-.15,()=>{B(-136,-35,272,74,paper,red,6);text(0,16,yes,37,red,251)})
})}
function talk(){return (c.amp[F(30*u)]||0)>.025?(S(34*t)+.28*H(17*t)>.56?0:(S(12*t)<-.15?2:1)):0}
if(h==='c'){
 if(n<12){
 let left=n===4||n===5||n===6||n===8,rt=n===7||n===9||n===10||n===11
 let cam=({4:[385,303,1.54],6:[381,267,1.7],7:[881,271,1.84],8:[380,251,2],9:[889,277,1.71],11:[871,254,2.08]})[n]||[640,360,1]
 a.camera(...cam,()=>{
 room();text(640,203,'BỘ QUỐC PHÒNG',24,W,295);let b=n===1?step(u,1.88):1,X=365-380*(1-b),tap=n===6?pulse(u-1.16,.25):0
 let y=540+(1-b)*8*wig(12)
 if(n===1){B(6,29,259,498,'#33272a',I);B(6,29,252*(1-.78*b),498,'#8d4c2d',I,5);gem(232-181*b,260,13)}
 farmer(X,y,1.12,1,{mouth:left?talk():n===9?-1:0,tilt:left?.09*wig(7):-.07,lean:left?10+5*wig(6):1,dip:left?4*wig(7):0,wide:n>=6&&n<=10,angry:n===6?.46:0,walk:b<1?.44*wig(12):0,hand:left?[70+20*wig(6),-126-39*wig(9)+42*tap]:[-70,-87],back:left?[116,-165+35*wig(6)]:[92,-85]})
 let idea=step(since('c9')-.15,.29),bb=n===10?step(u,.54):0
 man(2,905,529,1.16,-1,{tilt:n===7?-.17+.09*wig(5):.05*wig(4),mouth:rt?talk():0,smirk:n>=7?1:0,wide:n===7,lean:rt?5+5*wig(4):0,hand:n===7?[29,-189+6*wig(7)]:n===9||n===10?[96,-106-110*idea+12*wig(4)+bb*114]:[52,-107+7*wig(5)],back:rt?[119,-110+15*wig(7)]:[72,-94]})
 at(904,340,1,0,()=>P('M-13 2H9L4 15L9 54L-2 64L-12 51L-6 16Z',red,I,2))
 if(n===9&&idea>.3){for(let i=0;i<4;i++)at(762,260,1,i*.55-.6,()=>L(-32,0,-48-10*wig(10),0,'#ffe58a',6))}
 desk(487,431,640);paperStack(1009,410,7);paperStack(598,410,4);B(727,371,24,38,K,I);L(738,375,760,308,G,4)
 if(n===2)memo(635,331+370*(1-q(0,.4)),.94,-.12,'XIN CẤP SÚNG MÁY',q(.9,.2)>.6?'KHẨN':null)
 })
 if(n===3)tag('LỜI THOẠI HƯ CẤU')
 }else if(n===12){land();cameraMan(421+p*354,550+6*wig(13),1.29,1,.62*wig(12));dust(402+p*354,555,1,t)}
 else if(n<=14){land();for(let j=0;j<3;j++){let x=226+j*282+125*since('c13');x=x*.71;grunt(x,514+7*S(10*t+j),1.02,1,{walk:.53*S(10*t+j),tilt:.064*wig(6),back:[92,-140+18*wig(5)],hand:[30,-122],angle:-.51,prop:j===2?undefined:pt=>{gun(0,0,.6);return pt(0,0)}},j===2)}
 if(n===13)cameraMan(4+p*158,548+5*wig(16),.84,1,.56*wig(15))
 }else{board();for(let i=0;i<3;i++){let x=290+350*i;grunt(x,486,.89,1,{wide:p>.4,tilt:.1*S(t*4+i),mouth:p>.68?2:0},i===2)
 text(x,555,'> 6.000',42,red)
 for(let j=0;j<min(12,F(p*26));j++)bird(x-123+(j%6)*48,135+F(j/6)*58,.202,1,11,j+i)
 }}
}
function flash(x,y,s,ang){
 at(x,y,s,ang,()=>{P('M0 0L35 -22L31 -9L107 -2L38 9L49 27Z','#ffbd32','#e95918',3);P('M0 0L73 -1L21 6Z',W,null);L(123,1,480,1,'#ffe984',3)})
}
function scope(x,y,s){at(x,y,s,0,()=>{for(let j of [-1,1]){B(-20,-13+12*j,67,21,'#3f4741',K,3);B(31,-15+12*j,26,25,K);O(56,-3+12*j,7,12,'#559093',I,2);O(55,-7+12*j,2,5,W)}})}
function lookout(x,y,s,drop=0){
 grunt(x,y,s,1,{tilt:-.04+.04*wig(4),hand:[77,-225+drop*105],back:[113,-226+drop*102],prop:pt=>{scope(0,0,1);return pt(0,0)},wide:drop>.55,mouth:drop>.55?2:0},true)
}
if(h==='d'){
 let dam=n>9, burst=n===4&&u>.21&&u<1.16||n===15&&u>.42&&u<1.48
 let jam=n===17||n===18,err=since('d17'),hit=[.94,1.42,1.91,2.94,3.32,3.7].reduce((a,b)=>a+pulse(err-b+.07,.14),0)
 function team(){
 let kick=burst?A(S(t*28)):hit*.45,ang=n===7?.2*wig(7):-.023*kick
 grunt(443-10*kick,538,1,1,{lean:jam?12*wig(7):11,tilt:jam?.14*wig(8):ang,wide:jam||n>=19,mouth:jam?2:n===7?-1:0,smirk:n===14||n===15,hand:[54,-103-88*(n===18?1-hit:0)],back:[136,-99],angry:burst?.65:0})
 gun(579-8*kick,409+hit*4,1.09,ang,true)
 if(burst&&kick>.32)flash(839-8*kick,401,1,ang)
 if(jam)for(let i=0;i<3;i++){let f=(t*2.3+i*.3)%1;at(356+f*29,294+f*69,1,.62,()=>P('M0 -13Q-10 8 0 8Q11 8 0 -13','#74c8d5',I,1.5))}
 }
 if(n===1||n===3||n===10||n===12){land(dam?1:0);lookout(383,512,1.14,n===3?q(.44):0)
 grunt(152,560,.87,1,{hand:[66,-140+19*wig(4)],wide:n===12})
 for(let j=0;j<7;j++)bird(790+j*73+42*wig(1.5),391+j%3*32,.41, -1,5,j)
 for(let j=0;j<31;j++)grass(17+j*21,575,2.6+.83*H(j*17),'#73702e')
 if(n===1)tag('2 THÁNG 11');if(n===10)tag('4 THÁNG 11')
 }else if(n===2||n===11||n===13){
 land(dam?1:0)
 let scale=n===13?1.19:n===2?.8:.59
 for(let j=0;j<(n===11?30:11);j++)bird(130+(j%10)*132-50*p+H(j*7)*52,377+F(j/10)*61+S(j*42)*24,scale,-1,5,j)
 if(n===13)bird(720-161*p,554,1.35,-1,6,0)
 at(627+27*wig(2),342+11*wig(4),1,0,()=>{O(0,0,643,495,null,'#15191d',485);O(0,0,405,256,null,K,10);L(-105,0,105,0,K,2);L(0,-94,0,94,K,2);for(let i=-3;i<=3;i++)L(i*23,-6,i*23,6,K,2)})
 if(n!==13)text(640,56,n===2?'KHOẢNG 50 CON':'> 1.000 CON',31,W)
 }else if(n===5||n===6){land();flock(1280,398,.78,12,381,-1,70);flock(0,486,.84,12,471,1,49)
 let X=n===5?530+291*p:821+182*S(p*5)
 bird(X,553,1.29,n===5||p<.314||p>.943?1:-1,17);dust(X,552,1,t)
 }else if(n===8){board();text(640,113,'MỤC TIÊU DI ĐỘNG',47,jade)
 for(let i=0;i<3;i++){let x=640+350*(i-1)+70*S(4*t+i);O(x,330,139,139,null,red,4);O(x,330,97,97,null,red,4);O(x,330,40,40,red);bird(x,456,.91,i===1?-1:1,16,i)}
 L(640,500,640,549,I,6);gun(640,490,.86,.1*wig(6))
 }else if(n===9){land(1);carry(155+p*730,531+6*wig(13),.95,0,wig(13))}
 else if(n===20||n===21){let close=n===21;a.camera(close?650:640,close?363:360,close?2.15:1,()=>{land(1);grunt(183,525,1,1,{wide:1,tilt:.12*wig(3)});cameraMan(539,544,1.16,1,0,true);bird(923,545,1.14,-1,0,0,0,1)})}
 else{
 let zoom=n===14?1.92:n===17?1.68:n===18?1.42:n===7?1.37:1
 a.camera(zoom===1?640:n===14?484:554,n===14?293:zoom===1?360:333,zoom,()=>{
 land(dam?1:0);if(n===4||n===15||n===16||n===7)flock(880,419,.67,19,319,1,61)
 lookout(191,528,1,n>=16?1:0);team()
 if(n===19){cameraMan(928,530,1.01,-1,0,true);flock(0,572,1.11,12,668)}
 if(n===16)for(let j=0;j<6;j++)grass(900+j*58,522,2,'#9e6932')
 })
 }
}
function wheel(x,y,angle){
 at(x,y,1,angle,()=>{O(0,0,63,63,'#2a2828',I,5)
 for(let j=0;j<22;j++)at(0,0,1,j*T/22,()=>B(-5,-65,13,8,'#3a3935',I,1))
 O(0,0,44,44,'#a88f63',I,4);O(0,0,34,34,'#574937',I,3)
 for(let j=0;j<10;j++)at(0,0,1,j*T/10,()=>B(-4,-39,8,39,och,I,1))
 O(0,0,14,14,'#6a7162',I,3);O(0,0,7,7,G,I,2)})}
function truck(x,y,s,z,crash,park=false,load=0){
 let a0=max(0,crash),run=park?0:crash<0?1:max(0,1-a0*3),j=run*(S(z*12)+.6*S(z*23)),lift=-pulse(a0,.45)*58
 at(x,y,s,0,()=>{
 O(0,-3,354,17,'#351e192e')
 at(0,-84+12*j+lift,1,.056*j+.16*pulse(a0,.41),()=>{
 B(-327,-24,647,46,K,I,4);B(-315,-54,607,45,'#405446',I,5)
 B(14,-244,171,194,'#2e5b56',I,5);B(28,-226,143,119,'#b7d0bd',I,3)
 grunt(88,-76+4*j,.47,1,{hand:[91,-116+wig(17)*20],back:[120,-103],tilt:.14*j,wide:n>=8,mouth:n>=9?2:0})
 O(144,-110,24,23,null,I,5);L(131,-110,158,-111+wig(16)*18,I,4)
 B(13,-131,187,92,'#336862',I,4);B(25,-119,142,60,null,'#d5ac62',3);B(47,-114,24,6,I)
 B(0,-250,199,16,'#21423c',I,4);B(179,-153,142,126,'#486e5b',I,5)
 for(let i=0;i<7;i++)L(205+i*11,-126,205+i*11,-85,K,4)
 O(321,-110,14,20,'#ffec9d',I,4);B(294,-26,59,15,'#a99a75',I,3)
 if(!park){
 let kick=sinKick(z)*run,ga=-.21+.18*j+kick*.1
 if(crash<0)grunt(-199,-68-j*15,.79,1,{walk:.06,hand:[75,-99],back:[135,-131],tilt:-.15*j,wide:n>=4,smirk:n<4,mouth:n>=6?2:0})
 gun(-135,-190-10*j,.72,ga,true)
 if(kick>.42)flash(-135+175*H(ga),-195-10*j+175*S(ga),.91,ga)
 }
 for(let i=0;i<3;i++){B(-324,-104+i*26,335,25,'#955833',I,3);L(-316,-98+i*26,-3,-98+i*26,'#dda264',3)}
 for(let X of [-310,-176,-11]){B(X,-109,15,83,'#415143',I,2);for(let i of [0,1,2])O(X+8,-94+i*24,3,3,G)}
 for(let X of [-201,222])P('M'+(X-86)+' 17q86 -143 172 0l-16 7q-70 -116 -140 0Z','#314e45',I,4)
 })
 for(let X of [-201,222])wheel(X,-64+run*8*S(13*z+X)+lift*(X<0?1:0),run?z*11:0)
 if(crash>=0){
 let f=sat(a0/1.05),X=-199+766*ease(f),Y=-296-158*4*f*(1-f)+149*f
 at(X,Y,1,T*ease(f),()=>grunt(0,146,.77,1,{hand:[-110,-191],back:[119,-213],wide:1,mouth:2,tilt:.23*wig(7),dip:14*pulse(a0-1.06,.3)}))
 if(f>=.91)dust(552,-4,1,t)
 }
 if(run)dust(-260,-12,1.33,z)
 })
}
function sinKick(z){return (n===5||n===6)&&u>.27&&u<1.71?max(0,S(z*35)):0}
if(h==='e'){
 if(n===1){board()
 bird(963,493,1.21,-1,0,1,0,1)
 let X=258+369*step(u-1.15,1.46);gun(X,387,.95,-.03*wig(8),true)
 text(640,149,'PHƯƠNG ÁN MỚI',47,jade)
 let a=step(u-.43,.89);L(235,242,235+470*a,242,red,7);if(a>.96)P('M690 224L733 242L690 258Z',red,null)
 }else if(n===2){land(2);truck(861,516,.99,t,-1,true);let a=step(u,.98),lift=step(u-.38,1.16)
 for(let d of [-1,1])grunt(361+a*241+d*131,568,.82,-d,{walk:.4*wig(11)*(1-a),lean:12,hand:[39,-88-98*lift],back:[110,-76-104*lift],tilt:-.21*lift,angry:.6})
 gun(361+a*241,503-91*lift,.78,-.16*pulse(u,.97))
 }else if(n<=11){
 let z=since('e3'),impact=t-v('e10')-.83,freeze=impact>=0,xx=freeze?0:impact
 a.camera(n===5||n===6?366:n===7?979:640,n===5||n===6?340:360,n===5||n===6?1.43:n===7?1.64:n===8?1.07:1,()=>{
 land(2)
 for(let j=0;j<7;j++){let X=1460-((xx*330+j*295)%1900+1900)%1900;grass(X,446+j%3*42,1.63)}
 if(n<9&&n>3)for(let i=0;i<13;i++){let x=1350-((z*1020+i*377)%1500);L(x,107+(i%5)*102,x+45+H(i)*37,107+(i%5)*102,"#fff1c878",2)}
 if(n<9)for(let j=0;j<4;j++)bird(893+113*j+S(z*1.91+j)*60,404+j*45,.76+j*.08,1,19,j)
 let X=n<=3?126+352*p:450+67*S(xx*1.34)
 if(n>=9){X=428+105*step(impact+1,.97);fence(1284-434*step(impact+1,.92),531,.91,impact)}
 truck(X,548,.9,z,impact)
 if(n===9||n===10)bird(1390-since('e9')*439,578,1.12,-1,22,0)
 if(impact>0&&impact<1.3)dust(899,532,1.64,impact)
 })
 if(n===8||n===9||n===10||n===11)tag('TÌNH HUỐNG HƯ CẤU')
 }else if(n<=13){
 board();text(640,130,'SAU SÁU NGÀY',48,jade)
 for(let i=0;i<50;i++)if(since('e12')>.036*i)at(145+i%10*41,252+F(i/10)*47,1,.18,()=>{B(-9,-28,18,39,G,I,2);P('M-8 -28L0 -44L8 -28Z','#874126',I,1)})
 text(340,546,Math.floor(2500*step(since('e12'),2.05)).toLocaleString('vi-VN')+' VIÊN',41,red)
 if(n===13){bird(917,441,1.03,-1,0,1,0,1);text(917,546,'VÀI CHỤC CON?',40,red)}
 else grunt(914,534,1.08,-1,{wide:p>.64,tilt:.2*wig(3)})
 }else{land();fence(645,503,1.14,3);farmer(402,568,1.15,1,{wide:1,tilt:.17*q(.44,.61),mouth:-1});rabbit(737+200*p,549-37*A(wig(11)),1.24,t*11);bird(994,542,1.26,-1,0,1,0,1)}
}
function coin(x,y,s,turn=0){at(x,y,s,turn,()=>{O(0,0,49,49,'#c47e23',I,3);O(-3,-3,46,46,'#f8c658','#8c5420',3);O(-3,-3,38,38,null,'#b07a2e',2);text(-3,13,'1',48,'#a66419');for(let i=0;i<12;i++)O(40*H(i*PI/6)-3,40*S(i*PI/6)-3,2,2,W)})}
function news(x,y,s,theta){at(x,y,s,theta,()=>{B(-187,-231,404,482,'#35252638');B(-200,-240,400,474,paper,I,3);text(0,-181,'TIN MIỀN TÂY',43,I,353,'Georgia');L(-171,-166,171,-166,I,5)
 text(0,-125,'AI ĐÁNG NHẬN HUÂN CHƯƠNG?',21,red,360)
 B(-169,-108,338,251,'#e6cc99')
 bird(-14,120,.72,1,0,2,0,0,0,1)
 for(let j=0;j<4;j++)for(let a of [-167,9])L(a,164+j*15,a+149-(j%3)*12,164+j*15,'#9b8160',5)})}
function stamp(x,y,s){at(x,y,s,0,()=>{B(-59,-19,118,20,K,I,3);B(-48,-32,96,15,'#90472d',I);B(-16,-81,32,53,'#743024',I);O(0,-77,36,23,red,I,3)})}
if(h==='f'){
 if(n<4){
 let laugh=n===3?q(.61):0,z=step(since('f2'),.42)
 a.camera(n===2?634:640,n===2?339:360,n===2?1.33:1,()=>{
 room(true);text(640,202,'NGHỊ VIỆN',23,W,262)
 for(let j=0;j<2;j++){for(let b=0;b<6;b++){
 let x=109+b*213,y=401+162*j,d=b<3?1:-1
 if(j&&b===2)continue
 man([2,14,15,2,6,14,14,2,2,14,2,15][j*6+b],x,y+10*laugh*S(15*t+b),.64+j*.18,d,{tilt:.07*S(4*t+b)+laugh*.16,wide:n===2&&b%2===0,grin:laugh>.2,mouth:laugh>.2?1:0,hand:[40,-137+23*S(6*t+b)]})
 }desk(-14,357+j*163,1308)}
 man(2,519,567-z*92,.97,1,{mouth:n>1?talk():0,hand:[104,-130-z*56],back:[103,-122],prop:pt=>{news(103,-25,.6,.14*wig(7));return pt(0,0)}})
 desk(316,514,479)
 })
 }else if(n===4){board();news(638,338,1.15,-.11+.05*wig(4));for(let i=0;i<9;i++)at(640,337,1,i*T/9,()=>L(342,0,368+16*wig(8),0,red,5))}
 else if(n===5){land();carry(177+704*p,544+8*wig(11),1.06,0,wig(11));tag('GIỮA THÁNG 11')}
 else if(n===6||n===10||n===12){
 let x=n===12?step(u-.44,.28):0
 room()
 grunt(629,555,1.19,1,{tilt:.23+.04*wig(7),wide:n===10,hand:[36+29*wig(9),-154+34*x],back:[128,-126],prop:pt=>{if(n===12)stamp(0,60,.87);else{L(-15,-56,11,47,K,5);P('M12 47L5 39L11 37Z',G)}return pt(0,0)}},true)
 desk(164,445,946);for(let i=0;i<3;i++)paperStack(283+i*118,424,12+i*3+F(3*wig(4+i)))
 paperStack(989,423,15);B(602,416,230,16,paper,I,2)
 if(n===6)tag('THÁNG 12 • 1932')
 if(n===12&&x>.98)memo(650,332,.99+.06*pulse(u-.74,.24),-.07,'LỆNH ĐIỀU ĐỘNG','RÚT QUÂN')
 }else if(n<10){
 board();text(640,119,'BÁO CÁO CUỐI CHIẾN DỊCH',40,jade)
 L(638,153,638,447,'#bb976e',2)
 for(let i=0;i<6;i++)at(225+i*52,279,step(since('f7')-.12*i,.32)*1.29+.001,-.08,()=>{B(-13,-42,26,76,G,I,2);P('M-12 -42Q0 -88 12 -42Z','#a05229',I,2);B(-16,26,32,9,'#bd7a3d',I,2)})
 text(350,414,F(9860*step(since('f7'),1.22)).toLocaleString('vi-VN')+' viên đạn',46,red)
 if(n>7){bird(938,331,.65,-1,0,0,0,1);text(936,414,F(986*step(since('f8'),1.13))+' con',46,jade)}
 if(n===9){let d=q(.26,.48);at(640,530,.9+.1*d+.08*pulse(u-.52,.35),-.025,()=>{B(-331,-56,662,93,jade);text(0,7,'10 VIÊN CHO 1 CON',49,W,610)})}
 }else if(n===11){land();for(let j=0;j<9;j++)bird(j*155+60,403+j%2*95,1,1,0,j,0,1,0,1);bird(636,586,1.5,1,0,4,0,1,0,1)}
 else if(n<16){
 board();farmer(326,533,1.13,1,{smirk:1,hand:[109,-115+12*wig(5)],back:[111,-84],prop:pt=>{coin(0,0,.72,wig(5)*.17);return pt(0,0)}})
 text(864,174,'TIỀN THƯỞNG',43,jade)
 if(n>=14)text(865,238,'6 THÁNG  •  1934',32,red)
 let z=since('f13')
 for(let i=0;i<min(20,F(z*4));i++){let b=step(z-i*.23,.35);coin(660+(i%5)*101,473-F(i/5)*49-383*(1-b),.66,.16*H(i+z*2))}
 if(n===15)text(862,562,F(57034*q(.08,1.1)).toLocaleString('vi-VN')+' lượt',50,red)
 }else if(n===16||n===17){land();farmer(307,540,1.11,1,{tilt:.1*wig(4),hand:[89,-130+15*wig(6)],prop:pt=>{coin(0,0,.48);return pt(0,0)}});bird(984,544,1.29,-1,0,1,0,step(since('f17'),.4))
 gun(636,466+40*step(since('f17'),.73),.83,.13*step(since('f17'),.57),true)
 }else{
 board();let z=t-c.end-.07,b=sat(1+z/.76),y=95+337*b*b-(z>0?A(S(11*z))*93*Math.exp(-3.6*z):0)
 O(640,501,68,9,'#38252433');coin(640,y,1.42,7*(b-1)+.4*wig(9)*(1-step(z,.56)))
 if(z>0)for(let j=0;j<8;j++)at(640,423,1,j*T/8,()=>L(100,0,103+41*pulse(z,.68),0,och,4))
 if(z>.25)text(640,202,'CUỘC CHIẾN ĐÀ ĐIỂU',45,jade)
 slip(step(z-.94,.62),()=>B(0,0,1280,720,'#141e23'))
 }
}
}

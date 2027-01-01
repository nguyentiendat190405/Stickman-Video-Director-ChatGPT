// Authored choreography. All actors, expressions, hands, cloth and ink are native.
module.exports=({d,actor,ink,tall},t)=>{
 if(!tall)throw Error('Portrait board only')
 const {g,at,R,O,L,P,grad,glow,spot}=d,{sin,cos,ease:E}=ink
 const c=require('./cues.json'),hit=c[2].start+.82,smile=c[4].start,flip=c[6].start
 const u=t-hit,z=t-flip,look=E(hit+.7,hit+1.12,t),open=E(flip-.48,flip+.14,t)
 const blink=k=>Math.pow(Math.max(0,cos(t*2.06+k)),138)
 function coin(x,y,s,rot){
 at(x,y,.1*sin(t*5),s,()=>{
 const r=Math.max(.045,Math.abs(cos(rot)))
 O(0,3,28,25*r+1,'#9b5722','#321d17',1.6)
 at(0,0,0,1,()=>{O(0,0,28,25,grad(-16,-20,16,19,'#fff1a3','#e5a136','#ffdf79'),'#5c3519',1.7);O(0,0,23,21,null,'#b67a24',1.6)
 P('M-14 -7 L-6 -1 L0 -11 L7 -1 L14 -7 L11 7 H-11Z','#855121',null);L([-10,10,10,10],'#865322',2)},r)
 glow(-14,-13*r,17,'#ffe39f66')
 })
 }
 let view=t<2.23?[235,423,1.03+.047*t]:t<3.61?[406,357,1.57+.12*(t-2.23)]:t<hit+.55?[263,486,1.3+.36*(t-3.61)]:t<smile-.1?[134,367,1.61+.09*u]:t<flip-.39?[403,350,1.67+.08*(t-smile)]:z<1.66?[262,534,3.07+.31*z]:[251,450,1.15]
 at(270,444,0,view[2],()=>{
 g.translate(-view[0],-view[1])
 R(-500,-500,1600,2100,grad(0,10,0,800,'#0a131d','#263846','#10131d'),null)
 R(-24,16,307,505,grad(0,0,0,501,'#08172d','#326378'),'#13121b',10)
 for(let i=0;i<16;i++){let x=i*20-30,y=224+ink.noise(i)*160;R(x,y,21,320,'#172536',null);for(let j=0;j<5;j++)R(x+3,y+10+j*25,5,9,j%3?'#ffb74e60':'#456479',null)}
 for(let j=0;j<19;j++)L([-30,j*23+30,297,j*23-12],'#0a1927b0',8)
 for(let i=0;i<5;i++)R(306+58*i,0,53,590,'#281f25','#171923',2)
 L([271,-20,271,149],'#0c0d14',5)
 P('M204 191 Q225 136 271 139 Q320 137 338 191Z','#35404a','#14141b',3)
 O(271,190,67,10,'#ffda85','#533b23',3);glow(270,203,176,'#ffbd5866')
 P('M207 191 L-54 650 H595 L334 191Z','#ffbc520e',null)
 let x=130+7*sin(t*1.6),y=362+3*cos(3*t)+8*E(0,.35,t)*(1-E(.42,.74,t)),s=1.48
 let lift=E(.3,.79,t)*(1-E(.8,1.44,t)),reach=E(3.6,hit,t)
 let hx=191+71*reach-93*open,hy=510-85*lift+25*reach-58*open+3*sin(t*12)*look
 actor(d,{x,y,s,turn:.43,gaze:look*.87+.05,down:.64-.55*look,tilt:.07*sin(t*2)-.14*look,blink:blink(.41),brow:u>0?-.6:.12,mouth:z>1?'shock':u>0?'hmm':'flat',outfit:'tux',style:'part',cel:true,hair:'#241c25',cloth:'#1b3042',skin:'#eeb57f',armR:[(hx-x)/s,(hy-y)/s,20,1],armL:[-44,137,-12],frontArm:'R'})
 actor(d,{x:404+6*sin(2*t),y:350+3*sin(3*t),s:1.4,turn:-.52,gaze:-.7,down:.44-.39*E(5,6,t),tilt:-.12*E(6.8,7.4,t),blink:blink(1.75),brow:.2,mouth:t<smile?'flat':t<8.2?'smile':z<0?'talk':'grin',style:'bob',outfit:'tee',skin:'#ffd3a8',hair:'#3a1d29',cloth:'#8c2934',cel:true,armL:[-54,121,-17],armR:[44,146,18]})
 R(-340,555,1300,638,grad(0,555,0,840,'#305650','#0c242d','#091521'),'#24181b',5)
 L([-310,565,907,565],'#d4a55a',2)
 glow(262,553,197,'#ffc46838')
 if(t<.78)coin(hx,hy-17,.68,0)
 else if(t<hit){let a=(t-.78)/(hit-.78);coin(191+71*a,408+124*a-262*4*a*(1-a),.73,Math.PI*9*a)}
 else {coin(262,537-32*sin(Math.PI*E(.28,1.14,z)),.37+.63*open,Math.PI*(.46*(1-open)+E(.28,1.14,z)))}
 })
 R(0,0,540,960,spot(270,422,582,'#100e1500','#08102110','#050614c4'),null)
}

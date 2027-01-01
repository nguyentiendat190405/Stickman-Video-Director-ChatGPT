// A fictitious court. All drawing is through the original Deadpan History API.
module.exports=(a,t,{ratio})=>{
 if(ratio!=='9:16')throw Error('Reblock for wide')
 const {actor,box,oval,line,path,at,ink,grad,e,column,drape,crest,brass,cream,gem}=a
 const c=require('./cues.json'),beat=c[2].start+1.22,reveal=c[4].start
 const nod=Math.sin(Math.PI*e(beat-1.2,.56)),stamp=e(beat-.19,.19)-e(beat+.14,.39)
 const plea=e(c[3].start,.47),shock=e(reveal+.57,.18)
 let aim=t<2?[355,585,1+.04*t]:t<4.38?[178,517,1.54+.071*(t-2)]:t<6.64?[501,622,1.47+.055*(t-4.38)]:t<8.15?[522-35*plea,543+18*plea,1.54]:[351,640,1.06+.33*e(10.03,1.51)]
 a.camera(...aim,()=>{
 box(-700,-500,2400,2600,grad(0,0,0,1220,'#122231','#44706c','#193039'))
 for(let x=-180;x<=960;x+=135){box(x,-100,118,1010,'#153237','#c6955b',2);box(x+7,-86,104,985,'#31504b','#886844',2)}
 box(-600,855,2000,1200,grad(0,840,0,1270,'#b78456','#51313a'))
 for(let i=-10;i<11;i++) line(360+i*82,850,360+i*270,1440,'#562e27',2)
 for(let i=0;i<8;i++)line(-540,856+i*i*12,1400,856+i*i*12,'#542b26',2)
 column(26,858,1.91);column(699,858,1.91);crest(357,249,1.72);drape(-14,-11,1.39);drape(734,-11,-1.39)
 const royalX=165,dy=-19*shock,angle=-.10*e(2.05,.5)+.17*shock
 box(54,381,210,475,'#701b2d',brass,10)
 for(let x of [54,264]){box(x-10,338,19,518,brass,ink);gem(x,335,18)}
 actor(1,royalX,845,1.35,1,{tilt:angle,dip:dy,wide:shock,blink:t>1.49&&t<1.61,look:1-shock,dy:shock*10,mouth:t>2.2&&t<4?1:shock?-1:0,back:[119, -99-62*e(1.97,.33)+43*e(3.75,.47)]})
 at(royalX,845+1.35*(-240*1.05+dy-23),1.35,angle,()=>{
 path('M-62 -65L-74 -110L-35 -89L0 -126L36 -89L74 -110L62 -65Z',brass,ink,2);box(-63,-73,126,15,brass,ink);gem(0,-80,8)
 })
 const top=758
 box(346,748,163,10,cream,ink)
 const deskX=547
 function seal(pt){
 box(-9,-6,18,25,'#6f3424',ink);oval(0,-7,12,10,brass,ink)
 box(-26,14,52,14,brass,ink);box(-25,28,50,4,'#922c2c',ink);return pt(0,0)
 }
 actor(2,deskX,877,1.25,-1,{lean:9*nod+11*plea,tilt:.25*nod-.17*plea+.14*e(7.82,.55),dip:12*nod-15*plea+13*e(7.76,.45),look:.6-1.23*e(5,.22)+1.4*plea,blink:nod>.86||t>10.83&&t<10.96,mouth:t>6.85&&t<8.41?Math.max(0,Math.sin(22*t)):0,back:[102+29*plea,-175+39.8*stamp-54*plea+53*e(8,.44)],hand:[-77,-77-25*plea],prop:seal,grip:'back',angle:-.14*(1-stamp)})
 box(199,top,450,224,grad(0,top,0,980,'#995536','#4b2422'),ink,4)
 box(185,top,481,20,brass,ink,3)
 for(let j=0;j<4;j++){box(224+j*105,804,85,145,'#673528',brass,3);gem(266+j*105,877,10)}
 for(let i=0;i<3;i++){
 let q=e(reveal-.12+i*.26,.31)
 if(!q)continue
 at(466-(196-i*97)*q,761-74*Math.sin(q*Math.PI),q,.25*(1-q),()=>{
 box(-40,-28,80,105,cream,ink,2);box(-43,-32,86,7,brass,ink)
 for(let j=0;j<5;j++)line(-29,-10+j*10,23-j%2*14,-10+j*10,'#886755',2)
 oval(19,56,10,10,'#b7382b',ink);gem(19,56,4)
 })
 }
 })
}

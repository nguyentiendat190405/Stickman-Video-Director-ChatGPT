import numpy as np, soundfile as sf, json, re, os,glob,sys
from pathlib import Path
from difflib import SequenceMatcher
from scipy.signal import butter,sosfilt
rows=[l.split('|') for l in Path('story').read_text().strip().splitlines()]
hyp={}
for f in glob.glob('asr*.json'):
 for x in json.load(open(f)):hyp[x['k'],int(f[3])]=x['hyp']
def norm(x):return re.sub('[^a-zà-ỹ0-9]','',x.lower().replace('đ','d'))
def get(k,t,j):
 x=sf.read('takes/'+k+'-'+str(j)+'.wav')[0]
 score=SequenceMatcher(None,norm(hyp.get((k,j),'')),norm(t)).ratio()
 b=np.where(abs(x)>.003)[0];x=x[max(0,b[0]-650):b[-1]+1350]
 return score-.018*j-.05*abs(4.65-48000*len(t.split())/len(x)),j,x
def cap(t):
 for a,b in [('một nghìn chín trăm ba mươi hai','1932'),('một nghìn chín trăm ba mươi tư','1934'),('hai nghìn năm trăm','2.500'),('hai mươi nghìn','20.000'),('mười nghìn','10.000'),('chín nghìn tám trăm sáu mươi','9.860'),('Chín trăm tám mươi sáu','986'),('năm mươi bảy nghìn','57.000'),('ngày hai tháng mười một','ngày 2 tháng 11')]:t=t.replace(a,b)
 return t
Path('voice').mkdir(exist_ok=True)
cues=[];clock=.32;manual={'c9':5,'c10':5,'c11':5,'c7':5,'a1':0,'a2':0,'d15':0}
if Path('fix.json').exists():manual.update(json.load(open('fix.json')))
for idx,(k,p,t) in enumerate(rows):
 if k in manual:score,j,x=get(k,t,manual[k])
 else:score,j,x=max([get(k,t,j) for j in range(3) if (k,j) in hyp] or [get(k,t,0)])
 if len(sys.argv)>1 and k[0] not in sys.argv[1] and Path('cues.json').exists():
  old=json.load(open('cues.json'))[idx];score,j,x=get(k,t,old['take'])
 print(k,j,'%.2f'%score,hyp.get((k,j),''))
 x=sosfilt(butter(2,75,btype='highpass',fs=48000,output='sos'),x)
 x*=.133/np.sqrt(np.mean(x*x));x[:280]*=np.linspace(0,1,280);x[-450:]*=np.linspace(1,0,450)
 x=.96*np.tanh(x/.96)
 sf.write('voice/%02d.wav'%idx,x,48000)
 end=clock+len(x)/48000;pause=float(p)
 cues.append(dict(id=k,take=j,text=cap(t),start=round(clock,5),end=round(end,5),next=round(end+pause,5)))
 clock=end+pause
cues[-1]['next']=np.ceil(clock*2)/2
for h in 'abcdef':
 l=[c for c in cues if c['id'][0]==h];print(h,l[0]['start'],l[-1]['next'])
for f,o in [('cues',cues),('request',dict(ratio='16:9',style='B13',seconds=cues[-1]['next'],story=' '.join(c['text'] for c in cues))),('effects',[])]:
 Path(f+'.json').write_text(json.dumps(o,ensure_ascii=False,indent=2))

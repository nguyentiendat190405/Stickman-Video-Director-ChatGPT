import re, json, math, wave, array
from pathlib import Path
from timecode import save
profiles={'B11':('Hải Đăng',4.0,.32,'V5 V10 S1','dò xét','lật tình huống'),
          'B13':('Thiện Minh',4.4,.21,'V6 V9 S1','nghiêm trang','tỉnh bơ'),
          'B6':('Hải Đăng',4.6,.22,'V7 V12 S1','trò chuyện','phản ứng')}
def words(t):return re.findall(r'[^\W_]+',t.casefold())
def init(d,style,source):
 voice,rate,gap,refs,base,end=profiles[style]
 lines=[];plan=[]
 def split(t):
  w=t.split()
  while len(w)>15:
   cut=next((j for j in range(13,4,-1) if w[j-1].endswith((',',':',';','—'))),11)
   yield ' '.join(w[:cut]);w=w[cut:]
  if w:yield ' '.join(w)
 for line in source.splitlines():
  for phrase in re.split(r'(?<=[.!?…])\s+',line.strip()):
   for text in split(phrase):
    w=words(text)
    if not w:raise ValueError('Empty phrase')
    lines.append(dict(id='l%03d'%len(lines),at=0,latest_end=9,text=text))
    stress=next((a for a in ('chưa bao giờ','chỉ còn','không hề','hóa ra','chính','vẫn','chưa','nhưng','lại') if a in text.casefold().split() or ' '+a+' ' in ' '+text.lower()+' '),w[-1])
    suspense=text.endswith(('...','…'));q=text.endswith('?')
    plan.append(dict(accent=stress,intent='chờ' if suspense else 'nghi vấn' if q else base,
     pause=.54 if suspense else .36 if q else .14 if text.endswith(',') else gap,rate=rate-(.5 if suspense else 0)))
 if not lines:raise ValueError('Missing story')
 if len(lines)>1:
  plan[-2]['pause']=max(plan[-2]['pause'],.48 if style=='B11' else .36)
  if plan[-1]['intent']==base:plan[-1]['intent']=end
 plan[-1]['pause']=.8;plan[-1]['rate']-=.45
 d.mkdir(parents=True,exist_ok=False)
 save(d/'story.json',dict(voices=[voice],lines=lines,refs=refs))
 (d/'script.txt').write_text(' '.join(x['text'] for x in lines))
 save(d/'direction.json',plan);(d/'style').write_text(style)
def rank(d):
 read=lambda f:json.loads((d/f).read_text())
 a=read('audition.json');p=read('direction.json');s=read('story.json')
 def rate(x,h):
  w=words(x['text']);target=words(h['accent']);ts=x['words']
  found=next((i for i in range(len(w)) if w[i:i+len(target)]==target),None)
  db=None
  if found!=None and len(ts)==len(w) and not x['errors']:
   with wave.open(str(d/'takes'/(x['take']+'.wav'))) as f:
    sr=f.getframerate();pcm=array.array('h',f.readframes(f.getnframes()))
   def energy(v):return sum(i*i for i in v)/max(len(v),1)+1
   part=pcm[int(sr*ts[found]['start']):int(sr*ts[found+len(target)-1]['end'])]
   if len(part)>sr*.06:db=round(10*math.log10(energy(part)/energy(pcm)),2)
  speed=len(w)/x['acoustic']['duration']
  x.update(accent_db=db,units_s=round(speed,2),cost=round(x['score']+2*abs(speed-h['rate'])+(.75 if db==None else min(3,abs(2-db)*.3)),3))
  return x
 def group(v):
  return [min((rate(x,h) for x in a['all_takes'] if x['line']==l['id'] and x['voice']==v and x['fit']),key=lambda r:r['cost']) for l,h in zip(s['lines'],p)]
 best=min(map(group,s['voices']),key=lambda g:sum(x['cost'] for x in g))
 for h,x in zip(p,best):
  h.update(take=x['take'].split('-',1)[1],listen=True,asr_edits=x['errors'])
 save(d/'direction.json',p);save(d/'rank.json',best)

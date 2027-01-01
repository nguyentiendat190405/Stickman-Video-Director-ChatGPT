import json,pathlib,re,unicodedata
p=pathlib.Path(__file__).resolve().parent
def tokens(s):
 # Normalize numbers before comparing, since ASR displays digits.
 table={0:'không',1:'một',2:'hai',3:'ba',4:'bốn',5:'năm',6:'sáu',7:'bảy',8:'tám',9:'chín',10:'mười',15:'mười lăm',20:'hai mươi',50:'năm mươi'}
 s=unicodedata.normalize('NFC',s.casefold())
 s=re.sub(r'(\d+)h(\d+)',r'\1 giờ \2',s)
 s=re.sub(r'\b\d+\b',lambda m:table.get(int(m[0]),m[0]),s)
 s=re.sub(r'\bhành lang bê\b','hành lang b',s)
 return re.findall(r'[^\W_]+',s)
def dist(a,b):
 v=list(range(len(b)+1))
 for i,x in enumerate(a,1):
  n=[i]
  for j,y in enumerate(b,1):n.append(min(n[-1]+1,v[j]+1,v[j-1]+(x!=y)))
  v=n
 return v[-1]
out={};selected={}
for role in ['N','M','H']:
 candidates=[]
 for folder in [role,role+'2']:
  d=p/folder
  if not (d/'rank.json').exists():continue
  a=json.loads((d/'audition.json').read_text());r=json.loads((d/'direction.json').read_text());l=json.loads((d/'story.json').read_text())['lines']
  picks=[]
  for line,plan in zip(l,r):
   opts=[x for x in a['all_takes'] if x['line']==line['id'] and x['fit']]
   for t in opts:
    er=dist(tokens(line['text']),tokens(t['transcript']))
    speed=len(tokens(line['text']))/t['acoustic']['duration']
    # exact words, then actual conversational pace and appropriate pitch range.
    t['normalizedErrors']=er
    t['qualityCost']=100*er+5*abs(speed-plan['rate'])+max(0,3-t['acoustic']['pitch_p90_p10_semitones'])*3+max(0,t['acoustic']['pitch_p90_p10_semitones']-14)
   best=min(opts,key=lambda x:x['qualityCost']);picks.append(best)
   plan['take']=best['take'].split('-',1)[1];plan['normalizedASRErrors']=best['normalizedErrors'];plan['asr_edits']=best['errors'];plan['listen']=False
  (d/'direction.json').write_text(json.dumps(r,ensure_ascii=False,indent=2))
  candidates.append(dict(folder=folder,voice=a['selected_voice'],errors=sum(x['normalizedErrors'] for x in picks),units=sum(len(tokens(x['text'])) for x in picks),cost=sum(x['qualityCost'] for x in picks),picks=picks))
 if not candidates:raise RuntimeError(role)
 best=min(candidates,key=lambda v:v['cost'])
 selected[role]=best['folder'];out[role]=candidates
 print(role,[(x['voice'],x['errors'],x['units']) for x in candidates],'=>',best['voice'])
(p/'voice-comparison.json').write_text(json.dumps(out,ensure_ascii=False,indent=2))
(p/'voices-selected.json').write_text(json.dumps(selected))

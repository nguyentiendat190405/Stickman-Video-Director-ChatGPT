import json,pathlib
p=pathlib.Path(__file__).parent
rows=[]
for i,l in enumerate((p/'dialogue.tsv').read_text().splitlines()):
 scene,role,rate,pause,accent,intent,text=l.split('\t')
 assert accent.casefold() in text.casefold(),text
 rows.append(dict(id=f'l{i:03d}',scene=int(scene),role=role,rate=float(rate),pause=float(pause),accent=accent,intent=intent,text=text))
(p/'dialogue.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2))
for role,preset in [('N','Hải Đăng'),('M','Thanh Bình'),('H','Thiện Minh')]:
 d=p/role;d.mkdir(exist_ok=True);lines=[r for r in rows if r['role']==role]
 def save(n,x):(d/n).write_text(json.dumps(x,ensure_ascii=False,indent=2))
 save('story.json',dict(voices=[preset],lines=[dict(id=r['id'],text=r['text'],at=0,latest_end=12) for r in lines],refs='B11 V5 V10 S1 S2 S7'))
 save('direction.json',[{k:r[k] for k in ['accent','intent','rate','pause']} for r in lines])
 (d/'style').write_text('B11')
 (d/'script.txt').write_text(' '.join(r['text'] for r in lines))
 print(role,preset,len(lines),sum(len(r['text'].split()) for r in lines))
print('total',sum(len(r['text'].split()) for r in rows),'units',len(rows))

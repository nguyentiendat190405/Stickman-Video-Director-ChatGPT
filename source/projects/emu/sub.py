import json,glob
from pathlib import Path
C=json.load(open('cues.json'))
def fmt(t):
 t=round(100*t);return f'{t//360000}:{t//6000%60:02d}:{t//100%60:02d}.{t%100:02d}'
head='''[Script Info]
ScriptType: v4.00+
PlayResX: 1920
PlayResY: 1080
WrapStyle: 2
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Narrator,Noto Sans,71,&H00E6F8FF,&H000000FF,&H00191213,&H600F0A14,-1,0,0,0,100,100,0,0,1,5,1.9,2,80,80,66,1
[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
'''
import subprocess as sp
from PIL import ImageFont
font=ImageFont.truetype(sp.check_output(['fc-match','-f','%{file}','Noto Sans:style=Bold']).decode(),56)
subs=[];srt=[];speech=[]
for j,c in enumerate(C):
 t=c['text'];k=c['id']
 lines=[t];w=t.split()
 if font.getlength(t)>1610:
  l=min(range(3,len(w)-2),key=lambda i:abs(len(t)/2-len(' '.join(w[:i])))-(9 if ',' in w[i-1] else 0))
  lines=[' '.join(w[:l]),' '.join(w[l:])]
 end=min(c['next']-.035,c['end']+.17)
 if k=="b1":lines=["Sau Thế chiến thứ nhất,","nhiều cựu binh Úc được cấp đất ở miền Tây."]
 if k=="d18":lines=["Trong lúc hai bên cùng tìm hiểu","xem chuyện gì vừa xảy ra,"]
 marker='{\\c&H93DAFF&}' if k in ('c4','c5','c6','c8') else '{\\c&HDDFFD0&}' if k in ('c7','c9','c10','c11') else ''
 subs.append('Dialogue: 0,'+fmt(c['start'])+','+fmt(end)+',Narrator,,0,0,0,,'+marker+'\\N'.join(lines))
 def stamp(t):return '0'+fmt(t).replace('.',',')+'0'
 srt.append(str(j+1)+'\n'+stamp(c['start'])+' --> '+stamp(end)+'\n'+'\n'.join(lines)+'\n')
 speech.append(dict(text=t,start=c['start'],stop=c['end'],voice=f'{j:02d}.wav',stop_sample=round(48000*c['end']),caption_end=end,lines=lines,fontSize=52,speed=1))
Path('final.srt').write_text('\n'.join(srt));Path('film.ass').write_text(head+'\n'.join(subs)+'\n')
Path('speech.json').write_text(json.dumps(speech,ensure_ascii=False))
Path('join.txt').write_text(''.join("file 'part"+h+"/picture.mp4'\n" for h in 'abcdef'))

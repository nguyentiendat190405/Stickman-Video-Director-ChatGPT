"""Independent verification for a Studio 62 film without the original example pack."""
import json,subprocess as sp,sys
from pathlib import Path
p=Path(sys.argv[1])
c=json.loads((p/'captions.json').read_text())
assert c and ' '.join(t['text'] for t in c)==(p/'story.txt').read_text().strip()
q=json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-of','json',p/'preview.mp4']))
video,audio=[next(x for x in q['streams'] if x['codec_type']==t) for t in ('video','audio')]
length=float(video['duration'])
assert abs(length-float(audio['duration']))<=.05
assert abs(length-json.loads((p/'project.json').read_text())['duration'])<=.05
end=0
for i,t in enumerate(c):
 assert end<=t['start']<t['end']<=length and t['text'].strip() and .1<t.get('y',.79)<.94,(i,t)
 end=t['end']
sp.run(['ffmpeg','-v','error','-xerror','-i',p/'preview.mp4','-f','null','-'],check=True)
report=dict(mode='portable',captions=len(c),seconds=length,frames=int(video['nb_frames']),visual_review='pending',reference_pack='not run')
(p/'portable-captions.json').write_text(json.dumps(report,indent=2))
print(report)

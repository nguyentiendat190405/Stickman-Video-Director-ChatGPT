import sys,os,json,shutil,hashlib,runpy,subprocess as sp
from pathlib import Path as P
cmd=runpy.run_path('../../netke')
cmd['guard']('B13')
c=json.load(open('cues.json'));r=json.load(open('request.json'))
off=[0]+[round(30*x['start']) for x in c if x['id'] in ['b1','c1','d1','e1','f1']]+[round(30*r['seconds'])]
s=sys.argv[1];i='abcdef'.index(s)
p=P('part'+s);p.mkdir(exist_ok=True)
a,b=off[i:i+2];r['seconds']=(b-a)/30
f=p/'scene.cjs';f.write_text(P('scene.cjs').read_text().replace('local+0','local+'+str(a/30+.00001)))
cmd['scene'](f,'B13',cmd['sha'](f))
shutil.copy('cues.json',p/'cues.json')
(p/'request.json').write_text(json.dumps(r))
sp.run([sys.executable,'../../vendor/scripts/b13/run.py','--project',str(p),'--output',str(p/'picture.mp4')],check=True)

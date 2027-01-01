"""Use only authorized local reference media. Refuse to overwrite modified files."""
from pathlib import Path
import os,json,hashlib,shutil
src=Path(os.environ.get('SVD_SOURCE','../drive-original/skills/directing-stickman-videos'))
for k,s in json.loads(Path('LOCK.json').read_text()).items():
    if not k.startswith('vendor/assets/b6/') or not k.endswith(('.mp4','.wav','.mp3')):continue
    p=Path(k)
    if p.is_file():continue
    q=src/p.relative_to('vendor')
    if not q.is_file():raise SystemExit('B6 needs local SVD_SOURCE with '+str(q))
    if hashlib.sha256(q.read_bytes()).hexdigest()!=s:raise SystemExit('Reference mismatch '+str(q))
    p.parent.mkdir(exist_ok=True,parents=True)
    shutil.copyfile(q,p)

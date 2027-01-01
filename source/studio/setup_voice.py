"""Restore the pinned speech runtime to a new Linux workspace or verify its weights."""
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import argparse,hashlib,json,subprocess,sys,zipfile
here=Path(__file__).resolve().parent
root=here.parent
voice=root/'voice'
ap=argparse.ArgumentParser()
ap.add_argument('--check',action='store_true')
args=ap.parse_args()
def run(*cmd):subprocess.run(cmd,check=True)
def digest(f):
    with open(f,'rb') as fd:return hashlib.file_digest(fd,'sha256').hexdigest()
def get(dest,url,sha):
    if dest.is_file():
        if digest(dest)!=sha:raise ValueError('Checksum mismatch '+str(dest))
        return
    if args.check:raise FileNotFoundError(dest)
    dest.parent.mkdir(parents=True,exist_ok=True)
    part=dest.with_name(dest.name+'.partial')
    run('curl','--proto','=https','-fsSL','--retry','2','--max-time','300',url,'-o',part)
    if digest(part)!=sha:raise ValueError('Download mismatch '+str(part))
    part.replace(dest)
def fetch_model(item):
    repo=item['repo'];ref=item['revision'];file=item['file']
    folder=voice/'cache'/('models--'+repo.replace('/','--'))
    get(folder/'snapshots'/ref/file,f'https://huggingface.co/{repo}/resolve/{ref}/{file}',item['sha256'])
    return (folder/'refs/main',ref)
if not args.check:
    revision='63aead5deb7b21c1301c6e4dcd6be1edf19a1bbb'
    archive=voice/'repo.zip'
    get(archive,'https://codeload.github.com/pnnbao97/VieNeu-TTS/zip/'+revision,'1566816954d8108bd61bf351457681676dd5da0c2391252d1c94961ea0a65075')
    source=voice/('VieNeu-TTS-'+revision)
    with zipfile.ZipFile(archive) as z:
        if not source.exists():z.extractall(voice)
        for obj in z.infolist():
            if not obj.is_dir() and z.read(obj)!=(voice/obj.filename).read_bytes():raise ValueError('SDK has changed')
    env=root/'env/voice'
    if not env.exists():run('uv','venv','--python','3.12',env)
    run('uv','pip','install','--python',env/'bin/python','-r',here/'requirements.lock',source)
    run('uv','pip','check','--python',env/'bin/python')
items=json.loads((here/'models.json').read_text())
with ThreadPoolExecutor(max_workers=4) as pool:refs=dict(pool.map(fetch_model,items))
for path,ref in refs.items():
    if not path.exists() and not args.check:
        path.parent.mkdir(parents=True,exist_ok=True);path.write_text(ref)
    if path.read_text().strip()!=ref:raise ValueError('Wrong revision '+str(path))
print(len(items),'model files verified')

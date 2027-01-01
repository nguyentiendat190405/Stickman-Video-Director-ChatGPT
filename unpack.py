"""Rebuild the distribution from GitHub ZIP without downloading any dependency."""
import hashlib, os, shutil, sys, tempfile, zipfile
from pathlib import Path
ROOT=Path(__file__).resolve().parent
TARGET=ROOT/'NetKe'
SHA256='ffe8c603a1fe2976ec51a7838a5dac7b8f8dbd37dc95f0afe8b7d89bcce1269a'
if TARGET.exists():sys.exit('NetKe already exists. Use a clean folder to avoid overwriting it.')
with tempfile.TemporaryDirectory(dir=ROOT) as tempdir:
    folder=Path(tempdir)
    archive=folder/'NetKe-0.8.zip'
    h=hashlib.sha256()
    with archive.open('wb') as out:
        for i in range(27):
            part=ROOT/'parts'/f'NetKe-0.8.zip.{i:02d}'
            block=part.read_bytes()
            h.update(block)
            out.write(block)
    if h.hexdigest()!=SHA256:sys.exit('Incomplete or modified package. Download all 27 parts.')
    with zipfile.ZipFile(archive) as z:
        for n in z.namelist():
            if not n.startswith('NetKe/') or (folder/'NetKe') not in (folder/n).resolve().parents:sys.exit(n)
        z.extractall(folder)
    for name in ['netke','install.sh','replay.sh']:
        (folder/'NetKe'/name).chmod(0o755)
    (folder/'NetKe').rename(TARGET)
print('Restored',TARGET,'— open NetKe/index.html or read NetKe/README.md')

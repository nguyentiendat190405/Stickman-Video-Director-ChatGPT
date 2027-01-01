"""Check a fresh distribution with standard Python (no network required)."""
from pathlib import Path
import sys,json,hashlib
ROOT=Path(__file__).resolve().parent
def checksum(p):
 h=hashlib.sha256()
 with p.open('rb') as f:
  for block in iter(lambda:f.read(1048576),b''):h.update(block)
 return h.hexdigest()
def inventory():
 m=json.loads((ROOT/'MANIFEST.json').read_text(encoding='utf-8'))
 for n,digest in m.items():
  p=ROOT/n
  if ROOT not in p.resolve().parents or p.is_symlink() or not p.is_file() or checksum(p)!=digest:raise SystemExit('File missing or modified: '+n)
 print('Verified',len(m),'files')
 return list(m)+['MANIFEST.json']
if __name__=='__main__': inventory()

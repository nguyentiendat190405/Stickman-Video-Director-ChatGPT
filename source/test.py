import runpy,sys,unittest,tempfile,subprocess,json,os
from pathlib import Path
from unittest.mock import patch
n=runpy.run_path('netke');globals().update({k:v for k,v in n.items() if not k.startswith('_')})
sys.path.insert(0,str(R/'studio'))
import timecode,flow
class QA(unittest.TestCase):
 def test_01_provenance(self):
  for s in ('B11','B13','B6'):guard(s)
 def test_02_modified_painter(self):
  m=read(R/'LOCK.json');m['vendor/scripts/b11/cast.cjs']='changed'
  with self.assertRaises(ValueError):guard('B11',m)
 def test_03_other_style(self):
  with self.assertRaises(ValueError):guard('B4')
 def test_04_scene(self):
  f=R/'projects/royal/film/scene.cjs'
  with self.assertRaises(ValueError):scene(f,'B11',sha(f))
  with self.assertRaises(ValueError):scene(f,'B13','unseen')
  with tempfile.TemporaryDirectory() as d:
   x=Path(d)/f.name;x.write_text(f.read_text()+'\ng.drawImage(m,0,0)')
   with self.assertRaises(ValueError):scene(x,'B13',sha(x))
 def test_05_script(self):
  with tempfile.TemporaryDirectory() as d:
   p=Path(d)/'new';flow.init(p,'B11','Có gì vậy?\nĐợi đã... Chính anh!')
   h=read(p/'direction.json');self.assertEqual(h[0]['intent'],'nghi vấn')
   self.assertGreater(h[1]['pause'],.4)
   self.assertEqual((p/'script.txt').read_text(),'Có gì vậy? Đợi đã... Chính anh!')
   (p/'script.txt').write_text('Sai')
   with self.assertRaisesRegex(ValueError,'Script changed'):timecode.clock(p,'B6')
 def verify(self,folder,s):
  d=R/'projects'/folder;p=d/'film';six=s=='B6';q=read(p/'qc.json');movie=p/q['file']
  self.assertEqual(q['sha256'],sha(movie));self.assertEqual(q['script'].strip(),(d/'script.txt').read_text().strip())
  self.assertLessEqual(q['drift_ms'],34);self.assertLessEqual(q['peak_db'],-1)
  self.assertTrue(-18<=q['lufs']<=-14);self.assertEqual(q['fps'],'30/1');self.assertEqual(q['channels'],2)
  self.assertEqual(q['frames'],420 if six else 360)
  self.assertEqual(q['dimensions'],[540,960] if six else [1080,1920])
  cues,clips,_=timecode.clock(d,'B6')
  self.assertEqual(cues,read(p/'timing.json')['cues'] if six else read(p/'cues.json'))
  f=p/('shots.json' if six else 'scene.cjs')
  if six:
   self.assertEqual(read(p/'preflight.json')['frames'],420)
   self.assertEqual(read(p/'cap.log')['media']['sha256'],sha(movie))
   self.assertEqual(read(p/'preview-review.json')['preview']['sha256'],sha(movie))
   self.assertEqual(' '.join(x['text'] for x in read(p/'captions.json')),q['script'].strip())
  else:
   scene(f,s,sha(R/'boards'/(s+'.cjs')))
   self.assertTrue(all(x['speed']==1 and x['stop']<=x['caption_end'] for x in read(p/'speech.json')))
   self.assertTrue(all(sha(f)==sha(p/'voice'/('%02d.wav'%i)) for i,f in enumerate(clips)))
   srt=' '.join(' '.join(x.splitlines()[2:]) for x in (p/'final.srt').read_text().strip().split('\n\n'))
   self.assertEqual(srt,q['script'].strip())
   native('verify','--project',p,'--style',s)
  print(s,'ASR differences %s/%s, check by ear'%(q['edits'],q['units']),flush=True)
 def test_06_B11(self):self.verify('B11','B11')
 def test_07_B13(self):self.verify('royal','B13')
 def test_08_B6(self):self.verify('B6','B6')
 def test_09_mix_binding(self):
  d=R/'projects/B6';p=d/'film';cues,clips,_=timecode.clock(d,'B6')
  self.assertEqual(read(p/'mix-lock.json'),dict(audio=sha(p/'mix.wav'),direction=sha(d/'direction.json'),takes=[sha(f) for f in clips]))
  for k,v in read(p/'preview.json')['inputs'].items():
   if (p/k).is_file():self.assertEqual(sha(p/k),v)
 def test_10_reject_changed_voice(self):
  import shutil
  with tempfile.TemporaryDirectory() as w:
   d=Path(w)/'story'
   shutil.copytree(R/'projects/B11',d,ignore=shutil.ignore_patterns('film'))
   i=read(d/'story.json')['lines'][0]['id'];k=read(d/'direction.json')[0]['take']
   (d/'takes'/(i+'-'+k+'.wav')).write_bytes(b'changed')
   with self.assertRaisesRegex(ValueError,'Stale audio'):timecode.clock(d,'B6')
 def test_11_context(self):
  for f in ['B11','royal','B6']:
   d=R/'projects'/f
   batches=read(d/'context.json')
   self.assertEqual(' '.join(b['target'] for b in batches),(d/'script.txt').read_text().strip())
   for b in batches:
    self.assertEqual(b['best']['edits'],min(t['edits'] for t in b['trials']))
    self.assertTrue(all(len(t['keys'])==len(b['best']['keys']) for t in b['trials']))
if __name__=='__main__':unittest.main(verbosity=2)

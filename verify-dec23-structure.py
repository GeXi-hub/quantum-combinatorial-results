#!/usr/bin/env python3
"""MIT, gexi 2026. Run exact restricted graph and support verification; Python 3.10+, g++ C++17."""
import argparse,json,hashlib,pathlib,tempfile,subprocess,shutil
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--module',choices=['unweighted','gf8','targets','all'],default='all');p.add_argument('--external-input',type=pathlib.Path,help='Separately obtained Pandya Appendix B source input (required for targets)');p.add_argument('--export',type=pathlib.Path,help='Write source files to a new directory without execution');a=p.parse_args()
modules=json.loads(pathlib.Path(__file__).with_name('dec23-structure-certificates.json').read_text())['packages']
def process(root,export=False):
 for k,files in modules.items():
  if a.module!='all' and k!=a.module:continue
  if k=='targets' and not a.external_input and not export:
   if a.module=='targets':raise SystemExit('targets requires --external-input; see proof note')
   print('targets skipped: separate external input required',flush=True);continue
  d=root/k;d.mkdir()
  for name,v in files.items():
   assert pathlib.Path(name).name==name
   b=v['text'].encode('utf-8');assert hashlib.sha256(b).hexdigest()==v['sha256'],name;(d/name).write_bytes(b)
  if k=='targets' and a.external_input:shutil.copyfile(a.external_input,d/'pandya-input.json')
  if export:print('Exported',k,flush=True);continue
  if k=='unweighted':
   subprocess.run(['python3','-B','check.py'],cwd=d,check=True)
   subprocess.run(['g++','-O3','-std=c++17','whole.cpp','-o','whole'],cwd=d,check=True)
   for f in sorted(d.glob('w*_*')):
    N,q=f.name[1:].split('_');got=subprocess.check_output(['./whole',N,q],cwd=d);assert got==f.read_bytes(),f.name;print(f.name,'PASS',flush=True)
  elif k=='gf8':subprocess.run(['sh','run.sh'],cwd=d,check=True)
  else:subprocess.run(['python3','-B','verify13.py'],cwd=d,check=True)
  print(k,'PASS',flush=True)
if a.export:
 a.export.mkdir(parents=True,exist_ok=False);process(a.export,True)
else:
 with tempfile.TemporaryDirectory(prefix='ame-structure-') as t:process(pathlib.Path(t))

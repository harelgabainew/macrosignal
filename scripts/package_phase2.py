"""Package a fresh self-contained release; verify every archived byte, without refits."""
import argparse
import hashlib
import json
import os
import re
import time
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
p = argparse.ArgumentParser()
p.add_argument('--destination', type=Path, default=ROOT/'tmp/phase2-package')
p.add_argument('--source-root', type=Path, default=ROOT, help='Optional validated staging checkout')
a = p.parse_args()
ROOT = a.source_root.resolve()
a.destination.mkdir(parents=True, exist_ok=True)
archive = a.destination/'MacroSignal_Submission.zip'
if archive.exists():
    raise SystemExit('Archive already exists. Use a new destination to preserve it.')
allowed = {'src','scripts','tests','config','docs','artifacts','data','frontend','report','analysis'}
top = {'README.md','pyproject.toml','requirements.txt','requirements.in','.gitignore','.gitattributes'}
skip = {'node_modules','__pycache__','.pytest_cache','test-results','.git'}
skip_names = {'frontend_test_results.json','package_manifest.json','package_receipt.json',
              'phase2_package_receipt.json','review_manifest.json','privacy_audit.json'}
raw_names = {'source_manifest.json','fred_md_2026-11.csv','official_appendix.zip',
             'FRED-MD_updated_appendix.csv','FRED-MD_updated_appendix.pdf',
             'FRED-MD_historic_appendix.csv','FRED-MD_historic_appendix.pdf'}

def include(path):
    rel = path.relative_to(ROOT)
    parts = rel.parts
    if any(s in skip or s.endswith('.egg-info') for s in parts): return False
    if path.name in skip_names or path.name.endswith('_log.txt'): return False
    if path.suffix in {'.pyc','.tsbuildinfo'}: return False
    if parts[0] == 'analysis' and parts[1] != 'phase2': return False
    # The complete static bundle lives once in dist; restore_frontend_cache.py
    # makes an exact copy for source rebuilding when requested.
    if parts[:3] == ('frontend','public','data'): return False
    if parts[:2] == ('data','raw') and path.name not in raw_names: return False
    if parts[0] == 'report' and re.search(r'_v\d+\.pptx$',path.name): return False
    return True

files = []
for name in sorted(allowed|top):
    path = ROOT/name
    if path.is_file(): files.append(path)
    elif path.is_dir():
        for folder,dirs,names in os.walk(path):
            dirs[:] = [d for d in dirs if d not in skip and not d.endswith('.egg-info')]
            files.extend(Path(folder)/n for n in names if include(Path(folder)/n))
files.sort(key=lambda f:f.relative_to(ROOT).as_posix())
private_prefix = str(Path.home()).replace('\\','/').lower()
for path in files:
    if path.suffix in {'.py','.md','.yaml','.json','.ts','.tsx','.mjs','.txt','.ps1'} and 'public' not in path.parts and 'dist' not in path.parts:
        value = re.sub(r'\\+','/',path.read_text(encoding='utf-8')).lower()
        assert private_prefix not in value, f'Personal local path in {path.relative_to(ROOT)}'
entries = []
start = time.perf_counter()
with zipfile.ZipFile(archive,'x',zipfile.ZIP_DEFLATED,compresslevel=6) as z:
    for i,path in enumerate(files):
        data = path.read_bytes()
        rel = path.relative_to(ROOT).as_posix()
        entries.append({'path':rel,'bytes':len(data),'sha256':hashlib.sha256(data).hexdigest()})
        z.writestr('macrosignal/'+rel,data)
        if i%2000==0: print(f'Packaged {i} of {len(files)} files',flush=True)
    manifest = {'format_version':3,'project':'MacroSignal final submission','files':entries,
                'excluded':'environments, installed dependencies, git internals, temporary drafts, duplicate frontend/public/data cache, old package receipts, raw execution logs and administrative audit material'}
    payload = json.dumps(manifest,indent=2).encode()
    z.writestr('macrosignal/docs/package_manifest.json',payload)
with zipfile.ZipFile(archive) as z:
    assert z.testzip() is None
    assert len(z.namelist()) == len(entries)+1
    for e in entries:
        data = z.read('macrosignal/'+e['path'])
        assert len(data)==e['bytes'] and hashlib.sha256(data).hexdigest()==e['sha256']
    names=set(z.namelist())
    for required in ['frontend/dist/index.html','frontend/dist/data/phase2.json',
                     'analysis/phase2/tables/comparisons.csv','report/demo_fallback.html',
                     'report/MacroSignal_Report.pdf','report/MacroSignal_Presentation.pptx',
                     'scripts/serve.py']:
        assert 'macrosignal/'+required in names, required
receipt = {'passed':True,'archive':archive.name,'archive_bytes':archive.stat().st_size,
           'archive_sha256':hashlib.sha256(archive.read_bytes()).hexdigest(),
           'files':len(entries)+1,'uncompressed_bytes':sum(e['bytes'] for e in entries)+len(payload),
           'all_member_hashes_verified':True,'elapsed_seconds':round(time.perf_counter()-start,2)}
(a.destination/'package_receipt.json').write_text(json.dumps(receipt,indent=2),encoding='utf-8')
print(json.dumps(receipt,indent=2))

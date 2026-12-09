"""Create a clean, hash-inventoried local coursework archive and verify every byte."""
import hashlib,json,re,zipfile,shutil,subprocess,time
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
destination=ROOT.parent/'submission';destination.mkdir(exist_ok=True)
archive=destination/'MacroSignal_Submission.zip'
if archive.exists():raise SystemExit('Submission ZIP already exists; preserve or rename it before a new release.')
allowed={'src','scripts','tests','config','docs','artifacts','data','frontend','report'}
top={'README.md','pyproject.toml','requirements.txt','requirements.in','.gitignore','.gitattributes'}
skip={'node_modules','__pycache__','.pytest_cache','test-results'}
raw_names={'source_manifest.json','fred_md_2026-11.csv','official_appendix.zip','FRED-MD_updated_appendix.csv','FRED-MD_updated_appendix.pdf','FRED-MD_historic_appendix.csv','FRED-MD_historic_appendix.pdf'}
def include(p):
    rel=p.relative_to(ROOT);parts=rel.parts
    if parts[0] not in allowed and str(rel) not in top:return False
    if any(x in skip or x.endswith('.egg-info') for x in parts):return False
    if p.suffix in ['.pyc','.tsbuildinfo']:return False
    if len(parts)>2 and parts[:2]==('data','raw') and p.name not in raw_names:return False
    if parts[0]=='report' and re.search(r'_v\d+\.pptx$',p.name):return False
    if p.name in ['frontend_test_results.json','package_manifest.json','package_receipt.json']:return False
    if p.name.endswith('_log.txt'):return False
    return True
files=[]
for name in sorted(allowed|top):
    p=ROOT/name
    if p.is_file():files.append(p)
    elif p.is_dir():
        # Avoid traversing dependency/environment directories altogether.
        import os
        for folder,dirs,names in os.walk(p):
            dirs[:]=[d for d in dirs if d not in skip and not d.endswith('.egg-info')]
            files.extend(Path(folder)/n for n in names if include(Path(folder)/n))
files=sorted(set(files),key=lambda p:p.relative_to(ROOT).as_posix())
for p in files:
    if p.suffix in {'.py','.md','.yaml','.json','.ts','.tsx','.mjs','.txt','.ps1'} and 'public' not in p.parts and 'dist' not in p.parts:
        text=p.read_text(encoding='utf-8')
        private_prefix=str(Path.home()).replace('\\','/').lower()
        assert private_prefix not in re.sub(r'\\+','/',text).lower(),f'Private path: {p.relative_to(ROOT)}'
entries=[];started=time.perf_counter()
with zipfile.ZipFile(archive,'x',compression=zipfile.ZIP_DEFLATED,compresslevel=6,allowZip64=True) as z:
    for i,p in enumerate(files):
        content=p.read_bytes();rel=p.relative_to(ROOT).as_posix()
        entries.append(dict(path=rel,bytes=len(content),sha256=hashlib.sha256(content).hexdigest()))
        z.writestr('macrosignal/'+rel,content)
        if i%2000==0:print('Packaged',i,'of',len(files),flush=True)
    manifest=dict(format_version=1,project='MacroSignal',files=entries,excluded='virtual environments, dependencies, git internals, temporary builds, transport retries, obsolete deck revisions and private-path logs')
    payload=json.dumps(manifest,indent=2).encode('utf-8');z.writestr('macrosignal/docs/package_manifest.json',payload)
(ROOT/'docs/package_manifest.json').write_bytes(payload)
with zipfile.ZipFile(archive) as z:
    assert z.testzip() is None
    assert len(z.namelist())==len(entries)+1
    for e in entries:
        content=z.read('macrosignal/'+e['path']);assert len(content)==e['bytes'] and hashlib.sha256(content).hexdigest()==e['sha256']
for name in ['MacroSignal_Report.pdf','MacroSignal_Report.md','MacroSignal_Presentation.pptx','MacroSignal_Slides.pdf','presentation_script.md']:
    shutil.copyfile(ROOT/'report'/name,destination/name)
shutil.copyfile(ROOT/'README.md',destination/'README.md')
receipt=dict(passed=True,archive=archive.name,archive_bytes=archive.stat().st_size,archive_sha256=hashlib.sha256(archive.read_bytes()).hexdigest(),files=len(entries)+1,uncompressed_bytes=sum(e['bytes'] for e in entries)+len(payload),all_member_hashes_verified=True,elapsed_seconds=round(time.perf_counter()-started,2))
(ROOT/'docs/package_receipt.json').write_text(json.dumps(receipt,indent=2),encoding='utf-8')
(destination/'package_receipt.json').write_text(json.dumps(receipt,indent=2),encoding='utf-8')
print(json.dumps(receipt,indent=2),flush=True)

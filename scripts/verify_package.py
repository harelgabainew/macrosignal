"""Verify the complete manifest and frozen inputs, then extract into a new directory."""
import argparse, hashlib, json, zipfile
from pathlib import Path
p=argparse.ArgumentParser()
p.add_argument('archive',type=Path)
p.add_argument('--extract',type=Path)
a=p.parse_args()
with zipfile.ZipFile(a.archive) as z:
    assert z.testzip() is None
    names=z.namelist()
    assert len(names)==len(set(names))
    for name in names:
        assert name.startswith('macrosignal/') and '..' not in Path(name).parts
    manifest=json.loads(z.read('macrosignal/docs/package_manifest.json'))
    assert len(manifest['files'])+1==len(names)
    for item in manifest['files']:
        data=z.read('macrosignal/'+item['path'])
        assert len(data)==item['bytes'] and hashlib.sha256(data).hexdigest()==item['sha256'],item['path']
    guards=json.loads(z.read('macrosignal/analysis/phase2/input_hashes.json'))
    for name,expected in guards.items():
        assert hashlib.sha256(z.read('macrosignal/'+name)).hexdigest()==expected,name
    if a.extract:
        assert not a.extract.exists(), 'Use a new extraction directory.'
        a.extract.mkdir(parents=True)
        z.extractall(a.extract)
print(json.dumps({'passed':True,'member_hashes':len(manifest['files']),
                  'protected_input_hashes':len(guards),'archive_sha256':hashlib.sha256(a.archive.read_bytes()).hexdigest(),
                  'extracted':bool(a.extract)},indent=2))

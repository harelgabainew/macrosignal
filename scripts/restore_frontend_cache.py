"""Copy the packaged static data to Vite's source cache without changing bytes."""
import hashlib,shutil
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
source=ROOT/'frontend/dist/data';target=ROOT/'frontend/public/data'
if not (source/'research.json').exists():raise SystemExit('No packaged data. For a Git clone, run export_frontend.py, compact_frontend.py and export_phase2.py instead.')
files=sorted(p for p in source.rglob('*') if p.is_file())
for p in files:
    dest=target/p.relative_to(source)
    if dest.exists() and dest.read_bytes()!=p.read_bytes():raise SystemExit(f'Existing source cache differs: {dest.relative_to(ROOT)}')
for p in files:
    dest=target/p.relative_to(source);dest.parent.mkdir(parents=True,exist_ok=True)
    if not dest.exists():shutil.copy2(p,dest)
    assert hashlib.sha256(dest.read_bytes()).digest()==hashlib.sha256(p.read_bytes()).digest()
print(f'PASS: {len(files)} static files copied or verified byte for byte. No fitting or numerical conversion.')

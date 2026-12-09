"""Create a separate cached-dependency environment and independently reproduce the run.

No source or result in the working project is overwritten. Logs and a portable
receipt are retained under docs; the temporary checkout is kept for inspection.
"""
import argparse, json, os, shutil, subprocess, sys, tempfile, time
from pathlib import Path
import pandas as pd

ROOT=Path(__file__).resolve().parents[1]
parser=argparse.ArgumentParser();parser.add_argument('--resume',type=Path);args=parser.parse_args()
stage=args.resume.resolve() if args.resume else Path(tempfile.mkdtemp(prefix='macrosignal-clean-'))
started=time.perf_counter()
if not args.resume:
    for name in ['src','tests','scripts','config','docs','data/processed']:
        shutil.copytree(ROOT/name,stage/name,ignore=shutil.ignore_patterns('__pycache__','*.egg-info','clean_run_*'))
    for name in ['pyproject.toml','requirements.txt','requirements.in']:
        shutil.copyfile(ROOT/name,stage/name)
    (stage/'data/raw').mkdir(parents=True)
    for name in ['source_manifest.json','fred_md_2026-11.csv','official_appendix.zip','FRED-MD_updated_appendix.csv']:
        shutil.copyfile(ROOT/'data/raw'/name,stage/'data/raw'/name)
    for name in ['development-final','macrosignal-202611-v1']:
        shutil.copytree(ROOT/'artifacts'/name,stage/'artifacts'/name)
    shutil.copyfile(ROOT/'artifacts/forecast_freeze.json',stage/'artifacts/forecast_freeze.json')
    # New artifact-parity tests exercise the actual browser cache as well.
    shutil.copytree(ROOT/'frontend/public',stage/'frontend/public')
print('Independent checkout:',stage,flush=True)
log=(ROOT/'docs/clean_run_log.txt').open('a' if args.resume else 'w',encoding='utf-8')
checkpoint=stage/'verification_commands.json'
commands=json.loads(checkpoint.read_text()) if args.resume and checkpoint.exists() else []
def run(args,cwd=stage):
    print('Running:', ' '.join(map(str,args)),flush=True)
    log.write('\n$ '+' '.join(map(str,args)).replace(str(stage),'<clean-checkout>')+'\n');log.flush()
    p=subprocess.run(list(map(str,args)),cwd=cwd,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True,encoding='utf-8',errors='replace')
    log.write(p.stdout.replace(str(stage),'<clean-checkout>').replace(str(ROOT),'<original-checkout>'));log.flush()
    commands.append(dict(command=[str(x).replace(str(stage),'<clean-checkout>') for x in args],exit_code=p.returncode))
    checkpoint.write_text(json.dumps(commands,indent=2),encoding='utf-8')
    print(p.stdout[-1800:],flush=True)
    p.check_returncode()
python=stage/('.venv/Scripts/python.exe' if os.name=='nt' else '.venv/bin/python')
if not args.resume:
    run(['uv','venv','--python',sys.executable,str(stage/'.venv')])
    run(['uv','pip','install','--offline','--link-mode','copy','--python',python,'-r','requirements.txt','-e','.'])
    run([python,'scripts/prepare.py'])
    run([python,'scripts/backtest.py','--run-id','clean-development','--split','development'])
    run([python,'scripts/evaluate.py','--run','clean-development'])
    run([python,'scripts/backtest.py','--run-id','clean-test','--split','test'])
    run([python,'scripts/evaluate.py','--run','clean-test','--development','clean-development'])
comparisons=[]
for original,replica in [('development-final','clean-development'),('macrosignal-202611-v1','clean-test')]:
    for filename in ['forecasts.csv','scored_forecasts.csv','metrics.csv','factor_fits.csv','factor_weights.csv','fit_diagnostics.csv','rolling_metrics.csv']:
        first=ROOT/'artifacts'/original/filename;second=stage/'artifacts'/replica/filename
        if not first.read_text().strip():
            assert not second.read_text().strip()
            comparisons.append(dict(run=original,file=filename,rows=0,passed=True,note='No development rolling table by design'))
            continue
        a=pd.read_csv(first);b=pd.read_csv(second)
        a=a.drop(columns=['run_id'],errors='ignore');b=b.drop(columns=['run_id'],errors='ignore')
        pd.testing.assert_frame_equal(a,b,check_exact=False,atol=1e-10,rtol=1e-12)
        comparisons.append(dict(run=original,file=filename,rows=len(a),passed=True))
run([python,'-m','pytest','-q'])
receipt=dict(passed=True,python=sys.version.split()[0],dependency_install='offline cache; independent virtual environment',source='pinned local bytes; no data or package download',numerical_tolerance=dict(atol=1e-10,rtol=1e-12),comparisons=comparisons,commands=commands,comparison_resumed=bool(args.resume),verification_stage_seconds=round(time.perf_counter()-started,2))
(ROOT/'docs/clean_run_receipt.json').write_text(json.dumps(receipt,indent=2),encoding='utf-8')
(ROOT/'tmp/clean_checkout.txt').write_text(str(stage),encoding='utf-8')
log.close()
print('PASS: independent full analysis matches all 14 saved tables.',flush=True)

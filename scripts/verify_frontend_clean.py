"""Build and exercise the UI in the independent clean checkout."""
import json,shutil,subprocess,os,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.stdout.reconfigure(encoding='utf-8')
stage=Path((ROOT/'tmp/clean_checkout.txt').read_text())
shutil.copytree(ROOT/'frontend',stage/'frontend',dirs_exist_ok=True,ignore=shutil.ignore_patterns('node_modules','dist','test-results','*.tsbuildinfo'))
(stage/'report/screenshots').mkdir(parents=True,exist_ok=True)
shutil.copyfile(ROOT/'tests/test_frontend_bundle.py',stage/'tests/test_frontend_bundle.py')
commands=[]
with (ROOT/'docs/clean_frontend_log.txt').open('w',encoding='utf-8') as log:
    for cmd,cwd in [(['npm.cmd' if os.name=='nt' else 'npm','ci','--offline','--no-audit','--no-fund'],stage/'frontend'),(['npm.cmd' if os.name=='nt' else 'npm','run','build'],stage/'frontend'),(['npm.cmd' if os.name=='nt' else 'npm','test'],stage/'frontend'),([str(stage/('.venv/Scripts/python.exe' if os.name=='nt' else '.venv/bin/python')),'-m','pytest','-q'],stage)]:
        print('Running clean:',cmd,flush=True)
        p=subprocess.run(cmd,cwd=cwd,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True,encoding='utf-8',errors='replace')
        safe=p.stdout.replace(str(stage),'<clean-checkout>');log.write(safe+'\n');log.flush();print(safe[-3000:],flush=True)
        commands.append(dict(command=[s.replace(str(stage),'<clean-checkout>') for s in cmd],exit_code=p.returncode));p.check_returncode()
shutil.copytree(stage/'frontend/dist',ROOT/'frontend/dist',dirs_exist_ok=True)
shutil.copytree(stage/'report/screenshots',ROOT/'report/screenshots',dirs_exist_ok=True)
result=json.loads((stage/'docs/frontend_test_results.json').read_text())
(ROOT/'docs/frontend_acceptance.json').write_text(json.dumps(dict(passed=True,stats=result['stats'],tests=[s['title'] for suite in result['suites'] for s in suite.get('specs',[])],browser='installed Microsoft Edge; Playwright; desktop and 390px mobile',clean_build=True,commands=commands),indent=2),encoding='utf-8')
print('PASS: clean frontend installed offline, built, tested; validated build copied to working demo.',flush=True)

"""Independent ledger checks for Phase II exports and delivered numerical exhibits."""
import argparse,hashlib,json,zipfile,re
from pathlib import Path
from xml.etree import ElementTree as E
import numpy as np
import pandas as pd

ROOT=Path(__file__).resolve().parents[1]
parser=argparse.ArgumentParser();parser.add_argument('--stage',choices=['frontend','presentation','report','all'],default='all');parser.add_argument('--directory',default='report');parser.add_argument('--deck',default='MacroSignal_Presentation.pptx');args=parser.parse_args()
out=ROOT/args.directory
f=pd.read_csv(ROOT/'artifacts/macrosignal-202611-v1/scored_forecasts.csv');f=f[f.split.eq('test')]
assert len(f)==34476 and f.origin.nunique()==221
guards=json.loads((ROOT/'analysis/phase2/input_hashes.json').read_text())
for name,h in guards.items():assert hashlib.sha256((ROOT/name).read_bytes()).hexdigest()==h,name
periods={'all':f,'2007-2009':f[f.origin.between('2007-01','2009-12')],'2010-2019':f[f.origin.between('2010-01','2019-12')],'2020-2021':f[f.origin.between('2020-01','2021-12')],'2022-onward':f[f.origin.ge('2022-01')]}
losses={}
for period,part in periods.items():
 for (target,h,model),rows in part.groupby(['target','horizon','model_id']):
  err=(rows.actual-rows.yhat).to_numpy()
  losses[target,h,model,period,'rmse']=float(np.sqrt(np.mean(err**2)))
  losses[target,h,model,period,'mae']=float(np.mean(np.abs(err)))
def loss(t,h,m,metric='rmse',period='all'):return losses[t,h,m,period,metric]
def skill(t,h,m,metric='rmse',bench='ar',period='all'):
 b=min(loss(t,h,'ar',metric,period),loss(t,h,'zero',metric,period)) if bench=='both' else loss(t,h,bench,metric,period)
 return 100*(1-loss(t,h,m,metric,period)/b)
bundle_path=next(p for p in [ROOT/'frontend/public/data/phase2.json',ROOT/'frontend/dist/data/phase2.json'] if p.exists())
bundle=json.loads(bundle_path.read_text())
table=bundle['tables']['comparisons'];records=[dict(zip(table['columns'],r)) for r in table['rows']]
for r in records:
 expected=skill(r['target'],r['horizon'],r['model_id'],r['metric'],r['benchmark'],r['period'])
 assert np.isclose(r['skill_pct'],expected,atol=1e-9),r
 assert np.isclose(r['model_loss'],loss(r['target'],r['horizon'],r['model_id'],r['metric'],r['period']),atol=1e-12)
tasks=[(t,h,f'domain_{g}') for t in ['INDPRO','CPIAUCSL','UNRATE'] for h in [1,3,6,12] for g in range(1,9)]
counts={metric:{b:sum(skill(t,h,m,metric,b)>0 for t,h,m in tasks) for b in ['ar','zero','both']} for metric in ['rmse','mae']}
assert counts=={'rmse':{'ar':48,'zero':32,'both':8},'mae':{'ar':34,'zero':50,'both':15}}
switches=sum(min(skill(t,h,m,period=p) for p in list(periods)[1:])<0<max(skill(t,h,m,period=p) for p in list(periods)[1:]) for t,h,m in tasks)
assert switches==89
assert sum(all(skill(t,h,m,bench='both',period=p)>0 for p in list(periods)[1:]) for t,h,m in tasks)==0
winners=[(t,h,m,skill(t,h,m,bench='both')) for t,h,m in tasks if skill(t,h,m,bench='both')>0]
assert all(t=='CPIAUCSL' for t,h,m,v in winners) and sum(v<1 for t,h,m,v in winners)==7
labor=f[(f.target=='UNRATE')&(f.horizon==12)&(f.model_id=='domain_2')]
episode=labor[labor.origin=='2020-04'].iloc[0]
share=float(100*(episode.actual-episode.yhat)**2/np.sum((labor.actual-labor.yhat)**2))
assert np.isclose(share,58.8691884254144)
claims={'counts':counts,'period_sign_switches':switches,'labor_unemployment_h12':{'mae':loss('UNRATE',12,'domain_2','mae'),'zero_mae':loss('UNRATE',12,'zero','mae'),'rmse':loss('UNRATE',12,'domain_2'),'zero_rmse':loss('UNRATE',12,'zero'),'mae_skill_zero':skill('UNRATE',12,'domain_2','mae','zero'),'rmse_skill_zero':skill('UNRATE',12,'domain_2','rmse','zero')},'april_2020':{'origin_rate':float(episode.y_origin),'predicted_change':float(episode.yhat),'realized_change':float(episode.actual),'predicted_rate':float(episode.y_origin+episode.yhat),'realized_rate':float(episode.y_origin+episode.actual),'absolute_error':float(abs(episode.actual-episode.yhat)),'sse_share_pct':share}}
receipt={'passed':True,'stage':args.stage,'protected_hashes':len(guards),'independent_comparison_rows':len(records),'claims':claims,'model_refits':0}
if args.stage in ['presentation','all']:
 ns={'a':'http://schemas.openxmlformats.org/drawingml/2006/main','c':'http://schemas.openxmlformats.org/drawingml/2006/chart'}
 with zipfile.ZipFile(out/args.deck) as z:
  texts=[' '.join(E.fromstring(z.read(f'ppt/slides/slide{i}.xml')).itertext()) for i in range(1,11)]
  assert not any('58.87' in x or '−8.7' in x or '-8.7' in x or 'recovery' in x.lower() for x in texts[:7])
  assert '58.87%' in texts[7] and '32.34' in texts[7]
  # Native heatmap: every CPI/horizon cell at displayed precision.
  cells=E.fromstring(z.read('ppt/slides/slide5.xml')).findall('.//a:tc',ns)
  values=[''.join(c.itertext()) for c in cells]
  for g in range(1,9):
   for j,h in enumerate([1,3,6,12]):assert f'{skill("CPIAUCSL",h,f"domain_{g}"):+.2f}' in values[g*5+j+1]
  expected=[[48,32,8],[loss('UNRATE',12,'domain_2','mae'),loss('UNRATE',12,'domain_2'),loss('UNRATE',12,'zero','mae'),loss('UNRATE',12,'zero')],[episode.yhat,float(f[(f.target=='UNRATE')&(f.horizon==12)&(f.model_id=='ar')&(f.origin=='2020-04')].yhat.iloc[0]),0,episode.actual],[skill('UNRATE',12,'global3',bench=b,period=p) for b in ['ar','both'] for p in list(periods)[1:]]]
  for i,exp in enumerate(expected,1):
   tree=E.fromstring(z.read(f'ppt/slides/charts/chart{i}.xml'))
   actual=[float(x.text) for x in tree.findall('.//c:val/c:numRef/c:numCache/c:pt/c:v',ns)]
   assert np.allclose(actual,exp,rtol=1e-12,atol=1e-12),(i,actual,exp)
  for i in range(1,11):assert 'Sources' in ''.join(E.fromstring(z.read(f'ppt/notesSlides/notesSlide{i}.xml')).itertext())
 scripts=json.loads((out/'slide_source.json').read_text(encoding='utf-8'))
 seconds=sum(s['seconds'] for s in scripts)
 words=sum(len(re.findall(r"\b[\w]+(?:[-'][\w]+)*\b",' '.join(s['cues']))) for s in scripts)
 assert len(scripts)==10 and 540<=seconds<=570 and 1000<=words<=1100
 assert not any('recovery' in ' '.join(s['cues']).lower() for s in scripts[:7])
 receipt.update(native_charts_verified=4,native_heatmap_cells_verified=32,slide_count=10,spoken_words=words,estimated_seconds=seconds,early_outcome_reveal=False)
if args.stage in ['report','all']:
 import fitz
 doc=fitz.open(out/'MacroSignal_Report.pdf');text='\n'.join(p.get_text() for p in doc)
 assert 5<=len(doc)<=20
 for phrase in ['48','8/96','89/96','58.87','32.3355','23.6355','6.1','revised','aggregate','AI','221','34,476']:
  assert phrase.lower() in text.lower(),phrase
 for t in ['INDPRO','CPIAUCSL','UNRATE']:
  for h in [1,3,6,12]:
   for model in ['ar','global3','zero']:assert f'{loss(t,h,model):.3f}' in doc[4].get_text()
 for t,h,model,v in winners:assert f'{v:+.4f}%' in doc[5].get_text()
 for t,h,model in [('INDPRO',3,'domain_4'),('INDPRO',6,'domain_4'),('UNRATE',6,'domain_2'),('UNRATE',12,'domain_2')]:
  for metric in ['mae','rmse']:assert f'{skill(t,h,model,metric,"zero"):+.2f}%' in doc[6].get_text()
 for period in list(periods)[1:]:
  for bench in ['ar','both']:assert f'{skill("UNRATE",12,"global3",bench=bench,period=period):+.2f}%' in doc[9].get_text()
 for origin,h in [('2022-02',12),('2008-10',1)]:
  for model in ['ar','zero','domain_3' if h==12 else 'domain_8']:
   r=f[(f.target=='CPIAUCSL')&(f.horizon==h)&(f.origin==origin)&(f.model_id==model)].iloc[0]
   for val in [r.yhat,r.actual,abs(r.actual-r.yhat)]:assert f'{val:.4f}' in doc[10].get_text()
 assert 'b(h)?' not in text and 'c(h)?' not in text
 for page in doc:
  assert all(w[0]>=40 and w[2]<=555 and w[1]>=35 and w[3]<=825 for w in page.get_text('words'))
 receipt['report_pages']=len(doc)
 receipt['report_tables_verified']=['36 absolute RMSE losses','8 CPI gains','8 reversal skills','8 period skills','18 CPI episode values']
for name in [args.deck,'MacroSignal_Report.pdf','MacroSignal_Slides.pdf','presentation_script.md']:
 if (out/name).exists():receipt.setdefault('artifact_sha256',{})[name]=hashlib.sha256((out/name).read_bytes()).hexdigest()
(ROOT/f'docs/phase2_{args.stage}_numeric_validation.json').write_text(json.dumps(receipt,indent=2)+'\n',encoding='utf-8',newline='\n')
print(json.dumps(receipt,indent=2))

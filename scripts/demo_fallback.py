"""Compact, account-free fallback for the slide-nine comparisons."""
import html,json
from pathlib import Path
import pandas as pd
ROOT=Path(__file__).resolve().parents[1]
rows=pd.read_csv(ROOT/'analysis/phase2/tables/comparisons.csv')
def row(model,benchmark):
    r=rows[(rows.target=='UNRATE')&(rows.horizon==12)&(rows.period=='2020-2021')&(rows.metric=='rmse')&(rows.model_id==model)&(rows.benchmark==benchmark)]
    assert len(r)==1
    return r.iloc[0]
items=[('1. Atlas: AR baseline',row('global3','ar')),('2. Atlas: both baselines',row('global3','both')),('3. Network: labor → unemployment',row('domain_2','both'))]
body=['<h1>One sample, two revealing comparisons</h1><p>Static fallback for slide nine. Unemployment · twelve months · RMSE · 2020–2021 forecast origins · 24 matched origins. These are cumulative changes in percentage points, evaluated using revised data.</p>']
for title,r in items:
    color='#126b87' if r.skill_pct>0 else '#ad4b22'
    end=275+float(r.skill_pct)*2
    body.append(f'<section><h2>{html.escape(title)}</h2><svg viewBox="0 0 650 90" role="img" aria-label="RMSE skill {r.skill_pct:+.4f} percent"><line x1="275" y1="8" x2="275" y2="62" stroke="#627984"/><rect x="{min(end,275):.6f}" y="18" width="{abs(end-275):.6f}" height="30" fill="{color}"/><text x="640" y="43" text-anchor="end" fill="{color}" font-size="26" font-weight="700">{r.skill_pct:+.2f}%</text><text x="14" y="82" font-size="14">Worse than comparator</text><text x="290" y="82" font-size="14">Better than comparator</text></svg><p><b>Model RMSE:</b> {r.model_loss:.4f} pp. <b>Comparator RMSE:</b> {r.benchmark_loss:.4f} pp. <b>Selected baseline:</b> {html.escape(r.benchmark_selected)}.</p>')
    body.append('<p>'+('Global3 beats AR in this period. Change only the comparator to test whether that gain survives a simpler baseline.' if r.benchmark=='ar' else 'The better baseline is zero change. Negative skill means higher loss than that baseline. The model, outcomes and dates remain unchanged.' if r.model_id=='global3' else 'Selecting the labor relationship updates the information set and supporting losses while retaining the horizon, metric, comparator and evaluation period. This link is predictive, not causal.')+'</p></section>')
body.append('<footer>Source: analysis/phase2/tables/comparisons.csv, frozen run macrosignal-202611-v1. Skill = 100 × (1 − model loss / comparator loss). Both selects the lower aggregate AR or zero-change loss on this sample. No per-observation oracle, significance claim or future-winner claim. OpenAI Codex assisted implementation, validation and drafting.</footer>')
doc='<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>MacroSignal static demonstration</title><style>body{font:18px/1.55 system-ui;color:#153443;background:#f7f8f6;max-width:1050px;margin:auto;padding:32px}h1{font-size:38px;line-height:1.2}h2{font-size:24px}section{background:white;padding:22px 28px;margin:22px 0;border:1px solid #c7d8d9;border-left:5px solid #126b87}svg{width:100%;max-width:780px}footer{font-size:13px;color:#4e6570}p{margin:12px 0}@media(max-width:600px){body{padding:16px;font-size:16px}h1{font-size:30px}section{padding:16px}}</style><main>'+''.join(body)+'</main></html>'
out=ROOT/'tmp/final-delivery/demo_fallback.html';out.parent.mkdir(parents=True,exist_ok=True);out.write_text(doc,encoding='utf-8')
print(json.dumps({'bytes':out.stat().st_size,'external_resources':0,'states':[{k:r[k].item() if hasattr(r[k],'item') else r[k] for k in ['model_id','benchmark','model_loss','benchmark_loss','skill_pct','n']} for _,r in items]}))

"""Publication figures drawn exclusively from the frozen run's artifacts."""
import json
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap,TwoSlopeNorm
from macrosignal.common import ROOT,GROUPS,TARGETS,write_json
run=ROOT/'artifacts/macrosignal-202611-v1';out=ROOT/'report/figures';out.mkdir(parents=True,exist_ok=True)
m=pd.read_csv(run/'metrics.csv');f=pd.read_csv(run/'scored_forecasts.csv');r=pd.read_csv(run/'rolling_metrics.csv')
allm=m.query("period=='all'");domain=allm[allm.model_id.str.startswith('domain_')]
limit=float(np.ceil(domain.skill_pct.abs().max()/5)*5)
cmap=LinearSegmentedColormap.from_list('signal',['#ad4b22','#faf8f2','#126b87'])
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'axes.spines.top':False,'axes.spines.right':False,'axes.titleweight':'bold','figure.facecolor':'white'})
for t in TARGETS:
    d=domain[domain.target==t].pivot(index='model_id',columns='horizon',values='skill_pct').reindex([f'domain_{g}' for g in range(1,9)])
    fig,ax=plt.subplots(figsize=(10,5.3),constrained_layout=True)
    im=ax.imshow(d,cmap=cmap,norm=TwoSlopeNorm(vmin=-limit,vcenter=0,vmax=limit),aspect='auto')
    ax.set_xticks(range(4),['1 month','3 months','6 months','12 months']);ax.set_yticks(range(8),list(GROUPS.values()));ax.set_title(TARGETS[t]['name']+' | domain forecast skill vs AR',loc='left',pad=16)
    for i in range(8):
        for j in range(4):
            v=d.iloc[i,j];ax.text(j,i,f'{v:+.1f}%',ha='center',va='center',color='white' if abs(v)>.55*limit else '#172b36',weight='bold')
    fig.colorbar(im,ax=ax,label='RMSE reduction vs AR (%)',shrink=.8)
    fig.set_layout_engine('constrained',rect=(0,.065,1,.935))
    fig.text(.01,.015,'221 matched origins, Jan 2007–Aug 2025 (5 rule-based exclusions); revised November 2026 snapshot',fontsize=8)
    fig.savefig(out/f'atlas_{t}.png',dpi=180);plt.close(fig)
fig,axes=plt.subplots(1,3,figsize=(12,4.2),constrained_layout=True)
for ax,t in zip(axes,TARGETS):
    for model,color in [('global3','#126b87'),('global1','#69a9b7'),('joint8','#ad4b22'),('zero','#77818b')]:
        s=allm.query('target==@t and model_id==@model').sort_values('horizon');ax.plot(s.horizon,s.skill_pct,'o-',label=model,color=color)
    ax.axhline(0,color='#263746',lw=.8);ax.set_xticks([1,3,6,12]);ax.set_title(TARGETS[t]['name']);ax.set_xlabel('Horizon (months)');ax.grid(alpha=.15)
axes[0].set_ylabel('RMSE skill vs AR (%)');axes[-1].legend(fontsize=8)
fig.savefig(out/'global_comparison.png',dpi=180);plt.close(fig)
fig,axes=plt.subplots(3,1,figsize=(11,7),sharex=True,constrained_layout=True)
for ax,t in zip(axes,TARGETS):
    for model,color in [('global3','#126b87'),('domain_6','#ad4b22')]:
        s=r.query('target==@t and horizon==12 and model_id==@model');ax.plot(pd.to_datetime(s.window_end),s.skill_pct,label=model,color=color)
    ax.axhline(0,color='#263746',lw=.8);ax.set_title(t+' | 12-month horizon');ax.set_ylabel('Skill (%)');ax.grid(alpha=.15)
axes[0].legend(ncol=2);axes[-1].set_xlabel('End of 36-origin retrospective window (not available in real time)')
fig.savefig(out/'rolling_skill.png',dpi=180);plt.close(fig)
episode=f.query("target=='UNRATE' and horizon==1 and model_id in ['ar','global3','zero'] and '2019-12'<=origin<='2020-12'")
fig,axes=plt.subplots(2,1,figsize=(11,6),sharex=True,constrained_layout=True)
for model,color in [('ar','#233746'),('global3','#126b87'),('zero','#ad4b22')]:
    s=episode.query('model_id==@model');dates=pd.to_datetime(s.origin)
    axes[0].plot(dates,s.yhat,'o-',label=model,color=color);axes[1].plot(dates,s.error,'o-',label=model,color=color)
actual=episode.query("model_id=='ar'");axes[0].plot(pd.to_datetime(actual.origin),actual.actual,'s--',color='#8b3d76',label='Actual next-month change')
axes[0].set_title('Unemployment | the 2020 shock and the forecasts that followed');axes[0].set_ylabel('Change (pp)');axes[0].legend(ncol=2)
axes[1].set_ylabel('Actual minus predicted (pp)');axes[1].set_xlabel('Forecast origin; horizon = 1 month');axes[1].axhline(0,color='#233746',lw=.8)
for ax in axes: ax.grid(alpha=.15)
fig.savefig(out/'failure_episode.png',dpi=180);plt.close(fig)
period=m.query("model_id=='global3' and horizon==12 and period!='all'")
fig,ax=plt.subplots(figsize=(11,4),constrained_layout=True)
for t,color in zip(TARGETS,['#126b87','#ad4b22','#8b3d76']):
    s=period.query('target==@t').set_index('period').reindex(['2007-2009','2010-2019','2020-2021','2022-onward']);ax.plot(range(4),s.skill_pct,'o-',label=t,color=color)
ax.set_xticks(range(4),['2007–09 (n=36)','2010–19 (n=120)','2020–21 (n=24)','2022+ (n=41)']);ax.axhline(0,color='#233746');ax.set_ylabel('Global3 RMSE skill vs AR (%)');ax.set_title('The same model behaves differently across origin periods');ax.legend();ax.grid(alpha=.15)
fig.savefig(out/'period_skill.png',dpi=180);plt.close(fig)
weights=pd.read_csv(run/'factor_weights.csv');fits=pd.read_csv(run/'factor_fits.csv')
fid='INDPRO_2019-03_6';w=weights.query('fit_id==@fid and component==1').copy();w['abs']=w.weight.abs();w=w.nlargest(10,'abs').sort_values('weight')
fig,ax=plt.subplots(figsize=(9,4.5),constrained_layout=True);ax.barh(w.series_id,w.weight,color=['#ad4b22' if a<0 else '#126b87' for a in w.weight]);ax.axvline(0,color='#233746');ax.set_xlabel('Eigenvector coefficient (signed weight)');ax.set_title('Interest / exchange factor | INDPRO, March 2020, h=12');fig.savefig(out/'factor_weights.png',dpi=180);plt.close(fig)
summary=dict(positive_domain_cells=int((domain.skill_pct>0).sum()),total_domain_cells=len(domain),atlas_limit=limit,best_domain=domain.loc[domain.skill_pct.idxmax()].to_dict(),worst_domain=domain.loc[domain.skill_pct.idxmin()].to_dict(),global3_positive_tasks=int((allm.query("model_id=='global3'").skill_pct>0).sum()),interval_coverage_range=[float(allm.interval_coverage.min()),float(allm.interval_coverage.max())],worst_ar_errors=f.query("split=='test' and model_id=='ar'").assign(abs_error=lambda x:x.error.abs()).nlargest(5,'abs_error')[['target','horizon','origin','yhat','actual','error']].to_dict('records'))
write_json(run/'results_summary.json',summary)
print(json.dumps(summary,indent=2))
print('Global3 period h12:',period[['target','period','n','rmse','skill_pct']].to_string(index=False))

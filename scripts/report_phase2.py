"""Generate editable Markdown and a paginated report from verified run data."""
import json,html
from pathlib import Path
import pandas as pd
from reportlab.platypus import SimpleDocTemplate,Paragraph,Spacer,PageBreak,Image,Table,TableStyle,KeepTogether
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet,ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from macrosignal.common import ROOT,GROUPS,TARGETS
run=ROOT/'artifacts/macrosignal-202611-v1';out=ROOT/'tmp/final-delivery';fig=out/'figures'
import shutil
out.mkdir(parents=True,exist_ok=True)
shutil.copytree(ROOT/'report/figures',fig,dirs_exist_ok=True)
shutil.copytree(ROOT/'analysis/phase2/figures',fig/'phase2',dirs_exist_ok=True)
m=pd.read_csv(run/'metrics.csv');f=pd.read_csv(run/'scored_forecasts.csv');cat=pd.read_csv(ROOT/'data/processed/series_catalog.csv');manifest=json.loads((run/'run_manifest.json').read_text())
allm=m.query("period=='all'")
def metric(t,h,model): return allm.query('target==@t and horizon==@h and model_id==@model').iloc[0]
font_dir=Path('C:/Windows/Fonts')
if (font_dir/'arial.ttf').exists():
    pdfmetrics.registerFont(TTFont('Report',str(font_dir/'arial.ttf')));pdfmetrics.registerFont(TTFont('ReportBold',str(font_dir/'arialbd.ttf')))
else:
    # Report generation remains portable without a system-specific required path.
    from matplotlib import font_manager
    pdfmetrics.registerFont(TTFont('Report',font_manager.findfont('DejaVu Sans')));pdfmetrics.registerFont(TTFont('ReportBold',font_manager.findfont(font_manager.FontProperties(family='DejaVu Sans',weight='bold'))))
pdfmetrics.registerFontFamily('Report',normal='Report',bold='ReportBold',italic='Report',boldItalic='ReportBold')
styles=getSampleStyleSheet()
styles.add(ParagraphStyle(name='Text',fontName='Report',fontSize=10.2,leading=15,spaceAfter=10,textColor=colors.HexColor('#263e4c')))
styles.add(ParagraphStyle(name='Heading',fontName='ReportBold',fontSize=22,leading=27,spaceAfter=16,textColor=colors.HexColor('#153443')))
styles.add(ParagraphStyle(name='Sub',fontName='ReportBold',fontSize=12,leading=17,spaceAfter=8,textColor=colors.HexColor('#126b87')))
styles.add(ParagraphStyle(name='CaptionText',fontName='Report',fontSize=8,leading=11,spaceAfter=10,textColor=colors.HexColor('#627984')))
styles.add(ParagraphStyle(name='Cell',fontName='Report',fontSize=8.3,leading=11,textColor=colors.HexColor('#263e4c')))
story=[];md=[];page_count=0
def page(title):
    global page_count
    if page_count: story.append(PageBreak())
    page_count+=1;story.append(Paragraph(html.escape(title),styles['Heading']));md.append('\n## '+title+'\n')
def p(text,style='Text'):
    story.append(Paragraph(text,styles[style]));md.append(text.replace('<b>','**').replace('</b>','**')+'\n')
def image(name,width=495,height=None,caption=''):
    from PIL import Image as PILImage
    path=fig/name
    with PILImage.open(path) as im: w,h=im.size
    max_height=height
    height=width*h/w
    if max_height and height>max_height:
        width*=max_height/height
        height=max_height
    story.append(Image(str(path),width=width,height=height));story.append(Spacer(1,7));md.append(f'![{caption}](figures/{name})\n')
    if caption:p(caption,'CaptionText')
def table(headers,rows,widths=None,padding=7):
    content=[[Paragraph(html.escape(str(v)),styles['Cell']) for v in row] for row in [headers]+rows]
    t=Table(content,colWidths=widths or [495/len(headers)]*len(headers),repeatRows=1,hAlign='LEFT')
    t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),colors.HexColor('#e8f0ee')),('VALIGN',(0,0),(-1,-1),'TOP'),('BOTTOMPADDING',(0,0),(-1,-1),padding),('TOPPADDING',(0,0),(-1,-1),padding),('LINEBELOW',(0,0),(-1,0),.7,colors.HexColor('#91afb2')),('LINEBELOW',(0,1),(-1,-1),.3,colors.HexColor('#dce4e4'))]))
    story.append(t);story.append(Spacer(1,12));md.extend(['| '+' | '.join(map(str,headers))+' |','| '+' | '.join(['---']*len(headers))+' |']+['| '+' | '.join(map(str,row))+' |' for row in rows]+[''])

page("When More Information Isn't Enough")
p('MacroSignal: Mapping Economic Predictive Information Across Time','Sub')
p('Gabai | CSCI E-116, Dynamic Modeling and Forecasting in Big Data<br/>Final project | 9 December 2026','CaptionText')
p('Executive summary','Sub')
p('Does observing more of the economy improve a forecast? MacroSignal tests whether principal components from eight economic domains reduce future forecast error beyond a target-only autoregression and a zero-change forecast. The answer depends on the benchmark, loss function, horizon and historical period.')
p('The frozen study uses the November 2026 FRED-MD vintage, three seasonally adjusted targets and direct horizons of 1, 3, 6 and 12 months. Every task uses the same 221 eligible test origins from January 2007 to August 2025. Its 13 fixed specifications produce 34,476 scored forecasts. Chronological scaling, PCA and regression respect outcome maturity. The Phase II extension analyzes saved predictions without fitting or selecting new models.')
table(['Discovery','Evidence'],[
['Benchmark sensitivity','48/96 domain comparisons beat AR on RMSE; 8/96 beat both AR and zero. All eight concern CPI, and seven gains are below 1%.'],
['Loss-function sensitivity','Five of twelve tasks change their top model between RMSE and MAE. Labor factors improve 12-month unemployment MAE by 2.86% versus zero but worsen RMSE by 40.01%.'],
['Concentrated forecast risk','The April 2020 labor/unemployment error is 32.3355 pp and accounts for 58.87% of that model\'s squared error over all 221 origins.'],
['Historical instability','89/96 AR-relative domain comparisons change sign across four origin periods. None beats both baselines in every period.']],[140,355])
p('<b>Conclusion.</b> The study establishes conditional predictive usefulness and exposes forecasting risk. It does not establish a generally superior future forecasting model. A React research application lets readers inspect the comparisons, factor definitions, rolling timing and selected historical failures without changing the primary sample.')
p('<b>Scope.</b> This is a revised-data pseudo-out-of-sample study. Publication lags and historical revisions are not reconstructed. Overlapping horizons and many correlated comparisons limit inference. Small gains are descriptive, and the network encodes predictive comparisons rather than causal relationships.')
p('Frozen run: macrosignal-202611-v1. Primary forecasts, scientific code, model specification and all 71 protected scientific input hashes remain unchanged.','CaptionText')

page('1. Motivation and forecasting targets')
p('The practical question is about information sets. For example, do financial conditions add predictive information about future production, and does a labor-market factor help more at one month than at twelve? A contemporary correlation cannot answer this because a predictor may add little beyond the target’s own recent changes.')
p('The design follows the principal-component forecasting tradition of Stock and Watson [2, 3]. A small number of factors summarizes a large correlated panel, after which a regression predicts a future outcome. Grouping predictors into official economic domains makes the comparisons easier to inspect. This is factor-augmented direct regression, rather than a full state-space dynamic factor model.')
table(['Outcome','Forecast quantity at origin t, horizon h','Units'],[
['Industrial production (INDPRO)','100 × ln(Y[t+h] / Y[t])','Cumulative log points (%)'],
['Consumer prices (CPIAUCSL)','100 × ln(Y[t+h] / Y[t])','Cumulative log points (%)'],
['Unemployment (UNRATE)','Y[t+h] − Y[t]','Percentage points']], [120,270,105])
p('These are changes across the entire horizon, not the growth rate in its terminal month. The price target uses the all-items seasonally adjusted CPI. Its 12-month log change approximates, but does not equal, the conventional percentage change. Production levels use 2022=100, CPI uses 1982–84=100, and unemployment is a percentage [4–6].')
p('For interpretation, a predicted log change g implies endpoint Y[t] × exp(g/100). An unemployment prediction d implies Y[t] + d. The application displays those endpoints and preserves statistically impossible predictions if any occur. No impossible point endpoints arose in this run.')
p('Each horizon has a separate fitted equation. Four horizon forecasts therefore represent four endpoints and do not define a coherent monthly path. The forecast laboratory shows endpoint points without inventing an intervening trajectory.')
p('Research questions','Sub')
p('The study compares global information with target history, maps differences among domains and horizons, examines predefined historical periods, and uses a fixed joint-domain model to explore combined information. Positive gains are hypotheses to test. Near-zero and negative results remain part of the answer.')

page('2. Data provenance and eligibility')
p('The official source supplied a November 2026 monthly CSV with 126 series and 814 calendar months, January 1959–October 2026 [1]. Its 671,600 unmodified bytes have SHA-256 78456359a2be3cf62ccfeb3a9283063fd0865c415a4d8f1b71ab7d70d617f947. The official updated appendix reconciles all codes and groups. One identifier differs only by capitalization: IPB51222S/IPB51222s.')
table(['Economic group','Raw series','Screened candidates'],[[GROUPS[g],int((cat.group==g).sum()),int(((cat.group==g)&cat.eligible).sum())] for g in range(1,9)],[330,75,90],padding=4)
p('Screening uses only 1980–1998 transformed data, requiring 90% finite observations and nonzero variance. ACOGNO fails at 35.96% coverage, leaving 125 candidates. Removing each exact target leaves 124 predictors per target. All groups retain at least four members. No mechanically identical target aliases appear in the documented catalog.')
image('missingness.png',width=495,height=242,caption='Figure 1. Missing values in the pinned panel and its recent edge. No interpolation or crisis deletion is applied. Source: official November 2026 FRED-MD snapshot.')
p('The raw panel has 964 missing cells and no duplicate or absent calendar months. CPI and unemployment each have one missing level. Transformations propagate gaps. The common scoring set excludes 2024-10, 2025-04, 2025-07, 2025-09 and 2025-10. These are rule-based exclusions, not error-based exclusions. September 2026 is the latest eligible prediction origin; October fails predictor coverage.','CaptionText')

page('3. Models and chronological safeguards')
p('Predictors follow all seven official FRED-MD transformations: level, first/second difference, log, first/second log difference, and the first difference of the proportional change. The index is continuous monthly before differencing. Nonpositive logs and zero denominators become missing with recorded reasons; none occurred in the retained real series. No winsorization or interpolation occurs.')
p('At origin t for horizon h, set cutoff c=t−h. Use transformed predictor rows from January 1980 through c to estimate means and population standard deviations. Fill missing predictors with their training means, then standardize. Full SVD extracts three global PCs or one PC per domain. A deterministic sign rule makes the largest absolute coefficient positive, breaking ties by sorted series ID.')
table(['Model','Regressors beyond intercept and six target-history values'],[
['AR','None. History is the current one-month change and five preceding changes.'],['Global3','First three PCs of all eligible predictors, excluding the target.'],['Domain 1–8','First PC of one official group, excluding the target where applicable.'],['Global1 / joint8','One global PC / eight separate domain PCs; fixed secondary comparisons.'],['Zero','Predict zero cumulative change; no coefficients estimated.']],[110,385])
p('All regressions within a fold use the same complete target-history/label rows, require at least 180 rows, and include an intercept. A supervised anchor s is allowed only if s+h ≤ t. Scaling and PCA end at c even when unlabeled predictor observations between c and t are available. The fitted transform projects the origin’s predictor values. Rank-deficient or nonfinite fits are rejected.')
p('<b>Example.</b> At origin December 2005 with h=12, PCA and supervised anchors stop in December 2004. The last training outcome ends in December 2005. The forecast outcome ends in December 2006 and is attached only after the prediction ledger is saved.')
p('Direct model: G(t,h) = a(h) + b(h)<super>T</super> R(t) + c(h)<super>T</super> F(t) + error. R(t) contains six target-history values; F(t) is the factor block. The AR model omits F(t).')
p('The implementation passes future-mutation tests: changing raw values after the origin cannot change its forecast. Mutating predictor rows after the PCA cutoff but before the origin cannot change fitted parameters. The origin’s legitimate inputs can change the prediction. Saved training-row hashes, fit IDs, rank and condition numbers make these checks auditable.')

page('4. Evaluation design and absolute errors')
p('Development uses January 2000–December 2005 origins, whose outcomes mature by December 2006. The frozen test begins in January 2007. Its nominal last origin is October 2025, twelve months before the latest common target observation. Five eligibility exclusions yield 221 matched origins ending August 2025. Every model/target/horizon uses these same primary dates.')
p('The held-out run contains 26,520 core predictions and 7,956 context-model predictions, plus 156 unscored latest projections. Sequential expanding-window refits may use earlier test outcomes once they mature. They never use outcomes after the current origin. The run completed in 38.59 seconds with zero invalid fits.')
p('For error e = actual − predicted, RMSE = sqrt(mean(e²)), MAE = mean(|e|), and bias = mean(e). For either loss L, skill = 100 × (1 − L_model/L_benchmark). Positive skill means lower selected loss. AR, zero and both-baseline results are reported separately. Signed changes make MAPE inappropriate. Raw errors in different target units are never averaged together.')
table(['Outcome','Horizon','AR RMSE','Global3 RMSE','Zero RMSE'],[[TARGETS[t]['name'],h,f'{metric(t,h,"ar").rmse:.3f}',f'{metric(t,h,"global3").rmse:.3f}',f'{metric(t,h,"zero").rmse:.3f}'] for t in TARGETS for h in [1,3,6,12]],[170,55,90,90,90])
p('Table 1. Full matched test, n=221 per cell. Production and CPI use cumulative log points; unemployment uses percentage points. Smaller is better. Complete MAE, bias, denominators, period dates and all model comparisons are available in metrics.csv.','CaptionText')
p('Zero change beats AR in all eight production/unemployment tasks and loses in all four CPI tasks. Positive skill against both means beating both baselines. Negative skill means losing to the better baseline, not necessarily both.')


phase=ROOT/'analysis/phase2';comparisons=pd.read_csv(phase/'tables/comparisons.csv')
def comparison(t,h,model,loss='rmse',benchmark='both',period='all'):
    return comparisons[(comparisons.target==t)&(comparisons.horizon==h)&(comparisons.model_id==model)&(comparisons.metric==loss)&(comparisons.benchmark==benchmark)&(comparisons.period==period)].iloc[0]

page('5. The benchmark changes the finding')
image('phase2/benchmark_sensitivity.png',width=495,height=215,caption='Figure 2. Positive domain comparisons among the same 96 tasks. Counts change with both the benchmark and loss function. Source: approved benchmark_counts.csv.')
p('Against AR, 48/96 domain comparisons reduce full-test RMSE. Against zero, 32/96 do. Against the lower aggregate loss of both, only 8/96 do. All eight concern CPI. Seven gains are below 1%, and the maximum is the one-month stock factor at 2.46%. Zero change outperforms every domain model for production and unemployment on full-test RMSE.')
winners=pd.read_csv(phase/'tables/rmse_both_winners.csv')
table(['CPI horizon','Domain','RMSE skill vs both'],[[int(r.horizon),GROUPS[int(r.model_id[-1])],f'{r.skill_pct:+.4f}%'] for r in winners.itertuples()],[90,285,120],padding=5)
p('The both-baseline comparator selects the smaller <b>aggregate</b> AR or zero loss within the same target, horizon, origin period and loss function. It never selects the smallest error separately for each observation. These 96 domain–target–horizon comparisons involve eight domains. The comparator is descriptive and retrospective, rather than a prospective model-selection rule.')
p('Under MAE, the both-baseline count rises to 15/96, with five comparisons for each target. Thus even the statement that only CPI benefits is conditional on the full-test RMSE definition. Multiple comparisons and small effects preclude a significance or future-superiority claim.')

page('6. MAE and RMSE can rank models differently')
image('phase2/metric_reversal.png',width=495,height=225,caption='Figure 3. The same 221 labor-factor unemployment forecasts, h=12, have lower MAE but higher RMSE than zero change. Error units are percentage points.')
p('Five of twelve tasks change their top-ranked model when switching loss. Four have zero change as the RMSE winner and a domain model as the MAE winner. The remaining switch is CPI at six months, from stock factors on RMSE to AR on MAE. The reversal does not require changing any prediction or evaluation date.')
table(['Task / domain','MAE skill vs zero','RMSE skill vs zero'],[[f'{TARGETS[t]["name"]}, h={h} / {g}',f'{comparison(t,h,model,"mae","zero").skill_pct:+.2f}%',f'{comparison(t,h,model,"rmse","zero").skill_pct:+.2f}%'] for t,h,model,g in [('INDPRO',3,'domain_4','consumption'),('INDPRO',6,'domain_4','consumption'),('UNRATE',6,'domain_2','labor'),('UNRATE',12,'domain_2','labor')]],[265,115,115])
p('For 12-month unemployment, labor MAE is 1.1776 versus 1.2122 pp for zero. Its RMSE is 2.8349 versus 2.0247 pp. Squaring errors gives a concentrated large miss much more influence. Lower MAE means lower average absolute loss; it does not establish that the model wins on most individual months.')
p('The original loss functions answer different practical questions. MAE gives errors linear weight, while RMSE emphasizes large misses. Reporting both exposes risk that a single performance ranking would hide. No preferred loss was chosen after seeing the results.')

page('7. April 2020: a missed unemployment recovery')
image('phase2/error_gap_origins.png',width=495,height=245,caption='Figure 4. Paired squared-error contributions, labor versus zero for unemployment h=12. April 2020 dominates the net disadvantage. Source: metric_error_contributions.csv.')
central=f[(f.target=='UNRATE')&(f.horizon==12)&(f.origin=='2020-04')]
table(['Recorded quantity','Value'],[['Origin rate','14.8%'],['Labor predicted change / implied rate','+23.6355 pp / 38.4355%'],['Realized change / rate at April 2021','-8.7000 pp / 6.1%'],['Absolute labor-model error','32.3355 pp'],['Share of full-test labor-model SSE','58.87%']],[250,245],padding=5)
p('The forecast extrapolates a further rise while the observed rate falls. Its error is actual minus forecast, -32.3355 pp. The model fit and PCA stop in April 2019, and its outcome ends in April 2021. Correct chronology does not protect a fixed linear specification from an extreme reversal.')
p('The origin contributes 111.47% of the net squared-error disadvantage relative to zero because other origins offset part of its excess error. That percentage has a different denominator from the 58.87% share of the labor model\'s total squared error. Neither calculation identifies a causal mechanism.')
p('Removing April 2020 alone would change zero-relative labor RMSE skill from -40.01% to +6.20%. This is explicitly <b>retrospective sensitivity analysis</b>. The full 221-origin score remains -40.01%, and the forecast is retained in the main results. The episode was selected after full-test inspection.')

page('8. Economic information across horizons')
image('phase2/horizon_atlas.png',width=495,height=318,caption='Figure 5. All targets, eight domains and four horizons on a common AR-relative RMSE skill scale. Negative and near-zero results remain visible. Source: horizon_patterns.csv.')
table(['Positive AR-relative domains','1 month','3 months','6 months','12 months'],[['Production',5,5,3,3],['Consumer prices',2,2,2,2],['Unemployment',6,8,5,5]],[215,70,70,70,70],padding=5)
p('The counts do not show a general increase in predictive usefulness at longer horizons. Production stock factors stay positive versus AR at every horizon, while labor factors stay negative. CPI stocks move from +2.46% at one month to -0.26% at twelve. No CPI domain is AR-positive at all four horizons.')
p('Global3 beats every domain for unemployment at 3, 6 and 12 months, yet its RMSE remains 20.25%, 22.41% and 19.96% higher than zero. For CPI it loses to every domain at every horizon. Global1, Global3 and joint8 each beat both baselines in 0/12 full-test RMSE tasks.')
p('Domain-model errors correlate strongly with AR errors (0.877 to 0.9998), indicating shared forecast failures in these specifications. That association cannot distinguish estimation noise, lag misspecification or redundant information. It does not show that a domain contains no economic information.')

page('9. Historical instability and rolling timing')
image('phase2/temporal_periods.png',width=495,height=220,caption='Figure 6. Global3 unemployment, h=12: RMSE skill varies jointly with comparator and origin period. Period counts are 36, 120, 24 and 41.')
p('89/96 domain comparisons switch the sign of AR-relative RMSE skill across the four predefined origin periods. Only the three-month unemployment/labor comparison improves on AR in every period. None improves on both baselines in all four. Unequal and sometimes small samples make these descriptive slices noisy.')
table(['Global3 unemployment h=12','n','Skill vs AR','Skill vs both'],[[period,comparison('UNRATE',12,'global3',period=period)['n'],f'{comparison("UNRATE",12,"global3",benchmark="ar",period=period).skill_pct:+.2f}%',f'{comparison("UNRATE",12,"global3",period=period).skill_pct:+.2f}%'] for period in ['2007-2009','2010-2019','2020-2021','2022-onward']],[235,45,105,110],padding=5)
p('The 36-origin rolling windows span 36-39 calendar months because the eligible test dates contain gaps. A window ending at origin December 2009 with h=12 is first evaluable in December 2010. The application offers both last-origin dating and first endpoint-mature dating, with an explicit as-of check.')
p('At April 2020, the latest endpoint-mature Global3 h=12 unemployment window ends April 2019 and has AR-relative RMSE skill +2.8558%. A retrospective window ending April 2020 has +0.8616%, but its final endpoint matures only in April 2021. Neither date convention reconstructs actual publication lags or historical vintages.')
p('Origin periods are not pure economic regimes: a long-horizon endpoint can cross a period boundary. Sign changes do not establish a formal structural break or a causal regime effect.')

page('10. Favorable episodes and influence diagnostics')
p('Favorable cases must be interpreted alongside failures. The application includes two verified CPI episodes with the selected factor, AR and zero on the same origin and endpoint. The selection is retrospective; the examples do not define a new test set.')
episodes=pd.read_csv(phase/'tables/historical_episodes.csv')
for origin,h,model,title in [('2022-02',12,'domain_3','February 2022 CPI / housing'),('2008-10',1,'domain_8','October 2008 CPI / stocks')]:
    q=episodes[(episodes.target=='CPIAUCSL')&(episodes.origin==origin)&(episodes.horizon==h)]
    p(title,'Sub')
    table(['Model','Predicted log change','Actual','Absolute error'],[[r.model_id,f'{r.predicted_change:.4f}',f'{r.realized_change:.4f}',f'{abs(r.error):.4f}'] for r in q.itertuples()],[125,140,100,130],padding=5)
p('In February 2022, housing predicts 5.179 log points versus 5.787 realized, with absolute error 0.608 compared with AR\'s 0.772. Its interval contains the outcome. In October 2008, stocks beat both individual baseline errors but still miss by 1.376 log points, and the interval misses the outcome. Relative improvement and absolute accuracy are different claims.')
p('Large-error concentration also affects the simple benchmark. The March 2020 zero-change forecast accounts for 84.63% of its one-month unemployment squared error. AR\'s largest CPI error has an origin in 2008 at every horizon. The evidence does not justify assigning every forecasting failure to COVID.')
p('Retrospective sensitivity, never primary scoring','Sub')
table(['Omission scenario','Both-baseline RMSE domain wins'],[['No omission: primary 221 origins','8/96'],['Omit April 2020 origin','17/96'],['Omit 2020-2021 origin block','30/96']],[320,175],padding=5)
p('Additional AR-ranked top-error omissions use a common remaining origin set across models within each task. They diagnose influence without replacing the primary result. Removing an origin block does not remove every long-horizon outcome spanning that economic episode.')

page('11. Factor interpretation and uncertainty')
image('factor_weights.png',width=495,height=250,caption='Figure 7. Ten largest absolute weights for the interest/exchange factor, production target, March 2020 origin, h=12. The saved fit ends March 2019. Source: factor_weights.csv, fit ID INDPRO_2019-03_6.')
p('Weights are signed eigenvector coefficients on standardized transformed inputs, not causal effects. Signs follow the deterministic orientation rule. A history shown in the inspector uses one exact set of means, standard deviations and weights. It does not concatenate differently rotated components. Missing predictor cells use that fit’s training mean, and the constituent table reports imputation counts.')
p('The empirical prediction interval adds the 10th and 90th percentiles of earlier matured errors to the point forecast. Calibration pools only the same model, target and horizon, requires at least 60 finite errors, and includes development and earlier test forecasts whose endpoints have matured. NumPy’s linear quantile method is fixed before held-out evaluation.')
table(['Outcome','AR coverage h=12','Global3 coverage h=12','Global3 mean width'],[[TARGETS[t]['name'],f'{metric(t,12,"ar").interval_coverage*100:.1f}%',f'{metric(t,12,"global3").interval_coverage*100:.1f}%',f'{metric(t,12,"global3").interval_mean_width:.3f}'] for t in TARGETS],[165,110,110,110])
p('Nominal coverage is 80%; each task has 221 calibrated test intervals. Widths use the target’s own change units and should not be compared across targets. Across all 156 tasks, observed coverage ranges 58.82–86.43%. These intervals have no guaranteed future coverage.','CaptionText')
p('Overlapping h-month outcomes induce dependent errors. The analysis therefore avoids independent-observation significance tests. No bootstrap or multiplicity-adjusted superiority claim is reported. Descriptive period and rolling diagnostics expose instability without tuning the held-out sample.')


refs=[
'[1] Federal Reserve Bank of St. Louis. FRED-MD and FRED-QD databases, November 2026 vintage and updated appendix. https://www.stlouisfed.org/research/economists/mccracken/fred-databases. Accessed 9 December 2026. McCracken, M.W. and Ng, S. (2015), FRED-MD: A Monthly Database for Macroeconomic Research, Working Paper 2015-012B. https://doi.org/10.20955/wp.2015.012.',
'[2] Stock, J.H. and Watson, M.W. (2002). Forecasting Using Principal Components from a Large Number of Predictors. JASA 97(460), 1167–1179. https://doi.org/10.1198/016214502388618960.',
'[3] Stock, J.H. and Watson, M.W. (2002). Macroeconomic Forecasting Using Diffusion Indexes. JBES 20(2), 147–162. https://doi.org/10.1198/073500102317351921.',
'[4–6] FRED series metadata: https://fred.stlouisfed.org/series/INDPRO; https://fred.stlouisfed.org/series/CPIAUCSL; https://fred.stlouisfed.org/series/UNRATE. Monthly, seasonally adjusted definitions and units verified 9 December 2026.',
'[7] William Yu. CSCI E-116 Final Project instructions, pp. 1–3, Fall 2026. The project follows Option B through an interactive forecasting product and reproducible code.',
'[8] MacroSignal frozen run macrosignal-202611-v1, experiment.yaml, source_manifest.json, forecasts.csv, metrics.csv and experiment journal. Pre-test code commit 1b248c57556c1e3f51ae4373e931e43fb871aa93.']

page('12. An interactive, reproducible investigation')
p('MacroSignal is a React/TypeScript research application that reads a static result bundle. It performs no runtime model fitting and requires no API, cloud account or FRED access. Its six linked views expose the unchanged forecast ledger and the approved analytical tables.')
table(['View','Evidence interaction'],[['Research Discoveries','Four findings open exact target, horizon, model, loss, comparator and period selections.'],['Predictive Atlas','RMSE/MAE and AR/zero/both controls update the heatmap, loss values, rankings, legend, explanation and CSV export.'],['Signal Network','Eight domains connect to three targets through measured skill. Negative and near-zero edges remain visible. Clicking a link opens evidence and linked views.'],['Forecast Laboratory','Selected model, AR and zero appear together with direct endpoints, actuals and empirical intervals. Rolling timing separates last origin from maturity.'],['Factor Inspector','Exact saved fit, constituent weights, training missingness and a consistent single-fit history.'],['Historical Replay','Concealed actuals, reveal control, April 2020 risk explanation and two qualified favorable CPI examples.']],[125,370])
p('Account-free launch','Sub')
p('Extract the submission, open a terminal in its macrosignal directory, and run <b>python scripts/serve.py</b>. Open http://127.0.0.1:4173. Python\'s standard library is sufficient for this built application. No npm install, model recomputation or personal login is required. The single-file report/demo_fallback.html and slide 9 provide static alternatives.')
p('Reproduction and verification','Sub')
p('The README separates application viewing, scientific source review and reproduction. After installing the pinned requirements and local package, <b>python scripts/reproduce_submission.py --output ../reproduction</b> reruns the fixed forecasting specification and Phase II analysis in isolated copies, compares their tables and preserves all submitted files. Saved-artifact verification runs tests without regenerating the experiment. The 71-file guard detects scientific changes.')
p('Thirty scientific and analysis tests and seventeen browser tests cover the views and interactions, including 360 sampled task/loss/benchmark/period selections, rolling maturity, repeated replay concealment, exports, exact factor navigation and offline mobile operation. Independent ledger calculations verify all 4,680 exported comparisons. Actual validation and clean-environment receipts are included under docs/.')
p('The application supports course Option B: AI assistance improves an inspectable forecasting product. Conventional models generate the forecasts. The presentation retains ten slides and 1,049 spoken words, with an estimated 550-second duration including pauses and the short demo. Timing awaits an actual presenter rehearsal.')

page('13. Conclusions, limits and implications')
p('More economic information helps conditionally in this fixed design. Benchmark sensitivity is the first qualification: many AR-relative gains disappear against zero change. Loss sensitivity is the second: a small improvement in average absolute error can coexist with much larger squared-error loss. Horizon and period differences further restrict any claim of stable usefulness.')
p('The April 2020 example makes that qualification concrete. The model\'s extrapolation of an exceptional shock produces a large miss despite correct chronological fitting. Keeping the observation reveals forecast risk. Deleting it would produce a more favorable score but a weaker account of what the model did.')
p('The product\'s value is evidential. A reader can ask which comparator produced a positive cell, whether it survives another loss or period, what information the factor summarizes, and which individual predictions contributed to the aggregate result. The network offers an entry point into those comparisons without claiming causal pathways.')
p('Limits of inference','Sub')
p('A single revised snapshot does not reconstruct historical data availability. Unmodeled publication lags and revisions may favor information sets relative to a genuine real-time experiment. Overlapping outcomes generate dependent errors, while the 96 domain comparisons are correlated and not multiplicity-adjusted. Period slices have unequal counts. The fixed lag and component choices are engineering defaults rather than optimal settings.')
p('Domain factors share the same target-history controls and may encode redundant variation. PCA weights and signs have no causal interpretation. Mean imputation, initial screening and common-origin eligibility define the tested information set. Undercoverage shows that empirical residual intervals do not guarantee nominal future performance. Post-inspection examples and omissions remain descriptive.')
p('What follows','Sub')
p('The study supports a map of conditional predictive usefulness, not selection of a generally superior future winner. A new investigation could reconstruct historical vintages and release calendars, test stronger or adaptive benchmarks and quantify uncertainty under an explicitly new evaluation. The current held-out sample should not be tuned repeatedly and then relabeled as fresh evidence.')
p('The frozen negative results are central to the contribution: global and joint factors do not beat both baselines in any full-test RMSE task, no domain comparison beats both in every historical period, and the horizon profiles show no universal increase in usefulness. Reproducibility makes these conclusions inspectable rather than merely rhetorical.')

page('14. References and AI acknowledgment')
for ref in refs:p(ref,'Text')
p('AI acknowledgment and originality','Sub')
p('The implementation and chronological forecasting analysis were developed for this course using the documented FRED-MD panel. No previously submitted analysis was reused. OpenAI Codex assisted coding, debugging, descriptive analysis, validation, visualization and report/deck drafting. The reported calculations trace to saved forecasts and independent checks. AI did not generate the economic forecasts.')
p('Evidence map','Sub')
p('The original forecast ledger and run manifest establish predictions and provenance. analysis/phase2/tables/ contains the approved benchmark, loss, horizon, period, rolling, influence and historical-episode evidence. docs/phase2_*_validation.json records delivery checks. The application exports the currently selected comparison and keeps the full sample intact.')

def chrome(canvas,doc):
    canvas.saveState();canvas.setStrokeColor(colors.HexColor('#c7d8d9'));canvas.line(50,42,545,42);canvas.setFont('Report',8);canvas.setFillColor(colors.HexColor('#73868e'));canvas.drawString(50,29,'MacroSignal / CSCI E-116 / November 2026 data vintage');canvas.drawRightString(545,29,str(doc.page));canvas.restoreState()
SimpleDocTemplate(str(out/'MacroSignal_Report.pdf'),pagesize=(595,842),rightMargin=50,leftMargin=50,topMargin=46,bottomMargin=62,title="MacroSignal: When More Information Isn't Enough",author='Gabai').build(story,onFirstPage=chrome,onLaterPages=chrome)
(out/'MacroSignal_Report.md').write_text('\n'.join(md),encoding='utf-8')
import fitz
doc=fitz.open(out/'MacroSignal_Report.pdf');render=ROOT/'tmp/report-final';render.mkdir(parents=True,exist_ok=True)
assert 5<=len(doc)<=20,len(doc)
for i,pg in enumerate(doc):pg.get_pixmap(matrix=fitz.Matrix(1.5,1.5)).save(str(render/f'page-{i+1:02}.png'))
print(json.dumps({'pages':len(doc),'planned_sections':page_count,'pdf_bytes':(out/'MacroSignal_Report.pdf').stat().st_size,'rendered_pages':len(doc)}))

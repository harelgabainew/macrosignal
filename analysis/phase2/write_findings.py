"""Build the review documents from executed analysis tables; no new experiments."""
from pathlib import Path
import json,base64,html,re
import pandas as pd
HERE=Path(__file__).resolve().parent
def read(n):return pd.read_csv(HERE/'tables'/f'{n}.csv')
def mt(headers,rows):return '\n'.join(['| '+' | '.join(headers)+' |','| '+' | '.join(['---']*len(headers))+' |']+['| '+' | '.join(map(str,r))+' |' for r in rows])
counts=read('benchmark_counts').query("period=='all'")
def count(metric,bm):return int(counts.query('metric==@metric and benchmark==@bm').positive.iloc[0])
reversals=read('metric_reversals');labor=reversals.query("target=='UNRATE' and horizon==12").iloc[0]
stability=read('period_stability');unstable=int(stability.query("metric=='rmse' and benchmark=='ar'").changes_sign.sum())
comparisons=read('comparisons');period=comparisons.query("target=='UNRATE' and horizon==12 and model_id=='global3' and metric=='rmse' and period!='all'")
both=read('rmse_both_winners');validation=json.loads((HERE/'validation.json').read_text())
bench_table=mt(['Loss','Beat AR','Beat zero change','Beat both baselines'],[[m.upper(),f'{count(m,"ar")}/96',f'{count(m,"zero")}/96',f'{count(m,"both")}/96'] for m in ['rmse','mae']])
reverse_table=mt(['Target','Horizon','Factor domain','MAE improvement vs zero','RMSE improvement vs zero'],[['Production' if r.target=='INDPRO' else 'Unemployment',str(r.horizon)+' months','Consumption / orders / inventories' if r.mae_winner=='domain_4' else 'Labor',f'{r.mae_skill_vs_zero_pct:+.2f}%',f'{r.rmse_skill_vs_zero_pct:+.2f}%'] for r in reversals.itertuples()])
period_rows=[]
for p in ['2007-2009','2010-2019','2020-2021','2022-onward']:
    q=period[period.period==p].set_index('benchmark');period_rows.append([p,int(q.loc['ar','n']),f"{q.loc['ar','skill_pct']:+.2f}%",f"{q.loc['both','skill_pct']:+.2f}%"])
period_table=mt(['Forecast-origin period','Origins','Skill vs AR','Skill vs both'],period_rows)
findings=f'''# MacroSignal: Phase II analytical findings

9 December 2026 · Saved-forecast investigation · Phases 0 and 1

**Research question:** Does more economic information improve forecasts, and under what conditions?

The frozen experiment supports a stronger story about **how forecasting conclusions depend on the benchmark, loss function and evaluation period**. It does not establish a generally superior factor model. The new evidence comes from the existing predictions; no models were retrained and no observations were removed from the original evaluation.

## Evidence and comparison rules

The study contains 126 source indicators, eight domains, three targets and four horizons. Every full-test task uses the same 221 eligible origins from January 2007 to August 2025: 34,476 forecasts from 13 model specifications. The 156 latest projections remain excluded. This analysis independently verified all 780 saved metric rows and all 29,016 saved rolling rows.

For error `actual − forecast`, RMSE is the square root of mean squared error and MAE is mean absolute error. Relative improvement is `100 × (1 − model loss / benchmark loss)`. **Both baselines** means the lower aggregate loss of AR and zero change within the same target, horizon, origin period and metric. It is a retrospective descriptive comparator, not an error-by-error oracle or a prospective model-selection rule. Raw errors are never pooled across different target units.

## Discovery 1: the benchmark changes the apparent benefit

{bench_table}

The brief's RMSE claim is verified: **{count('rmse','ar')}/96 becomes {count('rmse','both')}/96** when requiring improvement over both baselines. All eight remaining comparisons concern CPI. Their improvements range from {both.skill_pct.min():.3f}% to {both.skill_pct.max():.2f}%; seven are below 1%. The largest is the stock-market factor at one month. For production and unemployment, zero change beats every domain model on full-test RMSE.

**Interpretation.** An improvement over this fixed six-history-value AR specification can coexist with poorer performance than a simpler forecast. Changing to MAE produces 15 both-baseline domain wins, five for each target. The conclusion “only CPI benefits” therefore depends on choosing full-test RMSE.

**Limits.** These are 96 correlated, retrospective comparisons. Small positive values are not significance results or validated future choices. The zero-change result also does not demonstrate low operational risk.

**Visualization and future interaction.** Show the counts with a shared scale, then allow the reader to switch benchmark and metric while keeping the same dates. A first evidence destination would be CPI, one month, stock-market factors, full test, RMSE, both baselines. This control extension is proposed, not implemented.

![Benchmark and metric sensitivity across all 96 domain comparisons](figures/benchmark_sensitivity.png)

Evidence: [comparison counts](tables/benchmark_counts.csv), [counts by target](tables/benchmark_counts_by_target.csv), [eight RMSE comparisons](tables/rmse_both_winners.csv).

## Discovery 2: a model can win on MAE and lose badly on RMSE

Five of the twelve tasks change their top-ranked model between the two losses. Four have zero change as the RMSE winner and a domain model as the MAE winner:

{reverse_table}

For **12-month unemployment**, labor-factor MAE is {labor.model_mae:.3f} versus {labor.zero_mae:.3f} percentage points, but RMSE is {labor.model_rmse:.3f} versus {labor.zero_rmse:.3f}. April 2020 predicts **+23.636 pp**, while the realized change through April 2021 is **−8.700 pp**. Its −32.336 pp error contributes **{labor.top1_model_sse_share_pct:.2f}% of the model's total squared error**. It contributes 111.47% of the net squared-error disadvantage relative to zero because other origins offset part of that disadvantage.

**Interpretation.** The ranking reversal is empirically connected to concentrated large misses. Squaring gives those misses more influence. Removing April 2020 alone would change this model's RMSE comparison with zero from −40.01% to +6.20%. That is an influence diagnostic, not a reason to remove the observation. The original full-sample result remains −40.01%.

**Limits.** The example and omission diagnostics were selected after inspection. A lower MAE is lower average absolute loss, not proof that the model is better on most months. Error contributions do not identify the cause of a shock. The October 2019 and April 2019 forecast origins can have endpoints inside 2020; origin dates and economic-event dates must not be conflated.

**Visualization and future interaction.** Pair the two loss comparisons with a chart of individual squared-error differences. A future replay can open unemployment, 12 months, labor, April 2020 and reveal the −8.7 pp outcome. Keep the full-sample metric visible during any influence demonstration.

![The labor model has lower MAE and higher RMSE than zero change for 12-month unemployment](figures/metric_reversal.png)

![April 2020 dominates the labor model's squared-error disadvantage](figures/error_gap_origins.png)

Evidence: [all model rankings](tables/metric_rankings.csv), [reversal cases](tables/metric_reversals.csv), [every paired contribution](tables/metric_error_contributions.csv), [common-origin sensitivity](tables/influence_sensitivity.csv).

## Discovery 3: horizon effects differ by target

AR-relative positive-domain counts at 1/3/6/12 months are **5/5/3/3 for production**, **2/2/2/2 for CPI**, and **6/8/5/5 for unemployment**. Longer horizons do not produce a general increase in predictive usefulness.

Production's stock factor stays positive at every horizon (+2.17% to +2.88%), while labor is negative throughout (−28.63% to −5.23%). For CPI, stock-factor skill falls from +2.46% at one month to −0.26% at twelve, while the price factor changes from −0.35% at one month to small positives thereafter. No CPI domain is positive at all four horizons.

Global3 beats all eight domains for unemployment at 3, 6 and 12 months, but its RMSE is still 20.25%, 22.41% and 19.96% higher than zero change. For CPI, Global3 loses to every domain at every horizon. Global1, Global3 and joint8 each beat both baselines in **0/12 full-test RMSE tasks**.

**Interpretation.** Additional predictors and more components do not reliably improve this design. PCA optimizes predictor variance rather than forecast loss. Domain and AR error correlations range from 0.877 to 0.9998, showing shared forecast failures in these specifications. This association does not identify whether estimation noise, lag choices or another mechanism explains the differences.

**Limits.** Domain ranks are retrospective, and many changes are small. Every model retains the same AR history, so the study does not establish that a domain lacks all economic information. Model misspecification and genuine predictive redundancy cannot be separated by these comparisons alone.

**Visualization and future interaction.** Use the common-scale atlas below, paired with [global-factor comparisons](figures/global_horizons.png). Suggested evidence: CPI stock factors at 1 versus 12 months; unemployment Global3 at 12 months compared with both baselines. Network edges, if later added, should encode descriptive skill and retain negative values.

![Domain and horizon comparisons with one shared zero-centered scale](figures/horizon_atlas.png)

Evidence: [all horizon profiles](tables/horizon_patterns.csv), [domain rankings](tables/domain_rankings.csv), [global/domain comparisons](tables/global_domain_comparison.csv), [error associations](tables/forecast_error_associations.csv).

## Discovery 4: apparent skill does not persist across periods

**{unstable}/96** domain comparisons switch the sign of AR-relative RMSE skill across the four predefined origin periods. Only unemployment/labor at three months is positive versus AR in all four. **None** is positive versus both baselines in every period.

Global3 unemployment, 12-month horizon:

{period_table}

**Interpretation.** The apparent +15.59% AR-relative gain in 2020–2021 becomes −60.45% against the stronger aggregate baseline. Performance depends jointly on the period and comparator. This establishes instability of descriptive skill estimates, not a formal structural break or a causal economic regime effect.

Large-error concentration is not limited to the factor models: one March 2020 origin accounts for **84.63%** of zero change's one-month unemployment squared error. Conversely, AR's largest CPI error is anchored in **2008 at every horizon**. The evidence does not justify attributing every ranking difference to COVID.

**Limits.** These periods contain 36, 120, 24 and 41 origins. They are unequal and some are small. Horizon outcomes overlap, and endpoints can cross the origin-period boundaries. Removing the 2020–2021 origin block is not equivalent to removing every forecast whose outcome spans the pandemic. Influence diagnostics leave the primary scores unchanged.

**Visualization and future interaction.** Show period comparisons and a rolling chart with separate labels for the last origin and first endpoint-mature date. A 36-origin h=12 window ending December 2009 is evaluable only in December 2010 under this study's convention. Windows span 36–39 calendar months because of missing eligible dates. This timing correction still does not reconstruct historical vintages or publication lags.

![The same Global3 model changes relative performance across periods and benchmarks](figures/temporal_periods.png)

Evidence: [period stability](tables/period_stability.csv), [all verified rolling windows](tables/rolling_verified.csv), [maturity examples](tables/rolling_maturity_examples.csv), [error concentration](tables/error_concentration.csv). Supplemental figures: [rolling maturity](figures/rolling_maturity.png), [largest-error shares](figures/error_concentration.png).

## Historical examples worth developing after review

The existing April 2020 production example is verified: the stock model predicts −21.943 log points over twelve months versus +15.318 realized. The labor/unemployment example above makes the connection to loss sensitivity more explicit.

A favorable example is February 2022 CPI at twelve months: housing factors predict 5.179 log points versus 5.787 realized, with absolute error 0.608, compared with AR's 0.772. The empirical interval contains the outcome. This is a selected, modest relative gain. October 2008 CPI stock factors also beat both individual baseline errors but still miss substantially and their interval fails to cover the outcome. A replay should distinguish “closer than the baselines” from “an accurate forecast.” Selection rules, cutoffs, intervals and all three model values are saved in [historical episodes](tables/historical_episodes.csv).

## Decision for the next development phase

The additional analysis is worth using in the presentation and product. Its value is a clearer account of **conditional predictive value and forecasting risk**, rather than a claim that the engine reliably predicts the economy better. Prioritize the benchmark contrast, the MAE/RMSE reversal and concentrated miss, then horizon differences and temporal instability. Avoid leading with a count of positive cells without identifying its comparator and loss.

The existing frozen experiment is sufficient for that narrative. This round provides no basis for selecting a superior future model or explaining causally why factors fail. Formal uncertainty, publication-lag reconstruction and adaptive-model evaluation would require a separate design. They were not added here.

See the [proposed storytelling structure](STORYTELLING_PLAN.md) for ten slides totaling an estimated 9 minutes 30 seconds. The redesigned frontend, presentation and report narrative are **not implemented in this round**. The finalized course files received privacy wording changes only, after separate validation. Earlier local versions, Git history and old releases remain preserved outside the current course-facing package or in repository history.

## Verification and reproduction

**{validation['tests_passed']} tests passed**: 21 existing scientific/artifact tests and {validation['new_analysis_tests']} new analysis tests. The latter independently check outcomes against target levels, matched benchmark aggregation, ranking reversals, contribution accounting, horizon/period summaries, rolling maturity, common-origin sensitivity, episode values and portable input guards. Frozen data, code, configuration and forecast hashes are unchanged. The report/deck numerical validator also passed after the privacy edit.

The eight figures are generated from saved tables and were visually inspected. [JOURNAL.md](JOURNAL.md) records plans, actual outputs, interpretations and limitations before each successive stage. The [analysis README](README.md) gives reproduction commands and distinguishes the research review bundle from the existing course submission. No model was refitted, no new data were downloaded, and no prospective performance claim is made.

AI acknowledgment: OpenAI Codex assisted this descriptive extension, validation, graphics and drafting. All quantitative claims above trace to the frozen MacroSignal artifacts and the derived tables linked here.
'''
(HERE/'FINDINGS.md').write_text(findings,encoding='utf-8')

slides=[
 [1,40,'Can more economic information make forecasts worse?','Open with the research question and invite a prediction.','One question, with the two baselines introduced in speech.','Question; no new numerical claim'],
 [2,40,'Eight economic domains, three forecasting outcomes','Explain the possible information links before showing results.','Simple network of candidate comparisons, with no causal arrows.','126 source indicators; 8 domains; 3 targets'],
 [3,60,'PCA compresses variation; the forecast tests usefulness','Explain one domain PC, three global PCs and the shared target-history controls.','Compact model equation and one factor illustration.','PC objective differs from prediction loss; fixed six-value target history'],
 [4,55,'Every model faces the same chronological test','Establish outcome maturity, common dates and revised-data limits.','Timeline: development, frozen specification and expanding evaluation.','221 common origins; 34,476 test forecasts; 1/3/6/12 months'],
 [5,65,'Useful information depends on the target and horizon','Show small and negative effects and the limits of global factors.','Shared-scale horizon atlas, with two highlighted comparisons.','CPI stock +2.46% at h=1 and -0.26% at h=12; Global3 wins no task against the stronger aggregate RMSE baseline'],
 [6,70,'Forty-eight positive comparisons become eight','Reveal that the conclusion depends on the comparator.','AR versus both-baseline count comparison, then identify CPI.','48/96 versus 8/96; seven of eight remaining gains below 1%'],
 [7,65,'The loss function changes the preferred model','Let the audience compare average absolute error with squared-error loss.','Unemployment h=12: labor versus zero, MAE and RMSE panels.','MAE -2.86%; RMSE +40.01% relative error change'],
 [8,65,'One missed reversal dominates the squared-error result','Reveal the April 2020 labor forecast and connect it to aggregate error.','Point forecast +23.636 pp, actual -8.700 pp, then 58.87% contribution.','Retrospectively chosen example; retain the observation in the main score'],
 [9,65,'Investigate the conditions behind a positive result','Use the product to switch benchmark and inspect period instability.','Proposed guided demo, with a static fallback from the verified figures.','Global3 UNRATE h=12: +15.59% versus AR in 2020-21, -60.45% versus both; -26.11% versus AR from 2022 onward'],
 [10,45,'More information helps conditionally, without a durable winner','State the contribution, negative results and limits.','Four concise findings and one future-study boundary.','89/96 AR-relative sign changes across periods; none beats both in every period']
]
assert len(slides)==10 and sum(x[1] for x in slides)==570
story='''# MacroSignal: proposed storytelling structure

This is a proposal for review, not a redesigned deck. It preserves the frozen experiment and uses the verified Phase II findings. The ten-slide total includes the opening slide. Estimated speaking and demonstration time is **570 seconds (9 minutes 30 seconds)**, leaving 30 seconds for transitions within the course's ten-minute limit. Timing has not been rehearsed or recorded.

## Narrative

Begin with a question the audience can answer intuitively: if we observe more of the economy, should a forecast improve? Establish just enough of the experiment to make the comparison credible. Then reveal three changes in perspective: the benchmark reduces 48 apparent gains to eight; the loss function changes which model looks best; a single observed reversal explains much of the squared-error penalty. Use the interactive product to show how historical periods alter the conclusion further. End with conditional findings rather than a winning-model recommendation.

The horizon evidence is part of this story, but there is no general pattern that longer horizons make economic domains more useful. Preserve that negative result.

## Ten-slide outline

'''+mt(['Slide','Seconds','Central message','Audience purpose','Proposed visual','Evidence'],slides)+'''

## Mathematics to preserve

Slide 3 should show a readable direct-forecast equation: future h-month change = intercept + six target-history terms + factor term(s) + error. Explain that each horizon has its own equation. A domain model has one PC; Global3 has three. PCA maximizes explained predictor variance, whereas the forecast is evaluated on future error.

Slide 4 should show `PCA/anchor cutoff = origin − horizon` and `training outcome endpoint ≤ origin`. Label the pinned revised-data study explicitly. Show RMSE and MAE definitions when their distinction first matters; use percentage points for unemployment and log points for production/CPI.

Define both-baseline skill as comparison with the lower **aggregate** loss of AR and zero within the selected target, horizon, period and metric. Do not imply that this baseline can be selected in advance or separately after observing each outcome.

## Proposed demonstration after approval

Start with CPI, one month, stock factors, full test, RMSE. Switch AR to both and show that the +2.46% gain survives, while most domain positives elsewhere do not. Move to unemployment, twelve months, labor and compare MAE with RMSE. Replay April 2020, hide the actual initially, then reveal -8.7 pp and connect it to the squared-error contribution. Finish with Global3 unemployment at twelve months and the four historical origin periods.

Every future discovery card should populate all relevant controls. Planned evidence states:

'''+mt(['Discovery','Target','Horizon','Model','Period / origin','Comparison'],[
['Benchmark sensitivity','CPIAUCSL','1','domain_8','all','RMSE; both'],
['Metric reversal','UNRATE','12','domain_2','all; replay 2020-04','MAE and RMSE; zero'],
['Horizon differences','CPIAUCSL','1 then 12','domain_8','all','RMSE; AR'],
['Temporal instability','UNRATE','12','global3','2020-2021 then 2022-onward','RMSE; AR then both']])+'''

The new metric, benchmark, discovery and rolling controls do not exist yet. Until they are implemented and tested, use the saved figures as the demonstration fallback rather than presenting the outline as working functionality. A predictive network should encode observed comparisons, including negative and near-zero skill, without causal language.

## Which findings deserve the most time?

1. **Benchmark sensitivity:** verified 48/96 versus 8/96, with the size and target of the remaining gains visible.
2. **Metric sensitivity and extreme error:** four zero-RMSE/factor-MAE reversals, illustrated with 12-month unemployment and April 2020.
3. **Conditional horizon patterns:** small domain gains coexist with negative global-factor results; no universal horizon trend emerges.
4. **Temporal instability:** 89/96 AR-relative sign changes across periods, and no domain comparison improves on both baselines in all four periods.

The first two are the clearest presentation discoveries. Use the other two to test their scope and keep the conclusions defensible. The rolling maturity chart is a useful methods detail or optional product explanation, not an additional main-slide topic.

## A constructive example without overstating success

Keep February 2022 CPI at twelve months available as a second replay: housing factors predict 5.179 log points versus 5.787 actual, absolute error 0.608 versus AR's 0.772. Explain that this is a selected example of a modest improvement. October 2008 CPI shows why a relative gain can still be an inaccurate forecast. The complete selection rules and intervals are in `tables/historical_episodes.csv`.

## Report revision outline for a later phase

Retain the existing technical definitions, provenance and validation. Reorganize the eventual narrative around motivation, the fair experiment, the benchmark contrast, metric sensitivity, horizon/target differences, period instability and the interactive investigation. Keep methods and limitations adjacent to the conclusions they qualify. The current 12-page report is within the course's 5–20-page range; no narrative revision was made in this round.

## Design and claim boundaries

Preserve MacroSignal's colors and visual identity. Give each slide one central message, large charts and a single readable source line. Put technical file locators and detailed selection rules in speaker notes. Keep a concise AI acknowledgment on the closing slide or its notes, with the report carrying the full acknowledgment.

Do not describe the best retrospective domain as a validated future winner, count small gains as significant, equate origin periods with pure economic regimes, call the study real-time, infer causality from PCA weights or network edges, or treat error-based omissions as cleaned primary data. High errors are findings to explain, not observations to hide.

The required next step is review of these findings and this outline. Frontend development, a new deck, a new timed script, and narrative report changes remain outside this completed round.
'''
(HERE/'STORYTELLING_PLAN.md').write_text(story,encoding='utf-8')
claims=dict(rmse_domain_ar_wins=count('rmse','ar'),rmse_domain_both_wins=count('rmse','both'),mae_domain_both_wins=count('mae','both'),rmse_both_wins_all_cpi=bool(both.target.eq('CPIAUCSL').all()),rmse_both_wins_under_one_pct=int((both.skill_pct<1).sum()),labor_h12_mae_skill_vs_zero_pct=float(labor.mae_skill_vs_zero_pct),labor_h12_rmse_skill_vs_zero_pct=float(labor.rmse_skill_vs_zero_pct),labor_h12_april_2020_sse_share_pct=float(labor.top1_model_sse_share_pct),domain_ar_sign_changes=unstable,domain_both_positive_all_periods=int(stability.query("metric=='rmse' and benchmark=='both'").positive_periods.eq(4).sum()),proposed_slides=len(slides),proposed_seconds=sum(x[1] for x in slides),timing_status='estimated; not rehearsed')
(HERE/'claims.json').write_text(json.dumps(claims,indent=2),encoding='utf-8')

def inline(s):
    s=html.escape(s)
    s=re.sub(r'`([^`]+)`',r'<code>\1</code>',s)
    s=re.sub(r'\*\*([^*]+)\*\*',r'<strong>\1</strong>',s)
    s=re.sub(r'\[([^\]]+)\]\(([^)]+)\)',r'<a href="\2">\1</a>',s)
    return s
def render(md):
    lines=md.splitlines();out=[];i=0
    while i<len(lines):
        line=lines[i]
        if not line.strip():i+=1;continue
        if line.startswith('#'):
            level=len(line)-len(line.lstrip('#'));out.append(f'<h{level}>'+inline(line[level:].strip())+f'</h{level}>');i+=1;continue
        if line.startswith('|'):
            block=[]
            while i<len(lines) and lines[i].startswith('|'):block.append(lines[i]);i+=1
            cells=lambda row:[inline(c.strip()) for c in row.strip('|').split('|')]
            out.append('<div class="table-wrap"><table><thead><tr>'+''.join('<th>'+x+'</th>' for x in cells(block[0]))+'</tr></thead><tbody>')
            for row in block[2:]:out.append('<tr>'+''.join('<td>'+x+'</td>' for x in cells(row))+'</tr>')
            out.append('</tbody></table></div>');continue
        im=re.fullmatch(r'!\[([^\]]+)\]\(([^)]+)\)',line)
        if im:
            alt,path=im.groups();data=base64.b64encode((HERE/path).read_bytes()).decode();out.append(f'<figure><img alt="{html.escape(alt,quote=True)}" src="data:image/png;base64,{data}"><figcaption>{html.escape(alt)}</figcaption></figure>');i+=1;continue
        if re.match(r'^\d+\. ',line):
            out.append('<ol>')
            while i<len(lines) and re.match(r'^\d+\. ',lines[i]):out.append('<li>'+inline(re.sub(r'^\d+\. ','',lines[i]))+'</li>');i+=1
            out.append('</ol>');continue
        paragraph=[line];i+=1
        while i<len(lines) and lines[i].strip() and not lines[i].startswith(('#','|','![')) and not re.match(r'^\d+\. ',lines[i]):paragraph.append(lines[i]);i+=1
        out.append('<p>'+inline(' '.join(paragraph))+'</p>')
    return '\n'.join(out)
css='''body{margin:0;background:#f6f8f6;color:#263e4c;font:16px/1.7 Arial,sans-serif}main{max-width:1100px;margin:auto;background:white;padding:36px 48px 70px}h1,h2,h3{color:#153443;line-height:1.25}h1{font-size:34px}h2{font-size:25px;border-top:1px solid #c7d8d9;padding-top:28px;margin-top:38px}a{color:#087486;text-underline-offset:3px}nav{font-size:14px;border-bottom:2px solid #126b87;padding-bottom:14px}p,li{max-width:100%}code{background:#eef3f1;padding:2px 4px;border-radius:3px;font-size:.92em;overflow-wrap:anywhere}figure{margin:25px 0}figure img{display:block;width:100%;height:auto}figcaption{font-size:13px;color:#627984;margin-top:9px}.table-wrap{overflow-x:auto}table{border-collapse:collapse;width:100%;font-size:14px;margin:20px 0}th{background:#e8f0ee;text-align:left}td,th{padding:9px 11px;border-bottom:1px solid #dce4e4;vertical-align:top}td{font-variant-numeric:tabular-nums}@media(max-width:650px){main{padding:20px 17px}h1{font-size:27px}h2{font-size:22px}table{min-width:580px}body{font-size:15px}}@media print{body{background:white}main{max-width:none;padding:0}h2{break-after:avoid}figure,table{break-inside:avoid}nav{display:none}}'''
for name,md in [('FINDINGS',findings),('STORYTELLING_PLAN',story)]:
    status='**Status: Phases 0 and 1 were reviewed and approved by Gabai on 9 December 2026. That review is complete.** This document preserves the analytical planning snapshot. Its future-tense implementation descriptions refer to that earlier stage. The subsequent approved brief opens with April 2020; the implemented application, revised report and ten-slide presentation are documented in [the delivery journal](../../docs/phase2_delivery_journal.md).\n\n'
    first,body=md.split('\n',1)
    md=first+'\n\n'+status+body.lstrip()
    md=md.replace('The required next step is review of these findings and this outline. Frontend development, a new deck, a new timed script, and narrative report changes remain outside this completed round.','The Phases 0 and 1 review is complete. The subsequent approved implementation is documented in the delivery journal; this outline remains the historical planning record.')
    (HERE/(name+'.md')).write_text(md,encoding='utf-8',newline='\n')
    document='<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>'+html.escape(md.splitlines()[0][2:])+'</title><style>'+css+'</style></head><body><main><nav>MacroSignal research review · <a href="FINDINGS.html">Findings</a> · <a href="STORYTELLING_PLAN.html">Story outline</a></nav>'+render(md)+'</main></body></html>'
    (HERE/(name+'.html')).write_text(document,encoding='utf-8',newline='\n')
print('Wrote findings, story proposal, claim registry, and offline HTML reading copies.')

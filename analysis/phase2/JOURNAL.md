# Phase II research journal

Scope: Phases 0 and 1 only, 9 December 2026. The model specification, original full-test evaluation, research inputs and forecast ledger remain frozen. Additional analyses are descriptive and use the existing predictions. No frontend redesign or new presentation is part of this round.

## Phase 0: privacy and provenance

Reviewed tracked sources, report and slide text, presentation notes and metadata, the full submission archive, historical Git blobs, release metadata and the hosted static copy. The current source references were cleaned after validating a separate candidate. The report remains 12 pages, pages 1–11 are pixel-identical, and page 12 retains its numerical content. Only one speaker-note XML part changed in the PowerPoint; every visible slide, native chart and embedded workbook remains byte-identical. The AI acknowledgment and truthful originality statements remain.

The repository was public at the initial check and was returned to private access. Historical commits and the previous release were preserved. The separate administrative audit, including historical locations and original-file backups, is outside the course package in the sibling `phase2_private_audit` directory. The hosted application contains none of the audited unrelated-project references and needs no deployment change.

Two preliminary utility attempts failed without affecting science: a console metadata print encountered Windows encoding, and a staged report wording edit introduced an unescaped apostrophe. UTF-8 console output and revised plain wording resolved them before validation and promotion.

## 1.1 Benchmark sensitivity: plan

Recompute every period-specific RMSE and MAE from actual minus predicted values using independent scalar summation. Verify all 780 saved metric rows, the same 221 full-test origins in every model/task, and exclusion of 156 latest projections. For each target, horizon, evaluation period and metric, compare each model with AR, zero change and the lower aggregate loss of those two baselines. The last comparator is retrospective and cannot be used as a validated forecasting rule. Retain all 96 domain comparisons and report small gains without a significance claim.

Command: `.venv-run\Scripts\python.exe analysis\phase2\analyze.py benchmark`

### Observed result and interpretation

All 780 saved metric rows match independently computed losses, with a maximum difference of 1.78e-15. All 34,476 test forecasts use matched samples, and 156 latest projections are excluded. RMSE: 48/96 domain comparisons beat AR, 32/96 beat zero change, and 8/96 beat both. The eight both-baseline wins all concern CPI and range from 0.01998% to 2.46116%; seven are below 1%. These descriptive positives are too small to treat as established superiority without further validation.

MAE changes the count to 34/96 versus AR, 50/96 versus zero and 15/96 versus both. The latter consists of five comparisons for each target. Consequently, “only CPI benefits” is specific to full-test RMSE, not a metric-independent conclusion. The benchmark chart was inspected and uses a common 0–100 count scale.

## 1.2 Metric sensitivity: plan

Rank all 13 models separately by RMSE and MAE within each of the 12 target/horizon tasks. Locate every task where zero change minimizes RMSE but a factor model minimizes MAE. For those tasks, retain all paired error contributions, identify the largest positive differences in squared errors, and aggregate their contributions by the existing origin periods. Report any contribution exceeding 100% of the net squared-error gap as offsetting favorable errors elsewhere, not as a percentage of total model error. A top-three-omission diagnostic uses the same origins for both models and is explicitly post-hoc sensitivity, never a replacement score.

Command: `.venv-run\Scripts\python.exe analysis\phase2\analyze.py metric`

### Observed result and interpretation

Five of twelve tasks change their winning model between RMSE and MAE. Four are the requested zero-RMSE/factor-MAE reversals: production at 3 and 6 months (consumption/orders/inventories), and unemployment at 6 and 12 months (labor). The fifth is CPI at 6 months, where stock factors minimize RMSE but AR minimizes MAE. The labor model at h=12 has MAE 1.17756 versus zero's 1.21222 pp (2.86% lower), but RMSE 2.83491 versus 2.02475 pp (40.01% higher).

Its April 2020 forecast predicts +23.6355 pp versus a realized -8.7 pp, an error of -32.3355 pp. This one origin contributes 58.87% of the model's squared error and 111.47% of its net squared-error disadvantage versus zero. The latter exceeds 100% because the other origins offset part of this disadvantage. April 2019 is another contributor, with an endpoint in April 2020: an origin outside a crisis interval can still have an outcome spanning that episode. These observations establish error concentration, not a causal explanation of the economic shock.

Deleting the three largest adverse contributions reverses the RMSE ordering in all four cases, using matched remaining samples. This is deliberately a post-hoc influence diagnostic and offers no justification for deleting difficult forecasts. The full evaluation is unchanged. Both generated charts were visually inspected.

## 1.3 Horizon patterns: plan

Describe each domain's skill across all four horizons, separately by target, benchmark and error metric. Compare global1, global3 and joint8 with all eight domains and the two baselines. Report consistent signs, sign changes, rank correlations and negative results without selecting a future forecasting model. Also measure how strongly each domain's errors co-move with AR errors; this is a descriptive association rather than a mechanism test. Use shared scales across targets for relative skill.

Command: `.venv-run\Scripts\python.exe analysis\phase2\analyze.py horizon`

### Observed result and interpretation

The horizon story is target-specific, with no universal increase in usefulness at longer horizons. AR-relative positive domain counts across 1/3/6/12 months are 5/5/3/3 for production, 2/2/2/2 for CPI, and 6/8/5/5 for unemployment. Production has three domains positive at every horizon (consumption/orders/inventories, prices, stocks) and two negative throughout (labor, money/credit). CPI has no domain positive at every horizon; stock skill falls from +2.46% at one month to -0.26% at twelve. Five unemployment domains are positive throughout relative to AR, but none beats zero on full-test RMSE.

Global3 outperforms every domain on unemployment at 3, 6 and 12 months, yet loses to zero by 20.25%, 22.41% and 19.96% RMSE respectively. It loses to every domain on CPI at all four horizons. Global1, global3 and joint8 each beat both baselines in zero of twelve full-test RMSE tasks. Error correlations between domains and AR range 0.877–0.9998, consistent with strongly shared errors in these models; this does not isolate why adding a factor helps or hurts. The shared-scale atlas and global comparison were inspected. The metric chart was rerun only to replace its domain number with the economic domain name.

## 1.4 Temporal stability and influence: plan

Use the four existing origin periods (36, 120, 24 and 41 origins) and independently verify all 29,016 saved 36-origin rolling rows. Calculate the first month when each window's final endpoint has matured; keep this distinct from its last forecast origin and from genuine historical publication availability. Summarize domain sign changes across periods and squared-error concentration within each target/horizon/model. Report post-hoc sensitivity to removing common AR-selected extremes and the fixed 2020–2021 origin block, retaining all observations in the primary evaluation. Extract recorded success and failure examples with explicit retrospective selection rules. No inference, refitting, causal identification or new model selection is attempted.

Command: `.venv-run\Scripts\python.exe analysis\phase2\analyze.py temporal`

### Observed result and interpretation

All 29,016 saved rolling rows match recomputation (maximum skill discrepancy 2.31e-12 percentage points). Windows contain 36 eligible origins but span 36–39 calendar months. A window ending December 2009 for h=12 cannot be fully evaluated until December 2010 under the study's endpoint convention. Revised data and absent release calendars still prevent a genuine real-time claim.

89/96 domain comparisons change the sign of AR-relative RMSE skill across the four periods. Only unemployment/labor at three months is positive against AR in every period (range +1.12% to +15.33%). None of the 96 is positive against both baselines in every period. Global3 unemployment at twelve months moves from +10.01% to -0.70%, +15.59% and -26.11% against AR. In 2020–2021 it is nevertheless -60.45% against the stronger aggregate baseline. Unequal and small periods, changing denominators and dependent errors limit interpretation; these are not formal structural-break results.

Large-error concentration also affects zero change: its March 2020 unemployment h=1 error accounts for 84.63% of its entire squared error. For CPI, AR's largest error is anchored in 2008 at every horizon, so the evidence does not support attributing every ranking difference to COVID. Removing April 2020 alone changes the labor h=12 RMSE comparison against zero from -40.01% to +6.20%, but this explicitly post-hoc diagnostic does not alter the full sample. Domain wins against both RMSE baselines rise from 8/96 to 17/96 under that single-origin omission, illustrating sensitivity rather than a better scoring design.

Recorded examples include the April 2020 production reversal and the unemployment labor-model failure. October 2008 CPI stock factors improve absolute error by 0.150 log points relative to the better individual baseline but still miss badly and fail to cover the actual in the interval. February 2022 CPI housing factors forecast 5.179 log points versus realized 5.787, with absolute error 0.608 and a 0.165-point improvement over the better baseline. These are transparently selected relative gains, not validated forecasting recommendations. The three temporal figures were inspected; the rolling legend is moved below the plot to avoid obscuring its trough and the output is regenerated.

## 1.5 Synthesis and validation: plan

Prepare a concise findings document and a separate ten-slide storytelling proposal with estimated timings totaling 9 minutes 30 seconds. Trace numerical claims to saved tables and verify them independently. Run the existing scientific/artifact tests plus focused tests for the new comparisons, contribution accounting, period summaries, matched influence diagnostics and rolling maturity. Preserve the executed outputs and supply an offline reading copy. Stop at this review boundary; do not implement the proposed frontend features or create a redesigned deck.

### Observed result and interpretation

The complete existing suite and eight new analysis tests passed: **29 tests in 9.53 seconds**. Tests independently reconstruct the 2,652 unique target/horizon/origin outcomes from target levels and check all 4,680 metric/benchmark comparisons, contribution identities, horizon and period summaries, rolling maturity, influence samples and episode records. No model was refitted. Frozen inputs still match their recorded hashes.

The findings document and ten-slide story proposal were generated from executed tables. The proposal totals 570 seconds, explicitly estimated and unrehearsed. Two offline HTML reading copies passed four desktop/mobile checks in headless Microsoft Edge: all five embedded findings figures loaded, every local link resolved, the outline contained ten timed rows totaling 570 seconds, no page-wide overflow appeared at 1440 or 390 pixels, and no external request or script was required. Desktop findings, mobile findings and desktop outline screenshots were inspected. All eight analytical figures were inspected separately, including the revised rolling legend.

The final privacy scan found zero audited named references in 205 current source/analysis files and all 13,029 members of the cleaned coursework ZIP. Fifteen historical Git blob versions and the preserved v1.0.0 release retain old wording and are listed in the separate administrative audit. Original finalized files were backed up before promotion. The GitHub repository is private; its history and previous release remain intact.

Deliverables for review: `FINDINGS.md` / `.html`, `STORYTELLING_PLAN.md` / `.html`, 27 derived CSV tables, eight PNG/SVG figures, actual execution logs, input hashes, tests and validation receipts. The review bundle is separate from the existing course submission, whose changes in this round are limited to privacy wording. This completes Phases 0 and 1 and stops before frontend development or presentation/report narrative redesign.

### Final checkout portability correction

A final tracked-file check caught four editable-install `.egg-info` files in the new analysis input-hash list. Those files depend on the local Python installation and are not research inputs. The guard now excludes them; all **71 scientific input hashes remain identical**, and each was also checked against its committed Git bytes. The earlier guard list is preserved in the separate administrative audit. No numerical result or scientific file changed. A regression test checks that protected inputs are portable project files. The final rerun passed **30 tests in 8.69 seconds** (21 existing and nine analysis tests), superseding the interim 29-test count. Reading copies and the review archive were refreshed with the corrected validation record.

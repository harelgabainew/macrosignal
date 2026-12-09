# When More Information Isn't Enough

MacroSignal: Mapping Economic Predictive Information Across Time

Estimated duration: **9 minutes 30 seconds (570 seconds)** including interaction and pauses. This is a timing plan, not a measured rehearsal or recording. Ten slides total. Slide 9 contains a static demo fallback.

## Slide 1 · 0:00–0:40 (40 seconds)

Imagine standing at April 2020 with unemployment at fourteen point eight percent. Would you predict another large increase, or a recovery? Keep your answer in mind. The labor-factor model in this study predicts an additional twenty-three point six percentage points over twelve months. That is an extraordinary forecast. Before I reveal the outcome, I want to explain where the prediction came from and what a fair comparison says about it. MacroSignal asks when more information about the economy actually reduces future forecast error. This is a revised-data historical experiment, not a reconstruction of the information available to a live analyst.

Sources: Frozen scored ledger: UNRATE, h=12, origin=2020-04, domain_2. Origin 14.8; prediction 23.635525277314095 pp.

## Slide 2 · 0:40–1:20 (40 seconds)

The information comes from one pinned FRED-MD snapshot. Its 126 indicators cover production, labor, housing, spending and orders, money, interest and exchange rates, prices, and stocks. The group definitions come from the official metadata. I forecast production, consumer prices and unemployment over one, three, six and twelve months. Production and prices use cumulative log changes. Unemployment uses percentage-point changes. These are horizon totals rather than the monthly rate at the endpoint. The connections here describe candidate predictive comparisons. They do not imply that one domain causes the outcome.

Sources: data/processed/series_catalog.csv; src/macrosignal/transforms.py; https://www.stlouisfed.org/research/economists/mccracken/fred-databases

## Slide 3 · 1:20–2:20 (60 seconds)

Many economic predictors move together. PCA compresses their standardized variation into a few components. For a domain model I add one component. Global3 adds three components from the broad panel. Every fitted model retains the same history block: the current one-month target change and five earlier changes, with an intercept. The equation predicts the future cumulative change directly, separately at each horizon. The autoregressive benchmark removes the factor term. Zero change predicts no change at all. Fixed Global1 and joint-eight models provide further context. Means, scales, missing-value replacements and PCA all come from the permitted training slice. The crucial distinction is that PCA maximizes predictor variance. A component can explain the panel beautifully and still fail to improve the target forecast. This is factor-augmented direct regression, not a state-space dynamic factor model.

Sources: config/experiment.yaml; src/macrosignal/factors.py; src/macrosignal/models.py; https://doi.org/10.1198/016214502388618960

## Slide 4 · 2:20–3:15 (55 seconds)

Chronological alignment is the main safeguard. Screening uses an initial history before development. Development forecasts end in 2005, and their outcomes mature before testing starts in 2007. At each test origin, a training anchor is eligible only when its full horizon has ended. Scaling and PCA also stop at the origin minus the horizon. The model then projects the origin's predictors using that recorded transform. All thirteen specifications use the same 221 test origins per task, giving 34,476 scored forecasts. Five coverage exclusions leave the last common origin in August 2025. No forecast is removed because its error is large. Future-mutation tests and independent metric checks support the implementation. These controls avoid look-ahead within the pinned snapshot, but revised historical values and missing release calendars still prevent a real-time interpretation.

Sources: artifacts/forecast_freeze.json; analysis/phase2/input_hashes.json; tests/test_leakage.py; artifacts/macrosignal-202611-v1/run_manifest.json

## Slide 5 · 3:15–4:20 (65 seconds)

This map keeps all eight domains and all four horizons visible for CPI. The stock factor adds about two point four six percent RMSE skill at one month, but its twelve-month skill is negative. Prices show a different horizon pattern. No CPI domain stays positive at all four horizons. The broader study also resists a simple horizon story: positive-domain counts for production are five, five, three and three, while unemployment has six, eight, five and five against AR. Global3 beats every individual domain for unemployment at three, six and twelve months, yet still loses to zero change. Global1, Global3 and joint-eight each beat both baselines in zero of twelve full-test RMSE tasks. These results describe the tested specifications. They do not establish that a domain has no economic information, or that a higher-ranked domain will win later.

Sources: analysis/phase2/tables/horizon_patterns.csv; analysis/phase2/tables/global_domain_comparison.csv; artifacts/macrosignal-202611-v1/scored_forecasts.csv; analysis/phase2/tables/comparisons.csv

## Slide 6 · 4:20–5:30 (70 seconds)

Now change only the comparator. There are 96 domain comparisons: eight domains, three targets and four horizons. Forty-eight have lower RMSE than the fixed AR specification. Thirty-two beat zero change. Only eight beat both. The both-baseline comparator is the smaller aggregate loss of AR and zero on the same target, horizon and evaluation period. It never picks a different winner for each observation. It is also a retrospective comparison, not a baseline-selection method available in advance. All eight remaining RMSE gains concern CPI, and seven are below one percent. The largest is the one-month stock-factor result we just saw. For production and unemployment, zero change beats every domain model on full-test RMSE. Small positive cells therefore need their comparator, loss function and sample attached. They are not statistical significance findings or a validated recommendation.

Sources: analysis/phase2/tables/benchmark_counts.csv; analysis/phase2/tables/rmse_both_winners.csv; Independent count: comparison rows with metric=rmse, period=all, domain models, skill_pct>0.

## Slide 7 · 5:30–6:35 (65 seconds)

The loss function changes the answer too. For twelve-month unemployment, the labor model has MAE of about one point one seven eight percentage points, compared with one point two one two for zero change. That is a two point eight six percent improvement. But the same forecasts have RMSE of two point eight three five, compared with two point zero two five. That is forty percent worse. MAE averages absolute errors. RMSE squares errors before averaging, so large misses carry more weight. Five of the twelve tasks change their top-ranked model between these losses. Four have a domain model winning MAE and zero change winning RMSE. Lower average absolute loss does not prove a model wins on most months. To understand the reversal, we need the individual errors. Let us return to the forecast from the beginning.

Sources: analysis/phase2/tables/metric_reversals.csv; analysis/phase2/tables/metric_rankings.csv; artifacts/macrosignal-202611-v1/scored_forecasts.csv; analysis/phase2/tables/comparisons.csv

## Slide 8 · 6:35–7:40 (65 seconds)

Unemployment fell by eight point seven percentage points, to six point one percent. The labor model predicted a rise of twenty-three point six three five five points, implying a rate of thirty-eight point four three five five percent. Its absolute error is thirty-two point three three five five percentage points. That single origin contributes fifty-eight point eight seven percent of the model's total squared error across 221 origins. Other months partly offset its disadvantage relative to zero. If I removed April 2020 alone, the labor model's zero-relative RMSE skill would turn positive, at about six point two percent. That is a retrospective influence calculation, not a correction. The primary full-sample score stays minus forty point zero one percent. The example explains error concentration without identifying a causal economic mechanism, and it remains in every main result.

Sources: analysis/phase2/tables/metric_error_contributions.csv; analysis/phase2/tables/influence_sensitivity.csv; scenario=omit_2020_04_origin; Frozen ledger: UNRATE, h=12, origin=2020-04, domain_2

## Slide 9 · 7:40–8:45 (65 seconds)

I will use the application to follow the evidence. From Discoveries, open the benchmark result, switch the loss function, then select a domain-to-target connection in the network. The evidence panel carries those controls into the factor inspector or laboratory. In the laboratory, selected, AR and zero forecasts remain visible together. Rolling performance distinguishes the last forecast origin from the first date its endpoints have matured. Neither chart reconstructs historical vintages. For the period comparison, select Global3 unemployment at twelve months. In 2020 and 2021 it improves on AR by fifteen point five nine percent, yet loses to both by sixty point four five percent. The chart on this slide preserves the demonstration if the app cannot be shown. End by reopening April 2020 and revealing the actual. The full score never changes.

Sources: frontend/src/Experience.tsx; analysis/phase2/tables/comparisons.csv; Global3 UNRATE h=12 RMSE by period; Static fallback: this native chart and report/demo_fallback.html. Allow approximately 20 seconds of interaction within this slot.

## Slide 10 · 8:45–9:30 (45 seconds)

The answer to the research question is conditional. Some domains reduce loss for particular targets and horizons, but the benchmark, metric and historical period all matter. Eighty-nine of ninety-six domain comparisons change the sign of AR-relative RMSE skill across the four periods. None beats both baselines in every period. Revised observations, unmodeled publication delays, overlapping outcomes and multiple comparisons limit the conclusions. The project therefore establishes an inspectable empirical comparison, not a durable winning model. Its practical value is making weak improvements and concentrated failures visible. A future study could test historical vintages and adaptive baselines under a new evaluation, rather than tuning this completed test. The frozen negative results remain part of the contribution.

Sources: analysis/phase2/tables/period_stability.csv; AI acknowledgment: OpenAI Codex assisted implementation, tests, graphics and drafting. No previously submitted analysis was reused.

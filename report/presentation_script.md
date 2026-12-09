# When More Information Isn't Enough

MacroSignal: Mapping Economic Predictive Information Across Time

1049 spoken words. Estimated duration: **9 minutes 10 seconds (550 seconds)**, including pauses and approximately 20 seconds of demonstration interaction. This timing is an estimate until the presenter rehearses; no rehearsal or recording is claimed. Ten slides total. The outcome first appears on slide eight.

## Slide 1 · 0:00–0:45 (45 seconds)

April 2020. Unemployment has reached fourteen point eight percent. What would you predict for the next twelve months? Keep your answer in mind. The labor-factor model in this study predicts an additional twenty-three point six percentage points. Before revealing the outcome, I will explain where that prediction came from and how it compares with simpler forecasts. MacroSignal asks when information from the wider economy reduces forecast error. The answer turns out to depend on the benchmark, the error metric and the historical period. This is a revised-data pseudo-out-of-sample investigation, using a fixed historical snapshot rather than the information an analyst actually saw then.

Sources: Frozen scored ledger: UNRATE, h=12, origin=2020-04, domain_2. Origin 14.8; prediction 23.635525277314095 pp.

## Slide 2 · 0:45–1:30 (45 seconds)

The dataset contains 126 source indicators across eight economic domains. These include labor, housing, prices and stocks, with group definitions from the official FRED-MD metadata. I forecast industrial production, consumer prices and unemployment at one, three, six and twelve months. Production and prices use one hundred times the log ratio between the endpoint and origin levels. That is a cumulative log change, not an ordinary percentage change. Unemployment uses the difference in rates, measured in percentage points. Each target covers the whole horizon. The diagram organizes candidate information sets. A predictive connection does not establish an economic cause.

Sources: data/processed/series_catalog.csv; src/macrosignal/transforms.py; https://www.stlouisfed.org/research/economists/mccracken/fred-databases

## Slide 3 · 1:30–2:35 (65 seconds)

Many indicators move together, so principal component analysis summarizes their standardized variation. Each domain model adds one principal component. Global3 uses three components from the broad panel. Every regression also includes an intercept and the same six target-history values: the current monthly change and five previous changes. A separate ordinary least-squares equation predicts the cumulative outcome directly at each horizon. The AR benchmark removes the factor term. Zero change predicts no change. Training data determine transformations, missing-value replacements, scaling and PCA. The important distinction is that PCA maximizes predictor variance, not forecast accuracy. A component can summarize the economy well while adding little to a forecast. Regression tests that incremental contribution.

Sources: config/experiment.yaml; src/macrosignal/factors.py; src/macrosignal/models.py; https://doi.org/10.1198/016214502388618960

## Slide 4 · 2:35–3:35 (60 seconds)

The evaluation follows time. Initial screening precedes development, and development outcomes mature before testing begins in 2007. At forecast origin t, a training example is eligible only if its entire future horizon has already ended. Scaling and PCA stop at t minus h. The fitted transformation then projects the origin's predictors. Thirteen fixed specifications face the same 221 test origins for each task, producing 34,476 scored forecasts. The last common origin is August 2025, after five coverage exclusions. Large errors stay in the sample. These safeguards prevent future leakage within the snapshot. They cannot reconstruct historical publication delays or remove revisions already embedded in the data.

Sources: artifacts/forecast_freeze.json; analysis/phase2/input_hashes.json; tests/test_leakage.py; artifacts/macrosignal-202611-v1/run_manifest.json

## Slide 5 · 3:35–4:25 (50 seconds)

The CPI map shows why the forecast horizon matters. The stock factor reduces RMSE relative to AR by about two point five percent at one month. At twelve months, its skill is slightly negative. Other domains have different patterns, and none stays positive at all four CPI horizons. The color scale keeps losses visible alongside gains. This is a comparison of fixed models, rather than evidence that a weak domain contains no useful information. Global factors also provide context: Global3 beats every individual domain for unemployment at three, six and twelve months, but still loses to zero change. That brings us to the benchmark.

Sources: analysis/phase2/tables/horizon_patterns.csv; analysis/phase2/tables/global_domain_comparison.csv; artifacts/macrosignal-202611-v1/scored_forecasts.csv; analysis/phase2/tables/comparisons.csv

## Slide 6 · 4:25–5:25 (60 seconds)

There are ninety-six domain-target-horizon comparisons: eight domains, three targets and four horizons. Forty-eight beat AR on full-test RMSE. Thirty-two beat zero change. Only eight beat both. Here, both means the lower aggregate loss of the two baselines on exactly the same sample. It never chooses a different baseline for each forecast. Positive skill against this comparator means beating both. Negative skill means losing to the better baseline, even if the other baseline performs worse. All eight surviving gains concern CPI, and seven are below one percent. These small descriptive improvements do not establish statistical significance or tell us which model will win in the future.

Sources: analysis/phase2/tables/benchmark_counts.csv; analysis/phase2/tables/rmse_both_winners.csv; Independent count: comparison rows with metric=rmse, period=all, domain models, skill_pct>0.

## Slide 7 · 5:25–6:20 (55 seconds)

Changing the loss function can reverse the conclusion. For twelve-month unemployment, labor factors improve mean absolute error over zero change by about two point nine percent. Yet their root mean squared error is forty percent worse. Both calculations use exactly the same forecasts and outcomes. MAE averages absolute errors. RMSE squares errors before averaging, giving unusually large misses more influence. Lower MAE therefore does not guarantee lower exposure to a severe forecasting failure. It also does not prove that the model wins in most individual months. Five of the twelve tasks change their leading model between these metrics. To understand the reversal here, return to April 2020.

Sources: analysis/phase2/tables/metric_reversals.csv; analysis/phase2/tables/metric_rankings.csv; artifacts/macrosignal-202611-v1/scored_forecasts.csv; analysis/phase2/tables/comparisons.csv

## Slide 8 · 6:20–7:20 (60 seconds)

Unemployment fell to six point one percent by April 2021, a decline of eight point seven percentage points. The labor model instead implied a rate above thirty-eight percent. Its absolute error exceeded thirty-two percentage points. This single forecast contributes almost fifty-nine percent of the model's squared error across all 221 origins. Removing April 2020 would change its RMSE skill against zero from minus forty percent to plus six point two percent. That omission is only a retrospective sensitivity calculation. The primary result retains the failure and stays negative. The example shows how one concentrated miss can shape an aggregate score, without establishing a causal explanation for the economic event.

Sources: analysis/phase2/tables/metric_error_contributions.csv; analysis/phase2/tables/influence_sensitivity.csv; scenario=omit_2020_04_origin; Frozen ledger: UNRATE, h=12, origin=2020-04, domain_2

## Slide 9 · 7:20–8:25 (65 seconds)

The short demonstration starts with Global3 unemployment at twelve months, RMSE, and origins in 2020 and 2021. Against AR, skill is positive fifteen point six percent. I change only the comparator to both baselines. Skill becomes negative sixty point five percent. Next, I open the network and select the labor-to-unemployment relationship. Its evidence panel shows RMSE of seven point zero four against the better baseline's three point four one, across twenty-four matched origins. The controls preserve the sample while the selected information set changes. The chart here and the accompanying static page preserve the same comparison if the application cannot be opened.

Sources: analysis/phase2/tables/comparisons.csv; UNRATE h=12 RMSE 2020–2021; global3 and domain_2; Demo: report/demo_instructions.md. Static fallback: report/demo_fallback.html. Allow 20 seconds for interaction within this slot.

## Slide 10 · 8:25–9:10 (45 seconds)

More information helps under specific conditions. The benchmark and loss function can reverse the apparent answer, and a concentrated failure can dominate squared error. Historical stability is limited too: eighty-nine of ninety-six domain comparisons change the sign of AR-relative RMSE skill across the four periods. None beats both baselines in every period. Revised observations, overlapping outcomes and multiple comparisons constrain what we can conclude. The contribution is a reproducible map of these strengths and failures, with an application that exposes their evidence. Historical vintages and adaptive baselines would require a separate, prespecified future evaluation. The negative results remain part of this completed study.

Sources: analysis/phase2/tables/period_stability.csv; AI acknowledgment: OpenAI Codex assisted implementation, tests, graphics and drafting. No previously submitted analysis was reused.

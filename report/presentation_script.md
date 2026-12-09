# MacroSignal presentation script

Planned duration: 10 minutes including demonstration pauses. Timings are an estimate, not a claimed recorded rehearsal. Deliver live or record narration in PowerPoint; no recording is fabricated.

## Slide 1 (45 seconds)

This project begins with a simple question: when we add more information about the economy, do our forecasts actually improve? I compare eight economic domains across three outcomes and four horizons. The contribution is both an empirical comparison and an interactive research tool. The results are deliberately mixed. Some information helps relative to a fixed autoregressive model, but the simplest zero-change forecast is a demanding competitor for production and unemployment. I will show how the data and validation support that conclusion, then use the application to inspect a specific failure.

Sources: Project briefs; report executive summary

## Slide 2 (55 seconds)

FRED-MD supplies a documented macroeconomic panel. The downloaded vintage contains 126 series and 814 monthly observations. All identifiers, groups and transformation codes reconcile with the official appendix. I screen predictor coverage only in 1980 through 1998, before development. One series, ACOGNO, fails the coverage rule. Removing the exact outcome leaves 124 predictor candidates for each target. The raw data contain missing observations, so I preserve those gaps rather than interpolate. This is a revised-data study: it does not reconstruct the publication calendar or the values an analyst would actually have known at each historical date.

Sources: https://www.stlouisfed.org/research/economists/mccracken/fred-databases; data/processed/raw_audit.json; data/processed/series_catalog.csv

## Slide 3 (50 seconds)

The target is the total change over the selected horizon. Production and CPI use one hundred times the natural log of the endpoint-to-origin ratio. Unemployment uses a change in percentage points. These units must stay separate. A twelve-month CPI log change is close to ordinary percentage inflation, but is not identical. Every horizon has a separate regression, so the four forecasts do not form a monthly trajectory. The dashboard converts each predicted change back into an index level or unemployment rate for interpretation, and plots that endpoint without inventing the months in between.

Sources: src/macrosignal/transforms.py; report/MacroSignal_Report.pdf, section 1; https://fred.stlouisfed.org/series/INDPRO; https://fred.stlouisfed.org/series/CPIAUCSL; https://fred.stlouisfed.org/series/UNRATE

## Slide 4 (60 seconds)

The method first applies the seven official predictor transformations. Within each fold it estimates means and scales, replaces missing predictors with their training means, and applies full singular-value decomposition. The global specification uses three principal components, while each domain uses one. All regressions retain the same current monthly target change and five previous changes, plus an intercept. The AR benchmark uses only that history. Global1 and joint8 are fixed secondary comparisons included after development established that runtime was small. None is selected by test performance. PCA maximizes explained predictor variance, so a visually strong factor can still add no predictive value.

Sources: src/macrosignal/factors.py; src/macrosignal/models.py; report/MacroSignal_Report.pdf; artifacts/macrosignal-202611-v1/metrics.csv; artifacts/forecast_freeze.json; https://doi.org/10.1198/016214502388618960; https://doi.org/10.1198/073500102317351921

## Slide 5 (65 seconds)

The key safeguard is outcome maturity. A twelve-month training label anchored six months before the origin would still end in the future, so it is excluded. I restrict training anchors and PCA fitting to the origin minus the horizon. Forecasts are saved and hashed before actuals are attached. Future-mutation tests confirm that later data cannot change an earlier prediction. Development ends in 2005, with its outcomes maturing before the test begins in 2007. Missingness rules exclude five dates from the nominal test window, leaving 221 common origins. The full run produces 34,476 test forecasts and 156 latest projections, with no numerical fit failures.

Sources: artifacts/forecast_freeze.json; artifacts/macrosignal-202611-v1/run_manifest.json; tests/test_leakage.py; data/processed/origin_eligibility.csv

## Slide 6 (65 seconds)

Here is the actual production atlas. The color scale is centered on zero, and negative skill remains visible. Stock-market factors offer small gains across all four horizons. The labor factor performs worse throughout, including a 28.6 percent increase in RMSE at one month. Across all three target atlases, exactly 48 of the 96 domain comparisons are positive. That count does not establish statistical significance, and the largest positive domain result is only 6.93 percent for one-month unemployment using consumption, orders and inventories. The full report and application retain every cell. These are descriptive comparisons, not a rule for choosing a future winner.

Sources: artifacts/macrosignal-202611-v1/metrics.csv, period=all, model_id=domain_1..domain_8; report/MacroSignal_Report.pdf, sections 5–7

## Slide 7 (65 seconds)

Broad factors improve unemployment relative to AR at every horizon, but they worsen production and CPI at every horizon. The CPI result also reverses the gains observed in development. This highlights why the development result cannot substitute for held-out testing. The more serious qualification is the zero-change benchmark. It beats AR on all production and unemployment horizons, with larger full-period gains than the factor models. Global1 and joint8 do not provide a general solution. My conclusion is therefore narrower than saying that broad economic information forecasts unemployment well. It sometimes repairs part of the fixed AR model’s error, while a simpler benchmark still performs better.

Sources: artifacts/macrosignal-202611-v1/metrics.csv, period=all; global3 and zero; artifacts/development-final/metrics.csv

## Slide 8 (65 seconds)

This is one recorded failure, selected after evaluation to explain the model’s behavior rather than to define a new scoring sample. At the April 2020 origin, the AR model forecasts a further 22 log-point production decline over the next year. The realized change is instead a 15.3 log-point increase, so the error is more than 37 log points. Adding the stock-market factor barely changes the prediction. The target-history model extrapolates an exceptional contraction poorly. The unemployment replay shows a related problem. No crisis month is removed and no prediction is clipped. These examples help explain why aggregate performance depends strongly on the benchmark and period.

Sources: artifacts/macrosignal-202611-v1/scored_forecasts.csv, target=INDPRO, horizon=12, origin=2020-04; report/MacroSignal_Report.pdf, section 8

## Slide 9 (80 seconds)

For the demonstration, I start on industrial production at twelve months and choose the stock-market domain. Its modest positive atlas cell must be read beside zero change. Then I open historical replay at April 2020. The prediction is visible before the actual outcome. Revealing the endpoint exposes the large missed reversal. Next I open the factor inspector: its fit ends April 2019, exactly twelve months before the origin, and its history uses that same recorded transform. Finally, the latest origin is September 2026. The one-month projection already ends within the snapshot, whereas the longer endpoints extend beyond it. The app labels that distinction and leaves all latest outcomes unscored.

Sources: report/screenshots/replay-desktop.png; frontend/src/App.tsx; frontend/tests/app.spec.ts; README.md

## Slide 10 (50 seconds)

The answer is conditional. Some domains add information relative to this AR model, but the gains are modest, inconsistent and sensitive to the comparator. The study does not establish causal mechanisms or a generally superior forecasting system. Empirical intervals also under-cover some tasks, and the period comparisons change substantially. A sensible next study would reconstruct real-time vintages and publication delays and compare robust or adaptive benchmarks under a new prespecified evaluation. I would not tune those choices on this test and call the result a fresh validation. The present contribution is a reproducible analysis and an application that makes the evidence, including its failures, easy to inspect.

Sources: report/MacroSignal_Report.pdf, conclusions; AI acknowledgement: OpenAI Codex assisted new implementation, tests, graphics and drafting. Calculations were verified against saved forecasts. ERE supplied inspiration only; no code or submitted analysis reused.

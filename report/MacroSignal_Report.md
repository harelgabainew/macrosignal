
## MacroSignal

Which economic domains improve forecasts?

Gabai · CSCI E-116, Dynamic Modeling and Forecasting in Big Data<br/>Final project · 9 December 2026

Executive summary

Macroeconomic indicators can describe the economy well without improving predictions. This project asks whether factors extracted from eight economic domains add useful information beyond an outcome’s own recent history, and whether that value changes with the forecast horizon.

I use one pinned November 2026 FRED-MD vintage, three seasonally adjusted outcomes and direct horizons of 1, 3, 6 and 12 months. Every primary comparison uses the same 221 eligible forecast origins from January 2007 through August 2025. The pipeline fits scaling, imputation, principal components and regression chronologically. A React application exposes the saved forecasts, factor definitions and failures.

| Finding | Evidence |
| --- | --- |
| Domain gains are modest and inconsistent | 48 of 96 domain-versus-AR cells have positive RMSE skill. The largest gain is 6.93%; the largest loss is 28.63%. |
| Broad information helps only one target | Global3 improves all four unemployment tasks by 4.05–10.06%, but worsens all production and CPI tasks. |
| The benchmark matters | Zero change beats AR on all production and unemployment horizons. Improvement over AR alone does not establish useful forecasting performance. |
| Intervals can miss their nominal coverage | Nominal 80% intervals cover 58.82–86.43% of outcomes across the 156 model/target/horizon tasks. |

**Main conclusion.** The study supports an exploratory tool for diagnosing predictive information, not a generally superior forecasting model. The strongest lesson is that additional economic information and high explained variance do not guarantee smaller forecast errors. Large disruptions expose weaknesses in both factor regressions and the fixed autoregressive benchmark.

**Scope.** This is a revised-data pseudo-out-of-sample study. Historical revisions and publication delays are not reconstructed. Rankings are descriptive across many overlapping comparisons, and no causal effect follows from them.

Run: macrosignal-202611-v1. All empirical numbers below trace to this frozen run and its November 2026 source manifest.


## 1. Motivation and forecasting targets

The practical question is about information sets. For example, do financial conditions add predictive information about future production, and does a labor-market factor help more at one month than at twelve? A contemporary correlation cannot answer this because a predictor may add little beyond the target’s own recent changes.

The design follows the principal-component forecasting tradition of Stock and Watson [2, 3]. A small number of factors summarizes a large correlated panel, after which a regression predicts a future outcome. Grouping predictors into official economic domains makes the comparisons easier to inspect. This is factor-augmented direct regression, rather than a full state-space dynamic factor model.

| Outcome | Forecast quantity at origin t, horizon h | Units |
| --- | --- | --- |
| Industrial production (INDPRO) | 100 × ln(Y[t+h] / Y[t]) | Cumulative log points (%) |
| Consumer prices (CPIAUCSL) | 100 × ln(Y[t+h] / Y[t]) | Cumulative log points (%) |
| Unemployment (UNRATE) | Y[t+h] − Y[t] | Percentage points |

These are changes across the entire horizon, not the growth rate in its terminal month. The price target uses the all-items seasonally adjusted CPI. Its 12-month log change approximates, but does not equal, the conventional percentage change. Production levels use 2022=100, CPI uses 1982–84=100, and unemployment is a percentage [4–6].

For interpretation, a predicted log change g implies endpoint Y[t] × exp(g/100). An unemployment prediction d implies Y[t] + d. The application displays those endpoints and preserves statistically impossible predictions if any occur. No impossible point endpoints arose in this run.

Each horizon has a separate fitted equation. Four horizon forecasts therefore represent four endpoints and do not define a coherent monthly path. The forecast laboratory shows endpoint points without inventing an intervening trajectory.

Research questions

The study compares global information with target history, maps differences among domains and horizons, examines predefined historical periods, and uses a fixed joint-domain model to explore combined information. Positive gains are hypotheses to test. Near-zero and negative results remain part of the answer.


## 2. Data provenance and eligibility

The official source supplied a November 2026 monthly CSV with 126 series and 814 calendar months, January 1959–October 2026 [1]. Its 671,600 unmodified bytes have SHA-256 78456359a2be3cf62ccfeb3a9283063fd0865c415a4d8f1b71ab7d70d617f947. The official updated appendix reconciles all codes and groups. One identifier differs only by capitalization: IPB51222S/IPB51222s.

| Economic group | Raw series | Screened candidates |
| --- | --- | --- |
| Output and income | 16 | 16 |
| Labor market | 31 | 31 |
| Housing | 10 | 10 |
| Consumption, orders and inventories | 10 | 9 |
| Money and credit | 13 | 13 |
| Interest and exchange rates | 22 | 22 |
| Prices | 20 | 20 |
| Stock market | 4 | 4 |

Screening uses only 1980–1998 transformed data, requiring 90% finite observations and nonzero variance. ACOGNO fails at 35.96% coverage, leaving 125 candidates. Removing each exact target leaves 124 predictors per target. All groups retain at least four members. No mechanically identical target aliases appear in the documented catalog.

![Figure 1. Missing values in the pinned panel and its recent edge. No interpolation or crisis deletion is applied. Source: official November 2026 FRED-MD snapshot.](figures/missingness.png)

Figure 1. Missing values in the pinned panel and its recent edge. No interpolation or crisis deletion is applied. Source: official November 2026 FRED-MD snapshot.

The raw panel has 964 missing cells and no duplicate or absent calendar months. CPI and unemployment each have one missing level. Transformations propagate gaps. The common scoring set excludes 2024-10, 2025-04, 2025-07, 2025-09 and 2025-10. These are rule-based exclusions, not error-based exclusions. September 2026 is the latest eligible prediction origin; October fails predictor coverage.


## 3. Models and chronological safeguards

Predictors follow all seven official FRED-MD transformations: level, first/second difference, log, first/second log difference, and the first difference of the proportional change. The index is continuous monthly before differencing. Nonpositive logs and zero denominators become missing with recorded reasons; none occurred in the retained real series. No winsorization or interpolation occurs.

At origin t for horizon h, set cutoff c=t−h. Use transformed predictor rows from January 1980 through c to estimate means and population standard deviations. Fill missing predictors with their training means, then standardize. Full SVD extracts three global PCs or one PC per domain. A deterministic sign rule makes the largest absolute coefficient positive, breaking ties by sorted series ID.

| Model | Regressors beyond intercept and six target-history values |
| --- | --- |
| AR | None. History is the current one-month change and five preceding changes. |
| Global3 | First three PCs of all eligible predictors, excluding the target. |
| Domain 1–8 | First PC of one official group, excluding the target where applicable. |
| Global1 / joint8 | One global PC / eight separate domain PCs; fixed secondary comparisons. |
| Zero | Predict zero cumulative change; no coefficients estimated. |

All regressions within a fold use the same complete target-history/label rows, require at least 180 rows, and include an intercept. A supervised anchor s is allowed only if s+h ≤ t. Scaling and PCA end at c even when unlabeled predictor observations between c and t are available. The fitted transform projects the origin’s predictor values. Rank-deficient or nonfinite fits are rejected.

**Example.** At origin December 2005 with h=12, PCA and supervised anchors stop in December 2004. The last training outcome ends in December 2005. The forecast outcome ends in December 2006 and is attached only after the prediction ledger is saved.

The implementation passes future-mutation tests: changing raw values after the origin cannot change its forecast. Mutating predictor rows after the PCA cutoff but before the origin cannot change fitted parameters. The origin’s legitimate inputs can change the prediction. Saved training-row hashes, fit IDs, rank and condition numbers make these checks auditable.


## 4. Evaluation design and absolute errors

Development uses January 2000–December 2005 origins, whose outcomes mature by December 2006. The frozen test begins in January 2007. Its nominal last origin is October 2025, twelve months before the latest common target observation. Five eligibility exclusions yield 221 matched origins ending August 2025. Every model/target/horizon uses these same primary dates.

The held-out run contains 26,520 core predictions and 7,956 context-model predictions, plus 156 unscored latest projections. Sequential expanding-window refits may use earlier test outcomes once they mature. They never use outcomes after the current origin. The run completed in 38.59 seconds with zero invalid fits.

For error e = actual − predicted, RMSE = sqrt(mean(e²)), MAE = mean(|e|), and bias = mean(e). Skill = 100 × (1 − RMSE_model/RMSE_AR). Positive skill indicates smaller RMSE than AR. Signed changes make MAPE inappropriate. Raw errors in different target units are never averaged together.

| Outcome | Horizon | AR RMSE | Global3 RMSE | Zero RMSE |
| --- | --- | --- | --- | --- |
| Industrial production | 1 | 1.508 | 1.833 | 1.339 |
| Industrial production | 3 | 2.931 | 3.291 | 2.495 |
| Industrial production | 6 | 4.003 | 4.406 | 3.376 |
| Industrial production | 12 | 5.883 | 6.226 | 4.876 |
| Consumer prices | 1 | 0.266 | 0.289 | 0.374 |
| Consumer prices | 3 | 0.715 | 0.784 | 0.963 |
| Consumer prices | 6 | 1.215 | 1.315 | 1.713 |
| Consumer prices | 12 | 1.968 | 2.039 | 3.118 |
| Unemployment | 1 | 1.130 | 1.084 | 0.760 |
| Unemployment | 3 | 1.658 | 1.541 | 1.281 |
| Unemployment | 6 | 2.177 | 2.003 | 1.636 |
| Unemployment | 12 | 2.700 | 2.429 | 2.025 |

Table 1. Full matched test, n=221 per cell. Production and CPI use cumulative log points; unemployment uses percentage points. Smaller is better. Complete MAE, bias, denominators, period dates and all model comparisons are available in metrics.csv.

The simple benchmark is consequential: zero change beats AR in all eight production/unemployment tasks and loses in all four CPI tasks. A positive atlas cell only demonstrates improvement over the fixed AR specification, not superiority over every reasonable benchmark.


## 5. Production: little durable domain benefit

![Figure 2. Industrial production: relative RMSE skill against AR. Shared ±30% color scale across all three targets; n=221 in every cell. Source: frozen run metrics.csv, period=all.](figures/atlas_INDPRO.png)

Figure 2. Industrial production: relative RMSE skill against AR. Shared ±30% color scale across all three targets; n=221 in every cell. Source: frozen run metrics.csv, period=all.

Production gains are small. Stock-market factors improve all four horizons by about 2–3%, while the labor factor worsens every horizon, especially h=1. Global3 loses 5.83–21.54% relative to AR. At h=12, stock-market RMSE is 5.726 versus AR 5.883, but zero change achieves 4.876. This favorable domain cell therefore does not establish superiority over the simple benchmark.

Horizon-specific checks

| Horizon | Lowest-RMSE domain (descriptive) | Skill | RMSE | MAE |
| --- | --- | --- | --- | --- |
| 1 | Stock market | +2.88% | 1.465 | 0.682 |
| 3 | Stock market | +2.17% | 2.867 | 1.245 |
| 6 | Stock market | +2.87% | 3.888 | 1.959 |
| 12 | Stock market | +2.67% | 5.726 | 3.315 |

Table shows retrospective domain minima across the eight groups, without selecting a future model. Multiple comparisons, overlapping horizon outcomes and regime changes prevent interpreting small gains as proven superiority. Full metrics retain every domain and benchmark.

A factor’s explained predictor variance answers how much contemporaneous variation it summarizes. Forecast skill answers a different question about future outcomes. The atlas and inspector keep those measures separate.


## 6. Prices: broad factors lose their development gains

![Figure 3. Consumer prices: relative RMSE skill against AR. Shared ±30% color scale across all three targets; n=221 in every cell. Source: frozen run metrics.csv, period=all.](figures/atlas_CPIAUCSL.png)

Figure 3. Consumer prices: relative RMSE skill against AR. Shared ±30% color scale across all three targets; n=221 in every cell. Source: frozen run metrics.csv, period=all.

Global3 improved development CPI forecasts by 5.66–10.38%, but loses 3.60–9.60% on the held-out period. Most domain cells are negative. The strongest full-test domain gain is the stock-market factor at one month, about 2.5%. The price factor adds only small gains at longer horizons, and AR remains substantially better than zero change.

Horizon-specific checks

| Horizon | Lowest-RMSE domain (descriptive) | Skill | RMSE | MAE |
| --- | --- | --- | --- | --- |
| 1 | Stock market | +2.46% | 0.260 | 0.176 |
| 3 | Stock market | +0.66% | 0.711 | 0.479 |
| 6 | Stock market | +0.11% | 1.214 | 0.839 |
| 12 | Housing | +0.32% | 1.962 | 1.433 |

Table shows retrospective domain minima across the eight groups, without selecting a future model. Multiple comparisons, overlapping horizon outcomes and regime changes prevent interpreting small gains as proven superiority. Full metrics retain every domain and benchmark.

A factor’s explained predictor variance answers how much contemporaneous variation it summarizes. Forecast skill answers a different question about future outcomes. The atlas and inspector keep those measures separate.


## 7. Unemployment: gains depend on the comparator

![Figure 4. Unemployment: relative RMSE skill against AR. Shared ±30% color scale across all three targets; n=221 in every cell. Source: frozen run metrics.csv, period=all.](figures/atlas_UNRATE.png)

Figure 4. Unemployment: relative RMSE skill against AR. Shared ±30% color scale across all three targets; n=221 in every cell. Source: frozen run metrics.csv, period=all.

Global3 improves AR-relative unemployment skill at every horizon, from 4.05% at one month to 10.06% at twelve. Output/income and consumption/orders/inventories show positive domain gains throughout. The largest domain gain is 6.93%, for consumption/orders/inventories at one month. Nevertheless, zero-change skill is 22.71–32.67%, exceeding every factor model in the full-period comparison.

Horizon-specific checks

| Horizon | Lowest-RMSE domain (descriptive) | Skill | RMSE | MAE |
| --- | --- | --- | --- | --- |
| 1 | Consumption, orders and inventories | +6.93% | 1.051 | 0.297 |
| 3 | Output and income | +3.55% | 1.599 | 0.556 |
| 6 | Output and income | +4.97% | 2.069 | 0.806 |
| 12 | Output and income | +6.84% | 2.516 | 1.199 |

Table shows retrospective domain minima across the eight groups, without selecting a future model. Multiple comparisons, overlapping horizon outcomes and regime changes prevent interpreting small gains as proven superiority. Full metrics retain every domain and benchmark.

A factor’s explained predictor variance answers how much contemporaneous variation it summarizes. Forecast skill answers a different question about future outcomes. The atlas and inspector keep those measures separate.


## 8. Instability and a recorded failure

![Figure 5. Unemployment forecasts and errors at the one-month horizon, by origin. Lines connect successive independently recorded forecasts; they are not a recursive forecast path. Source: scored_forecasts.csv.](figures/failure_episode.png)

Figure 5. Unemployment forecasts and errors at the one-month horizon, by origin. Lines connect successive independently recorded forecasts; they are not a recursive forecast path. Source: scored_forecasts.csv.

The March 2020 origin misses the following month’s abrupt unemployment jump. Once the April shock enters the target-history block, AR and global3 predict a further large increase, while the realized rate falls. This illustrates how a fixed historical relation can extrapolate a shock badly even when all time cutoffs are correct.

The production failure is similarly informative. At April 2020, the 12-month AR forecast is −21.995 log points, while production subsequently rises +15.318 log points, giving error +37.313. The stock-factor forecast is −21.943 and fails almost identically. These are observed model failures, not data-cleaning exceptions.

| Global3, h=12 | 2007–09 | 2010–19 | 2020–21 | 2022 onward |
| --- | --- | --- | --- | --- |
| Industrial production | +2.2% | -9.2% | -13.5% | -7.4% |
| Consumer prices | -0.7% | +0.3% | -10.6% | +5.8% |
| Unemployment | +10.0% | -0.7% | +15.6% | -26.1% |

Table 2. AR-relative skill on predefined origin periods, with n=36,120,24,41 respectively. An origin’s endpoint may cross its period boundary. These are noisy descriptive slices, especially the 24-origin crisis period. The saved rolling series uses 36 eligible origins, so gaps can make its calendar span longer than 36 months.


## 9. Factor interpretation and uncertainty

![Figure 6. Ten largest absolute weights for the interest/exchange factor, production target, March 2020 origin, h=12. The saved fit ends March 2019. Source: factor_weights.csv, fit ID INDPRO_2019-03_6.](figures/factor_weights.png)

Figure 6. Ten largest absolute weights for the interest/exchange factor, production target, March 2020 origin, h=12. The saved fit ends March 2019. Source: factor_weights.csv, fit ID INDPRO_2019-03_6.

Weights are signed eigenvector coefficients on standardized transformed inputs, not causal effects. Signs follow the deterministic orientation rule. A history shown in the inspector uses one exact set of means, standard deviations and weights. It does not concatenate differently rotated components. Missing predictor cells use that fit’s training mean, and the constituent table reports imputation counts.

The empirical prediction interval adds the 10th and 90th percentiles of earlier matured errors to the point forecast. Calibration pools only the same model, target and horizon, requires at least 60 finite errors, and includes development and earlier test forecasts whose endpoints have matured. NumPy’s linear quantile method is fixed before held-out evaluation.

| Outcome | AR coverage h=12 | Global3 coverage h=12 | Global3 mean width |
| --- | --- | --- | --- |
| Industrial production | 77.4% | 76.0% | 9.730 |
| Consumer prices | 76.9% | 73.8% | 3.875 |
| Unemployment | 64.3% | 68.3% | 2.620 |

Table 3. Nominal coverage is 80%; each task has 221 calibrated test intervals. Widths use the target’s own change units and should not be compared across targets. Across all 156 tasks, observed coverage ranges 58.82–86.43%. These intervals have no guaranteed future coverage.

Overlapping h-month outcomes induce dependent errors. The analysis therefore avoids independent-observation significance tests. No bootstrap or multiplicity-adjusted superiority claim is reported. Descriptive period and rolling diagnostics expose instability without tuning the held-out sample.


## 10. The product and reproducible demonstration

MacroSignal is a standalone React/TypeScript application. It reads one static result bundle and performs no runtime model fitting or FRED requests. Target, horizon, information set and origin selections stay synchronized across four views. A standard local static server provides the accessible demonstration; public hosting is optional.

| View | Evidence the user can inspect |
| --- | --- |
| Predictive atlas | Eight domains × four horizons, fixed domain order, shared zero-centered scale, numeric values, matched RMSE/MAE and sample counts. AR, zero and global/joint comparisons stay visible. |
| Forecast lab | Observed history through origin, stored point endpoints, AR comparison, realized endpoint when scored, and empirical intervals. Latest outcomes remain unscored. |
| Factor inspector | Exact fit ID, cutoff, explained variance, signed weights, all constituent descriptions and missingness, and a history projected using those same parameters. |
| Historical replay | Step through eligible dates, inspect predictions first, then reveal the subsequent outcome. Predefined episodes include 2008 and 2020. |

Demonstration sequence

Open the atlas on industrial production, h=12 and stock market. Its +2.7% AR-relative skill looks favorable, but zero change improves AR by +17.1%. Open the April 2020 replay, inspect the negative predicted change, then reveal the positive realized change. In the inspector, verify the factor fit ends April 2019. Finally choose the latest origin and explain why h=1 is a historical-origin projection while h=12 extends beyond the snapshot.

Launch the prepared demo with **python scripts/serve.py** from the project folder, then open http://127.0.0.1:4173. The package includes a built frontend, so viewing it requires no Node install. Rebuilding uses the locked npm dependencies. README.md provides the full analysis commands, hashes and artifact schemas.

Validation includes independent metric recomputation, transformation fixtures, future-mutation tests, exact fit references and frozen-source hashes. Browser tests compare real values, test replay visibility, and verify desktop/mobile behavior with external network blocked. Scientific correctness is separate from visual inspection; both checks are recorded in the experiment journal.

Latest origin is September 2026. Its one-month endpoint already exists in the pinned snapshot, but the latest ledger deliberately withholds actuals and errors. This prevents an unscored projection from silently entering test metrics.


## 11. Conclusions, limitations and references

The original question has a qualified answer. Domain information sometimes improves the specified AR forecast, but improvements are generally small and vary by outcome, horizon and period. Global3 helps unemployment relative to AR, while failing on production and CPI. Combining domains does not establish a generally superior model. The zero-change result exposes a weakness in the fixed benchmark and makes a strong forecasting claim inappropriate.

The main contribution is an auditable forecasting product that makes those limits visible. Future work could reconstruct historical vintages and release lags, and compare robust or adaptive baselines using a new prespecified validation design. Those extensions require fresh evaluation; they are not retroactive repairs to this test set.

**Limitations.** Revised historical data, unmodeled publication delays, overlapping targets, correlated domains, multiple comparisons and crisis sensitivity restrict interpretation. Initial screening and mean imputation define the information set. Six lags and PC counts are fixed defaults, not optimal estimates. Factor signs and loadings have no causal interpretation. Empirical intervals under-cover some tasks. No uncertainty estimate turns the best retrospective cell into a validated future choice.

Independence and AI assistance

The idea was inspired by a separate ERE project, but MacroSignal uses new code, a new source panel and a new chronological forecasting analysis. No previously submitted analysis or proprietary ERE code was reused. OpenAI Codex assisted implementation, testing, visualization and report/deck drafting. Saved forecasts, independent metric checks and browser tests provide verification. The materials do not claim that a student presentation or Canvas submission has occurred.

References

[1] Federal Reserve Bank of St. Louis. FRED-MD and FRED-QD databases, November 2026 vintage and updated appendix. https://www.stlouisfed.org/research/economists/mccracken/fred-databases. Accessed 9 December 2026. McCracken, M.W. and Ng, S. (2015), FRED-MD: A Monthly Database for Macroeconomic Research, Working Paper 2015-012B. https://doi.org/10.20955/wp.2015.012.

[2] Stock, J.H. and Watson, M.W. (2002). Forecasting Using Principal Components from a Large Number of Predictors. JASA 97(460), 1167–1179. https://doi.org/10.1198/016214502388618960.

[3] Stock, J.H. and Watson, M.W. (2002). Macroeconomic Forecasting Using Diffusion Indexes. JBES 20(2), 147–162. https://doi.org/10.1198/073500102317351921.

[4–6] FRED series metadata: https://fred.stlouisfed.org/series/INDPRO; https://fred.stlouisfed.org/series/CPIAUCSL; https://fred.stlouisfed.org/series/UNRATE. Monthly, seasonally adjusted definitions and units verified 9 December 2026.

[7] William Yu. CSCI E-116 Final Project instructions, pp. 1–3, Fall 2026. The project follows Option B through an interactive forecasting product and reproducible code.

[8] MacroSignal frozen run macrosignal-202611-v1, experiment.yaml, source_manifest.json, forecasts.csv, metrics.csv and experiment journal. Pre-test code commit 1b248c57556c1e3f51ae4373e931e43fb871aa93.

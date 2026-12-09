# Artifact map and conventions

All months use `YYYY-MM`. `origin` is the forecast anchor; `endpoint=origin+horizon`. `cutoff=origin-horizon` ends fitting of the predictor transform and supervised anchors. A training label may end at the origin but never later. Numeric changes use natural-log points ×100 for INDPRO/CPIAUCSL and percentage points for UNRATE. Errors are **actual minus predicted**.

| Artifact | Grain / role |
|---|---|
| `data/raw/source_manifest.json` | Exact upstream URL, vintage, retrieval UTC, byte length and SHA-256 for each original file |
| `data/processed/series_catalog.csv` | One row per source identifier; official group/description/tcode, initial-screen coverage and exclusion reason |
| `transformed_panel.csv`, `target_levels.csv` | Continuous monthly transformed predictors and original target levels; gaps retained |
| `eligibility.json`, `origin_eligibility.csv`, `exclusions.csv` | Candidate sets and rule-based development/test/latest eligibility; no error-based filtering |
| `artifacts/forecast_freeze.json` | Config/source/eligibility and scientific code hashes, pre-test commit and choices |
| `forecasts.csv` | Unique `(split,target,horizon,origin,model_id)`; prediction saved before any outcome join; fit references and training count |
| `scored_forecasts.csv` | Forecast rows plus actual, error, implied endpoint, calibrated interval, calibration count and status; latest outcomes null |
| `factor_fits.csv` | Unique `(fit_id,component)`; explained variance, variance ratio, training count and cutoff |
| `factor_weights.csv` | Unique `(fit_id,component,series_id)`; signed eigenvector weight, training mean, population SD and imputation count |
| `fit_diagnostics.csv` | One forecast-model fit; rank, parameter count, condition number, training-row hash and maximum feature/label months |
| `metrics.csv` | One `(split,target,horizon,model_id,period)`; RMSE, MAE, bias, AR-relative skill, denominator, n, dates and interval diagnostics |
| `rolling_metrics.csv` | Matched 36-eligible-origin retrospective error windows; gaps can make calendar span longer |
| `run_manifest.json`, `evaluation_manifest.json` | Run versions, timing, source/config/forecast hashes, scoring receipt and invalid counts |
| `frontend/public/data/research.json` | Compact browser copy of all forecasts/metrics, target histories, metadata and provenance |
| `frontend/public/data/factors/{fit_id}.json` | Lazy exact-fit history, metadata and weights; UI truncates history at the selected origin |

Paths in rows are project-relative; the tables do not contain API keys or personal paths. JSON serialization uses 12 decimal places for exported tabular values. Independent bundle tests verify agreement with full-precision CSVs within `atol=1e-9, rtol=1e-10` and independently reconstruct selected cached scores with full-precision saved parameters.

In the final archive, the browser data is stored once under `frontend/dist/data`. The `public/data` paths above identify the source-build cache. `scripts/restore_frontend_cache.py` restores that cache byte for byte when rebuilding; standard-Python viewing and scientific verification read the packaged build directly. This deduplication introduces no further rounding or data removal.

A factor `fit_id` is `TARGET_CUTOFF_GROUP`, where group is `1`–`8` or `global`. Different origins/horizons with the same target and cutoff legitimately reuse one parameter fit. Forecast references retain the origin and horizon context. Histories always project one saved transform; components from separate folds are not concatenated into a purported stable factor series. Largest-absolute eigenvector weight is oriented positive, with lexicographic identifier ties.

`period=all` is the primary test. Other periods select forecast **origins** in 2007–2009, 2010–2019, 2020–2021 or 2022 onward. Outcomes may extend past period boundaries. Missing/impossible/failed states are logged; no fit failed and no point endpoint was impossible in this run. An empty development rolling table is intentional because predefined historical windows start in the test period. It is an empty file, not missing research evidence.

The submission's core forecast count is `221 × 3 × 4 × 10 = 26,520`. Zero/global1/joint8 add 7,956 test rows. Latest forecasts add `3 × 4 × 13 = 156` unscored rows. Development has `72 × 3 × 4 × 13 = 11,232` rows. Factor-fit parameter rows may outnumber unique fits because global PCA has three components.

The `pilot` and `development-core` directories preserve earlier development-stage evidence. They are not substitutes for the final test bundle. Transport retries, HTML redirects and rejected download candidates are excluded from the clean submission.

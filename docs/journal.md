# MacroSignal experiment journal

## Phase 0 — plan (9 December 2026)

Create an independent repository, isolated Python environment and reproducible CPU pipeline. The implementation and measurements are new for this course; no previously submitted analysis is reused. Read both supplied MacroSignal briefs and all five pages of the course final-project instructions. The user's latest instruction authorizes all phases and replaces Streamlit with a real frontend; use React/TypeScript and static, immutable research artifacts, without a custom forecasting server. This also supersedes the earlier Phase 2 stop and intermediate review gates. No research thresholds, target definitions or split dates change.

First verify imports and a smoke test. Next obtain the latest accessible dated official FRED-MD file and its metadata, preserve original bytes, and reconcile identifiers and transformations. Data and methodological failures must be recorded before proceeding. Optional statistical extensions will be considered only after core runtime is measured; no new research question will be added.

### Phase 0 observed result

The first uv installation failed with OneDrive incompatible-hardlink error 396 and left incomplete metadata. A second attempt could not read that incomplete installation; automatic command review blocked the proposed cleanup. The safe recovery used a separate `.venv-run` with `--link-mode copy`, leaving the incomplete environment excluded from version control and packaging. Python 3.13.5, uv 0.12.16; dependencies pinned in requirements.txt. `python -m pytest -q`: **1 passed in 37.00s**. Imports and repository tree verified. No research result has been calculated.

## Phase 1 — plan

Read the official FRED-MD index, follow the latest dated monthly link, verify CSV contents, and fall back only to another named official vintage if necessary. Download the linked appendix without modifying its bytes; save URL, timestamp, size and SHA-256. Inspect appendix contents before writing the parser. Research use is allowed by the source's legal-information page, which also flags third-party rights; preserve attribution and do not assume unrestricted redistribution of proprietary source series.

### Phase 1 observed results and interpretation

Initial requests and curl timed out. Legacy URLs returned HTML redirects or 403, and were rejected as data. A default-header retry with a CSV download query and the appendix URL without its query succeeded. The pinned November 2026 CSV is 671,600 bytes (SHA-256 `78456359a2be3cf62ccfeb3a9283063fd0865c415a4d8f1b71ab7d70d617f947`); official ZIP is 247,991 bytes. Its CSV requires Windows-1252 decoding; the initial UTF-8 attempt failed and the parser was corrected. No byte changes were made to sources.

Audit: **814 months, 126 series, 1959-01 through 2026-10**, no duplicate/missing calendar months, no invalid numeric strings, 964 missing cells. Group counts: **16, 31, 10, 10, 13, 22, 20, 4**. All codes reconcile with the current appendix; `IPB51222S` maps case-insensitively to `IPB51222s`. INDPRO has no missing levels; CPIAUCSL and UNRATE each have one. Missingness and raw-target figures were rendered and inspected. Recent gaps must propagate through transformations and eligibility; they must not be interpolated.

Official FRED series pages verified all targets as monthly seasonally adjusted. The initial INDPRO plot label incorrectly assumed 2017=100; the current source identifies **2022=100**, so the target catalog and figure are corrected before modeling. CPI uses 1982-84=100; unemployment uses percent. The official appendix PDF independently confirms all seven transformation formulas. No target alias other than the exact IDs is documented in this 126-series catalog; economically related subindices are distinct, not mechanically identical duplicates.

## Phase 2 — plan

Implement calendar-aware backward transformations with explicit invalid-value counts, six causal target-history values, and separately generated future endpoint labels. Test all seven codes, missing calendar gaps, nonpositive logs, zero denominators, horizon arithmetic, endpoint inverses and future append invariance. Screen only 1980-01 to 1998-12 at 90% coverage; then exclude the exact target. Require at least two retained members in every group and 80% group observation coverage at each origin. Freeze intersection eligibility across targets/horizons before forecasts. Save distributions, missingness reasons, exact eligibility lists, skipped dates and label examples. No scaling or PCA is fitted in this phase.

### Phase 2 observed results and interpretation

`pytest`: **11 passed in 1.48s**. The first eligibility scan was stopped after identifying repeated metadata-index construction; cached group membership reduced the completed scan to 3.50 seconds. No threshold changed. **125 candidates**, excluding ACOGNO (35.96% screening coverage); each target uses 124 predictors after its own exclusion. Every group retains at least four series. All seven transformation-domain checks on real series found no invalid logs/zero-denominator cases; missing values still propagate naturally.

Eligibility: **72 development origins**, **221 matched test origins**, latest feature-eligible origin **2026-09**. The nominal final test origin is 2025-10 (last common target month 2026-10 minus 12); excluded test dates are 2024-10, 2025-04, 2025-07, 2025-09 and 2025-10 because missing target endpoints/history and group coverage violate the frozen rules. Full reasons are in processed/exclusions.csv. Latest October fails feature coverage; it is not silently filled. All development outcome endpoints precede January 2007. These are eligibility counts, not performance findings.

## Phase 3 — plan

Implement full-SVD PCA with population standard deviations, mean imputation and deterministic sign orientation. Fit only from 1980-01 through origin minus horizon, separately by target. Cache identical target/cutoff fits only. Fit intercept OLS with identical complete target-history/label rows across models and reject deficient rank. Pilot INDPRO at horizons 1 and 12 for January 2000, January 2003 and December 2005, with AR, output, labor and zero-change forecasts. Save predictions first, then attach actuals for pilot inspection. Test future raw mutations, intermediate predictor mutations, origin perturbations, endpoint maturity and exact target exclusion before broader development.

### Phase 3 observed results and interpretation

**14 tests passed in 1.98s.** All 24 pilot rows were saved before actuals were attached. Training counts range 229–311, with correct horizon-dependent cutoffs. Example: origin 2000-01, h=12, cutoff 1999-01, latest training label endpoint 2000-01; AR forecast 2.8741 versus actual 0.5913 log points. Across the three pilot origins, h=1 RMSE: AR 0.2642, output 0.3065, labor 0.2928, zero 0.2352. At h=12: AR 1.9575, output 1.9330, labor 2.1249, zero 1.4742. There is no consistent factor improvement and this tiny pilot supports no general performance claim. The correctness gate passed; continue without changing the specification.

## Phase 4 — development plan

Generate all 72 development origins sequentially, all three targets, four horizons, ten core models plus zero. Preserve forecast rows, rank/conditioning diagnostics and cached PCA parameters; inspect failures and runtime. Use direct forecasts with exact group memberships, never a fitted full-sample factor path. After this runtime check, freeze source, configuration, eligibility and code commit before any held-out scoring. Latest projections remain explicitly unscored even when their endpoint happens to exist in the snapshot.

### Development runtime inspection and bounded additions

The complete core development run produced **9,504 predictions in 11.95 seconds**, with **zero invalid fits**. Ranks were 7 (AR), 8 (domains), 10 (global3); maximum condition number 56.64. Every model within each fold used the same training-row hash. Parameters were cached only for identical target/cutoff pairs. This establishes capacity to include the brief's fixed global1 and joint8 comparisons without changing core forecasts or selecting on test performance. Under the user's end-to-end authorization, include those two specified secondary models and matured-error empirical intervals; these are bounded parts of the supplied design. No model search, additional dataset or new hypothesis is added. Bootstrap significance is deferred; rankings will remain descriptive.

Run all 13 models again on development and preserve the earlier core bundle. Fix interval quantiles at 0.10/0.90 with NumPy linear interpolation, minimum 60 earlier matured OOS residuals. Build the evaluator separately from prediction generation, test its interval maturity on fixtures, and freeze this code before generating test forecasts. The development error distribution will be inspected, but will not select settings.

### Final development results and held-out freeze

**15 tests passed in 1.98s.** The final development bundle has **11,232 predictions**, zero invalid or impossible endpoints, and took **13.05 seconds**. No core forecast changed when secondary models were added. Broad factors helped development CPI (global3 skill 5.66–10.38%) but hurt production (−3.70 to −12.79%); unemployment varied by horizon/model. These differences reinforce the need for the held-out evaluation. No parameters or thresholds were selected from those results.

Freeze the current specification, source/eligibility hashes, all research source-file hashes and a new Git commit. Produce the **221 test origins plus one latest origin**, 156 predictions per origin (120 core), sequentially. The resulting forecast ledger will be hashed before scoring. The development bundles reference an earlier commit while code was being implemented; the held-out run receives the newly committed, exact source version and a separate freeze receipt.

### Phase 4 held-out generation result

Run `macrosignal-202611-v1`, commit `1b248c57556c1e3f51ae4373e931e43fb871aa93`: **34,476 test predictions + 156 latest projections**, zero invalid fits, 38.59 seconds. Forecast ledger SHA-256: `ed729b1ca06807421380db128ce3f58c552e395ce75de6381f4392a65df44faa`. The core count is 221 × 120 = 26,520 scored-eligible forecasts; context models add 7,956. No forecast outcomes have yet been joined to this ledger. Latest origin is September 2026; h=1 ends October 2026 and must be labeled a historical-origin projection, while h=3/6/12 extend beyond the data.

## Phase 5 — plan

Use the frozen evaluator to join calendar-aligned outcomes only after verifying the ledger hash. Score all 221 matched origins; recompute RMSE, MAE, actual-minus-predicted bias and relative AR skill independently. Inspect all 96 domain cells, global1/global3/joint8 and zero; retain negative results. Evaluate the four predefined origin periods and 36-origin retrospective rolling windows, noting gaps and endpoint spillover. Calibrate nominal 80% intervals from development plus earlier matured test residuals, never future errors. Save coverage/width, plot the three atlases, error trajectories and an actual failure episode. Verify referential integrity and each sample/date boundary. No change to frozen research code in response to test outcomes.

### Phase 5 observed results and interpretation

**19 tests passed in 3.49s**, including full metric parity, frozen-code hashes, interval maturity, fit references, target exclusion and matched samples. The prediction ledger hash is unchanged after scoring. All 34,476 test rows have outcomes; all 156 latest rows have null actual/error. No numerical fit failures or impossible point endpoints were found.

**48 of 96 domain cells are positive**. Largest domain gain: unemployment, consumption/orders/inventories, h=1, +6.931% (RMSE 1.0512 vs AR 1.1295 pp). Largest domain loss: industrial production, labor, h=1, −28.634% (1.9404 vs 1.5084 log points). These are retrospective extrema across 96 comparisons, not selected future winners or significance claims. Global3 improves only the four unemployment tasks (+4.05 to +10.06%); all production and CPI tasks worsen. Global1/joint8 do not provide a general remedy. Zero-change beats AR on every production/unemployment horizon and is worse for CPI. Thus an AR-relative gain alone is insufficient to establish practical value.

Predefined period results differ: global3 h=12 unemployment skill is +10.01% in 2007–09, −0.70% in 2010–19, +15.59% in 2020–21 and −26.11% from 2022 onward. Origins' outcomes can extend beyond each period. The April 2020 production h=12 AR forecast is −21.995 log points versus realized +15.318, a large failure after an extreme contraction. No crisis row was removed. Nominal 80% empirical interval coverage ranges **58.82–86.43%** across model/target/horizon cells, indicating substantial undercoverage in some tasks.

Inspected the three atlas figures, global comparison and 2020 unemployment failure plot. The first atlas export's footer overlapped its x-axis labels; spacing is corrected before final export. A one-line exploratory shell query failed due to quoting; it did not change saved results. Rankings across different target error units are not interpreted; only within-target metrics and unitless skill support comparisons.

## Phase 6 — frontend plan

Build a standalone React/TypeScript frontend with four linked views and a static read-only artifact bundle. No Streamlit, no runtime forecasting server, no FRED calls, and no refits. Use synchronized target, horizon, model and origin controls; show numeric, zero-centered ±30% atlas cells, baseline/zero comparisons, actual stored endpoint predictions, explicit empirical interval calibration, exact-fit PCA weights/history, and a replay whose outcome remains hidden until reveal. Reconstruct factor history only from the saved mean/std/weights for the selected fit, with visible cutoff. Export relevant CSVs and provenance, include reset and recoverable load errors, test desktop and narrow screens against actual ledger values, and capture real screenshots. The user's end-to-end request replaces the intermediate user-review stop; it does not imply that the user has reviewed the output.

### Phase 6 observed results and interpretation

The React/TypeScript production build succeeded after removing an unnecessary CSS data import that Vite treated as a nonexistent file. **4 browser acceptance tests passed in 6.5 seconds**, using installed Microsoft Edge. They checked every outcome/horizon atlas combination against saved metrics, negative-skill wording, period changes, downloads/reset, unchanged predictions across reveal, outcome concealment, latest historical-versus-future endpoints, exact factor IDs/weights, global PC switching, benchmark no-factor states, and 390px viewport overflow. External network requests were blocked during the narrow-screen test; the app remained functional. Screenshots of all four views and mobile states were inspected. No chart overlap or horizontal page overflow was observed. The factor table intentionally scrolls when wider than the mobile view.

The static bundle contains 34,632 forecast records and 6,426 lazily loaded parameter fits. One cached parameter fit can serve different horizons with the same target/cutoff. The initial readable main JSON is 27.56 MB; compact serialization and splitting chart dependencies will reduce transfer size before packaging. A larger-than-500KB JavaScript warning is a build-performance warning, not a scientific or functional failure. Browser observations do not imply that the user has reviewed the product.

## Phase 7 — report, slides and reproducibility plan

Write a 12-page report with executive summary, full three-target atlas, absolute metrics, methodology, failure analysis, interval limitations and citations. Produce a 10-slide editable PowerPoint with a timed presentation script and real charts. Follow the PDF and Presentations skills and inspect every exported page/slide. The available Spaces tools lack native presentation creation/authoring, and the workspace-dependency loader is absent; use the installed bundled Artifact Tool discovered under the local runtime cache for the permitted local PPTX fallback. A plain academic title slide suits this research talk. No generated imagery or invented results are needed.

Prepare an independent clean checkout/environment, run the full pipeline offline against the pinned data, compare its forecasts/metrics with the frozen run, and validate a clean frontend build. Package source, pinned dependencies, data provenance, outputs, demo, report and slides with no environments, personal paths or unrelated coursework. Public deployment is optional and is not required for the local demonstration. The course requires a presentation delivery or recording; provide the deck and timed speaking script without claiming that a student presentation or Canvas upload has occurred.

### Phase 7 observed results and interpretation

The report is **12 pages** and the editable presentation is **10 slides**, with a 600-second estimated speaking/demo script. All 12 report pages and all 10 slide renders were inspected. Report pagination initially produced a short overflow page; compacting the group table resolved it without removing content. PowerPoint opened the saved deck and exported every slide plus the PDF reading copy. One methodology label overlapped its body in the native PowerPoint render; shortening that label resolved the overlap. Native chart markers were made consistent with their line colors and smoothing removed. Finalized deck checks passed: 4 native tables, 2 native charts, 2 embedded workbooks, 10 notes parts, approved fonts and no layout findings. Separate validation compares all report benchmark values, native atlas cells and both chart caches with the original CSVs.

The presentation helper first rejected missing table policies, incorrect chart-part paths and inherited Aptos fonts; these were corrected in the builder. A reused receipt filename and an incomplete marker-line style caused subsequent export attempts to stop; the final revision uses a new output/receipt and a complete line style. Failed drafts stay outside the submission. These are export problems, not changes to the results.

An independent temporary checkout received a fresh Python 3.13.5 virtual environment and **45 pinned packages installed offline from cache**. It refit development and the entire test, then compared **14 scientific tables**, including all predictions, scored values, metrics, fit parameters and diagnostics. All values matched within `atol=1e-10, rtol=1e-12`, excluding only the new run IDs. The first comparison attempt encountered the intentionally empty development rolling table; its empty state is now explicitly verified. The original 19 tests passed in that environment. The new exported-data checks initially distinguished JSON null from CSV missing cells; normalizing representation while asserting identical missingness yielded **21 passing tests**. Frozen scientific code and forecast hashes stayed unchanged.

The documented `reproduce.py --prefix documented` command was then executed in the clean checkout, including source verification, data audit/preparation, both full refits, evaluation and table comparisons. It completed successfully. This independently exercises the actual handoff command rather than only its individual components. Clean runs accurately record `uncommitted` because the copied directory has no Git metadata; original provenance remains attached to the submitted bundle.

The frontend was installed with `npm ci --offline`, built from clean source, and passed **4 browser acceptance tests in 6.5 seconds**; the same checkout passed **21 Python tests in 5.57 seconds**. The first clean-run wrapper stopped while printing a Unicode build checkmark to Windows cp1252; explicit UTF-8 output fixed the wrapper. The build itself had succeeded. An empty React chunk and terminal color warnings have no observed effect. Replay CSV exports now conceal actual/error fields before reveal; the complete research ledger remains available through the methods panel. First-load JSON is **19,469,509 bytes**, down from 27,561,702 without changing values; factor fits load individually. Desktop/mobile screenshots were refreshed and inspected.

The prepared static server returned HTTP 200 at `http://127.0.0.1:4173`; its research payload exactly matched the validated source bundle (SHA-256 `a68b82deacf8c57307b3bfeb27b24ef1cefff376746764496846cc16b3d2cf23`). The remaining limitations are methodological rather than hidden execution failures: revised data, no publication-lag reconstruction, dependent overlapping errors, many descriptive comparisons, crisis sensitivity and empirical interval undercoverage. The project makes these visible; it does not claim that domain factors reliably outperform a strong simple benchmark.

### Packaging plan

Create the local coursework archive from an explicit allowlist, retain the source snapshot/metadata and all final research outputs, and omit environments, npm dependencies, temporary builds, rejected downloads and personal-path logs. Include both source static data and built demo for direct use or rebuilding. Record every member's byte count/hash and read every ZIP member back to verify integrity. Keep the final report, deck, slide PDF and speaking script together in the submission directory. The archive receipt records the observed packaging outcome.

# MacroSignal experiment journal

## Phase 0 — plan (9 December 2026)

Create an independent repository, isolated Python environment and reproducible CPU pipeline. No code, data or measurements from ERE or the earlier Idea 26 investigations are reused. Read both supplied MacroSignal briefs and all five pages of the course final-project instructions. The user's latest instruction authorizes all phases and replaces Streamlit with a real frontend; use React/TypeScript and static, immutable research artifacts, without a custom forecasting server. This also supersedes the earlier Phase 2 stop and intermediate review gates. No research thresholds, target definitions or split dates change.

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

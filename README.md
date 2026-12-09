# MacroSignal

**When More Information Isn't Enough — Mapping Economic Predictive Information Across Time.** A CSCI E-116 final project using a pinned November 2026 FRED-MD panel, chronological factor regressions, and a standalone React/TypeScript frontend.

## Open the finished work

- [Phase II release and complete submission ZIP](https://github.com/harelgabainew/macrosignal/releases/tag/v2.0.0): built account-free app, data, source and all course deliverables.
- [Hosted MacroSignal website](https://macrosignal.harel-gabai-7431.chatgpt.site): published through OpenAI Sites with owner-only access; sign in with the owning ChatGPT account.
- [Research report](report/MacroSignal_Report.pdf): 15 pages, including benchmark sensitivity, loss reversals, horizon differences, historical instability, methods and references.
- [Editable presentation](report/MacroSignal_Presentation.pptx): 10 slides with speaker notes, editable tables and charts.
- [Slide reading copy](report/MacroSignal_Slides.pdf) and [timed speaking script](report/presentation_script.md).
- [Static demonstration fallback](report/demo_fallback.html): opens directly, with embedded figures and an outcome reveal; no server or account needed.
- [Phase II findings](analysis/phase2/FINDINGS.html), [delivery journal](docs/phase2_delivery_journal.md), and [readiness report](docs/READINESS.md). Phases 0 and 1 were reviewed and approved; that review is complete.
- [Experiment journal](docs/journal.md): explanations before each phase, actual outputs, decisions and interpretations.
- [Artifact schemas](docs/ARTIFACTS.md), [validation evidence](docs/VALIDATION.md), and [delivery/course alignment](docs/DELIVERY.md).

The current local submission ZIP in the sibling `submission` directory includes the built application. From its extracted project directory, with Python installed:

```powershell
python scripts/serve.py
```

Open **http://127.0.0.1:4173**. The application needs no API key, account, Node installation, model download or external network connection to display the packaged results. It fetches local static files; use the server rather than opening `index.html` as a file. Stop with Ctrl+C. If that port is occupied, use `python scripts/serve.py --port 4174`.

The public source repository is [harelgabainew/macrosignal](https://github.com/harelgabainew/macrosignal). A Git clone contains the scientific source, pinned inputs, results and reports. Generated frontend data and build output are omitted from Git; recreate them before running the app or the full test suite:

```powershell
git clone https://github.com/harelgabainew/macrosignal.git
cd macrosignal
python -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt -e .
.venv\Scripts\python.exe scripts/export_frontend.py
.venv\Scripts\python.exe scripts/compact_frontend.py
.venv\Scripts\python.exe scripts/export_phase2.py
cd frontend
npm ci
npm run build
cd ..
.venv\Scripts\python.exe -m pytest -q tests analysis/phase2/test_analysis.py
python scripts/serve.py
```

These export steps use the saved results and do not refit the research models. [Hosting notes](docs/HOSTING.md) describe the separate OpenAI Sites deployment.

The six linked views are Research Discoveries, Economic Signal Network, Predictive Atlas, Forecast Laboratory, Factor Inspector and Historical Replay. Metric, benchmark, period, target, horizon and model controls follow the evidence. The both-baseline comparator is the lower aggregate loss of AR and zero change for the selected task and period. Replay conceals its outcome and comparison-export outcome fields until reveal; the full research ledger remains available in the methods panel for analysis. This is a teaching interaction, not an access-control system.

## What the experiment found

The main run contains **34,476 test forecasts and 156 unscored latest projections**, with no invalid fits. Every primary task uses the same **221 eligible origins, January 2007–August 2025**, with five documented exclusions from the nominal window ending October 2025.

- **48 of 96** domain/horizon/target comparisons improve RMSE relative to AR. The largest domain gain is **6.93%**; the largest loss is **28.63%**.
- Only **8 of 96** improve RMSE relative to both AR and zero change: all are CPI tasks, and seven gains are below 1%. MAE gives 15 wins against both.
- Labor-factor unemployment at 12 months improves MAE against zero change by **2.86%**, but worsens RMSE by **40.01%**. April 2020 contributes **58.87%** of its squared error.
- **89 of 96** domain comparisons change the sign of their AR-relative RMSE skill across four origin periods; none beats both baselines in every period.
- Global3 improves all four unemployment tasks relative to AR, but worsens every production and CPI task.
- **Zero change beats AR and the factor models on every full-test production and unemployment horizon.** AR-relative improvement alone is insufficient evidence of a useful forecasting advantage.
- Nominal 80% empirical prediction intervals cover **58.82–86.43%** across the 156 tasks. Coverage is descriptive and not guaranteed for future data.

This is a revised-data pseudo-out-of-sample analysis. It does not reconstruct historical data vintages or publication lags. Overlapping outcomes, multiple comparisons and structural changes limit inference. No causal, significance or general superiority claim is made.

## Data and fixed design

The official source is the [Federal Reserve Bank of St. Louis FRED-MD page](https://www.stlouisfed.org/research/economists/mccracken/fred-databases). The unmodified monthly CSV has 126 series and 814 months, January 1959–October 2026. The official appendix supplies groups, descriptions and all seven transformation codes. Files, URLs, retrieval times and SHA-256 hashes are in `data/raw/source_manifest.json`.

The initial 1980–1998 coverage/variance screen retains 125 candidates; ACOGNO is excluded. Removing each exact target leaves 124 candidate predictors per outcome. Missing values are preserved until training-only mean imputation. There is no interpolation, winsorization or crisis removal.

| Design item | Fixed choice |
|---|---|
| Targets | INDPRO and CPIAUCSL: cumulative natural-log change ×100; UNRATE: percentage-point change |
| Horizons | Separate direct regressions for 1, 3, 6 and 12 calendar months |
| Target history | Current one-month change and five preceding changes, with intercept |
| Core models | AR, global3, one PC from each of eight official groups |
| Context models | Zero change, global1, joint8; fixed before held-out evaluation |
| PCA and scaling | Expanding sample from 1980 through origin minus horizon; full SVD, deterministic sign |
| Supervised rows | Anchors through origin minus horizon; labels must end at or before origin |
| Development | 72 origins, January 2000–December 2005 |
| Test | 221 common origins; 2007-01–2025-08 after eligibility exclusions |
| Intervals | Empirical 10th/90th percentiles of ≥60 earlier matured OOS errors, same task/model |
| Latest | September 2026; all latest actual/error fields remain null |

The latest one-month endpoint is already inside the snapshot and is labeled a historical-origin projection. Longer endpoints extend beyond the snapshot. Four endpoint forecasts do not define an intervening monthly forecast path.

Configuration: `config/experiment.yaml`. The pre-test receipt is `artifacts/forecast_freeze.json`, code commit `1b248c57556c1e3f51ae4373e931e43fb871aa93`. Later changes add the application, documentation and verification; the frozen scientific code hashes remain unchanged.

## Reproduce the Python analysis

Tested on Windows with Python **3.13.5**. Pinned dependencies are in `requirements.txt`; `requirements.in` describes the direct requirements. The models run efficiently on CPU with controlled BLAS threads. This project does not require an LLM or GPU inference.

```powershell
python -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt -e .
.venv\Scripts\python.exe scripts/restore_sources.py --check
.venv\Scripts\python.exe -m pytest -q
.venv\Scripts\python.exe scripts/reproduce.py --prefix reproduction
```

On macOS/Linux, replace `.venv\Scripts\python.exe` with `.venv/bin/python`. On OneDrive, `uv pip install --link-mode copy --python .venv\Scripts\python.exe -r requirements.txt -e .` avoids hard-link limitations. The original working environment was `.venv-run`; no environment is included in the submission archive.

`reproduce.py` verifies source hashes, audits and prepares data, runs development and test forecasts under **new IDs**, evaluates matured outcomes, and compares all saved scientific tables with the submitted run. A repeated prefix is rejected rather than overwriting results. New run IDs and timestamps differ; numerical values should agree within documented floating-point tolerance. Archive copies have no `.git` directory, so their new provenance may say `uncommitted`; the original frozen manifests and source hashes still identify the submitted calculation.

If source files are absent, `python scripts/restore_sources.py` retrieves only the two manifest-pinned URLs and accepts only the recorded lengths and hashes. It never silently substitutes the latest vintage. If a provider replaces/removes a pinned file, it stops with an explicit mismatch or download error. Original source files and extracted official appendices are included in this local coursework archive for reproducibility. Source-provider and third-party terms remain applicable; no blanket redistribution license is asserted. See [St. Louis Fed legal information](https://www.stlouisfed.org/about-us/legal-information).

For individual stages:

```powershell
python scripts/audit.py
python scripts/prepare.py
python scripts/backtest.py --run-id my-development --split development
python scripts/evaluate.py --run my-development
python scripts/backtest.py --run-id my-test --split test
python scripts/evaluate.py --run my-test --development my-development
```

Use the activated environment for these commands. The submission run is immutable in `artifacts/macrosignal-202611-v1`; its development calibration pool is `artifacts/development-final`. Optional moving-block bootstrap inference was deferred; no independent-error t-tests were substituted.

## Rebuild the frontend and figures

Tested with Node **24**. `package-lock.json` pins the npm dependency graph. Prepared `frontend/public/data` is included, so an ordinary source rebuild needs only:

```powershell
cd frontend
npm ci
npm run build
npm test
cd ..
```

Browser tests use the locally installed Microsoft Edge channel. On another platform, set an installed Playwright browser in `frontend/playwright.config.ts`. The production build itself has no browser-driver requirement. For development use `npm run dev` in `frontend`.

To regenerate the static evidence bundle from the submitted run:

```powershell
python scripts/figures.py
python scripts/export_frontend.py
python scripts/compact_frontend.py
python scripts/export_phase2.py
python scripts/report_phase2.py
```

`export_frontend.py` reconstructs 6,426 factor histories with their saved parameters and writes the complete static bundle. It intentionally targets the submitted run. Results from a new experiment must be explicitly selected and revalidated before replacing this bundle. `compact_frontend.py` removes JSON whitespace without changing values. The browser lazily requests one factor fit at a time. The main JSON is about 19.47 MB, so first load is heavier than subsequent interaction; this is a local research application.

`scripts/slides_phase2.mjs` is the current editable presentation source, authored with OpenAI's bundled Artifact Tool 2.8.129. It needs that authoring runtime and Presentations helper package, provided through `RUNTIME_NODE_MODULES`, `PRESENTATION_SKILL_DIR`, and `RUNTIME_PYTHON`; neither is needed to run the study or open/edit the delivered PPTX in PowerPoint. Set `PRESENTATION_OUTPUT_NAME` to a new name when regenerating a deck; validation deliberately refuses to overwrite a previously finalized output. `scripts/normalize_slide9_labels.py` removes redundant chart labels without changing chart data. `scripts/render_powerpoint.ps1 -Deck <candidate.pptx> -Render <render-directory> -Pdf <reading-copy.pdf>` exports through installed PowerPoint. Candidate reports and slides are staged under `tmp/phase2-delivery`; inspect and validate before replacing delivered copies. The original builders remain for historical reproducibility.

`python scripts/validate_phase2_delivery.py --stage all` checks all 71 protected hashes, independently recalculates 4,680 comparisons and verifies the delivered report and deck. `python scripts/package_phase2.py` builds a fresh inventoried archive without overwriting a prior archive.

## Demonstration

1. Start at Research Discoveries. Follow benchmark sensitivity into CPI and compare AR, zero change and both.
2. Explore the network across horizons. Select an edge to inspect its atlas, recorded factor or forecast evidence.
3. Investigate April 2020 unemployment. Compare the three forecasts before revealing the outcome. Distinguish the +23.6355 percentage-point prediction from the implied 38.4355% unemployment rate.
4. Reveal the actual −8.7 percentage-point change and compare MAE with RMSE. Omission diagnostics are retrospective sensitivity analyses; the full-sample result stays visible.
5. Inspect the rolling lab's origin versus outcome-maturity dating, then the qualified favorable CPI cases. Use `report/demo_fallback.html` if the live demonstration is unavailable.

## Independence and AI acknowledgement

MacroSignal's implementation, forecasting analysis and submitted outputs were developed for this course using the documented FRED-MD source panel. No previously submitted analysis was reused. OpenAI Codex assisted implementation, testing, visualization and drafting. Verification includes independent metrics, chronological leakage tests, clean reproduction, browser tests and inspection of exported pages/slides. This is the course's Option B use of AI to build an analytical product; AI does not generate the forecasts.

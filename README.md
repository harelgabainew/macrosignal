# MacroSignal

**When More Information Isn't Enough** — Mapping Economic Predictive Information Across Time. A CSCI E-116 revised-data pseudo-out-of-sample forecasting investigation with a standalone React application.

The implementation through `de71b55` was reviewed and approved overall. Final refinements preserve its scientific design and all 71 protected inputs. Start with one of these three pathways.

## A. Explore the application

Extract the complete submission ZIP, open a terminal in its `macrosignal` folder, and run:

```powershell
python scripts/serve.py
```

Open **http://127.0.0.1:4173**. Only a standard Python installation and a modern browser are needed. No dependency installation, Node, account, API key, model fitting or external network connection is required. Stop with Ctrl+C. If the port is occupied, use `python scripts/serve.py --port 4174` and open the corresponding URL. Serve the files locally rather than opening `index.html` directly.

The six linked views are Research Discoveries, Predictive Atlas, Signal Network, Forecast Laboratory, Factor Inspector and Historical Replay. Controls appear where they affect the content and preserve shared selections. Start with the neutral April 2020 question, then compare the forecasts and reveal the actual outcome. Re-selecting an episode conceals it again. The full research ledger remains available through Method & data; replay concealment is a teaching interaction.

| Deliverable | File |
|---|---|
| Research report, 15 pages | [PDF](report/MacroSignal_Report.pdf) and [editable Markdown](report/MacroSignal_Report.md) |
| Presentation, ten slides | [Editable PowerPoint](report/MacroSignal_Presentation.pptx) and [PDF](report/MacroSignal_Slides.pdf) |
| Narration, 1,049 words | [Timed script](report/presentation_script.md), estimated 9:10 including pauses/demo |
| Short demonstration | [Exact steps](report/demo_instructions.md) and [static fallback](report/demo_fallback.html), which opens directly without a server |
| Additional findings | [Phase II reading copy](analysis/phase2/FINDINGS.html) and [tables](analysis/phase2/tables) |
| Delivery evidence | [Readiness](docs/READINESS.md) and [final refinement journal](docs/final_refinement_journal.md) |

The archive is self-contained. GitHub and the owner's authenticated hosted website are optional access routes, not requirements for grading. Rehearsal and recording are presenter actions; the stated duration is an estimate.

## B. Review the scientific methodology

The scientific implementation is modular Python. No notebook is necessary to review it.

| Responsibility | Actual implementation |
|---|---|
| Initial acquisition and provenance | `scripts/download.py`; pinned URLs, sizes and hashes in `data/raw/source_manifest.json` |
| Verify or restore exact original sources | `scripts/restore_sources.py` (`--check` uses local files only) |
| Parse source and official groups | `src/macrosignal/data.py::read_source`; `scripts/audit.py` |
| Seven transformations and target definitions | `src/macrosignal/transforms.py::transform`, `history`, `labels`, `endpoint` |
| Initial screening and common-origin eligibility | `scripts/prepare.py`; decisions in `data/processed/eligibility.json` |
| Training-only scaling, imputation and PCA | `src/macrosignal/factors.py::fit_factors` |
| Direct regression estimation | `src/macrosignal/models.py::ols` and the engine in `src/macrosignal/backtest.py` |
| Expanding chronological forecasts and saved fits | `src/macrosignal/backtest.py::run`, `save_fits`; CLI `scripts/backtest.py` |
| Outcome attachment and matured-error intervals | `src/macrosignal/evaluate.py::attach`, `intervals` |
| MAE, RMSE, bias, skill and rolling summaries | `src/macrosignal/evaluate.py::metrics`, `evaluate`; CLI `scripts/evaluate.py` |
| Phase II descriptive comparisons | `analysis/phase2/analyze.py`: benchmark, metric, horizon and temporal stages |
| Scientific checks | `tests/` and `analysis/phase2/test_analysis.py`: independent metrics, chronological leakage, exact factor projection and analytical safeguards |
| Delivery claim checks | `scripts/validate_phase2_delivery.py`: independently calculates all 4,680 comparisons and checks report/deck exhibits |

Fixed specification: `config/experiment.yaml`. Original pre-test receipt: `artifacts/forecast_freeze.json`, commit `1b248c57556c1e3f51ae4373e931e43fb871aa93`. Submitted test evidence: `artifacts/macrosignal-202611-v1`; development calibration pool: `artifacts/development-final`. Hash inventory: `analysis/phase2/input_hashes.json`.

The November 2026 FRED-MD snapshot has 126 series and 814 months. Screening retains 125 candidates, then excludes each exact target, leaving 124 predictors per outcome. Targets are production and CPI cumulative natural-log changes ×100, and unemployment changes in percentage points. Separate direct regressions cover 1, 3, 6 and 12 months. Each uses the current monthly target change and five prior changes. Scaling/PCA and supervised anchors end at origin minus horizon; outcomes must mature by the origin. All 13 specifications use 221 common test origins, January 2007–August 2025, after five coverage exclusions. The ledger contains 34,476 scored test forecasts and 156 unscored latest projections.

Three findings guide the presentation: 48/96 domain–target–horizon comparisons beat AR on full-test RMSE, but only 8/96 beat both baselines; labor factors at twelve-month unemployment improve MAE against zero by 2.86% while worsening RMSE by 40.01%; April 2020 contributes 58.87% of that model's squared error. Across four origin periods, 89/96 comparisons change their AR-relative RMSE sign. All results remain descriptive. Revised data, unmodeled release lags, overlapping outcomes and multiple comparisons limit inference.

“Both” uses the lower aggregate AR or zero loss for the selected target, horizon, period and metric. Positive skill beats both; negative skill loses to the better baseline, not necessarily both. It never chooses a different baseline per observation. Small gains do not establish statistical significance or future superiority, and network connections are not causal.

## C. Reproduce the research

The validated environment uses **Python 3.13.5 on Windows**. The package declares Python ≥3.11, but other Python/platform combinations have not received this clean-environment validation. Dependencies are pinned in `requirements.txt`; `requirements.in` identifies direct requirements. Model calculations use CPU, with controlled BLAS threads. No GPU, LLM, API key or newly downloaded dataset is needed.

From a fresh extracted `macrosignal` directory:

```powershell
python -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt -e .
.venv\Scripts\python.exe scripts/restore_sources.py --check
.venv\Scripts\python.exe -m pytest -q tests analysis/phase2/test_analysis.py
.venv\Scripts\python.exe scripts/validate_phase2_delivery.py --stage all
.venv\Scripts\python.exe scripts/reproduce_submission.py --output ../reproduction
```

On macOS/Linux, the environment executable is `.venv/bin/python`. Dependency installation may require internet or a populated package cache. Application viewing and research execution after installation use packaged local data. Source files include the raw CSV and official appendix; their exact bytes must pass manifest checks. If a source is missing, `restore_sources.py` without `--check` retrieves only the pinned URLs and rejects any changed content. Source-provider terms remain applicable; no blanket redistribution license is asserted.

The first tests and delivery validator verify saved artifacts. They do **not** regenerate the original experiment. The final orchestration command performs regeneration:

1. Verify all 71 protected input hashes and reject an existing output directory.
2. Copy scientific inputs into `../reproduction/forecasting`. Call the existing modular source check, audit, preparation, development backtest/evaluation and test backtest/evaluation under new run IDs. Compare seven scientific tables per run, including the intentionally empty development rolling table.
3. In a separate `../reproduction/descriptive` copy, call the four original Phase II stages in order. Recreate their tables, figures and logs from the frozen ledger and compare every submitted analytical CSV.
4. Write `../reproduction/reproduction_receipt.json` and per-stage logs. Confirm the submitted hashes still match.

Expected forecast results are in `forecasting/artifacts/replica-development` and `forecasting/artifacts/replica-test`. Phase II results are in `descriptive/analysis/phase2`. New run IDs, runtime/provenance metadata and graphical file metadata may differ. Scientific table comparisons use absolute tolerance `1e-10` and relative tolerance `1e-12`; sample dates and table structures must agree. Regeneration estimates the same fixed models in isolated copies solely for reproducibility. It does not retune models or replace submitted fits. If repeating the command, choose a new output directory; existing results are deliberately preserved.

The fresh Windows/Python 3.13.5 installation took **205.8 seconds**, using downloads and the package cache. The corrected complete regeneration took **111.3 seconds**: 94.3 for the original experiment and 16.3 for the four Phase II stages, plus orchestration/comparison overhead. All 14 original tables matched within tolerance, and all 27 Phase II CSVs were byte-identical. The fresh environment passed 30 scientific tests in 22.68 seconds. Runtime varies by computer, filesystem and cache. `docs/final_reproduction_validation.json` records the installation, initial orchestration issue, corrected full run, package versions and exact results.

### Optional source rebuild

The archive stores the complete static dataset once, in `frontend/dist/data`, to avoid duplicating thousands of files. Scientific verification can read it there. To rebuild the frontend from the archive, copy those exact bytes into Vite's source cache first:

```powershell
python scripts/restore_frontend_cache.py
cd frontend
npm ci
npm run build
npm test
```

This optional pathway requires Node 24/npm. Browser tests use installed Microsoft Edge; another platform needs an installed Playwright browser and a corresponding channel setting in `frontend/playwright.config.ts`. Neither Node nor a browser driver is needed for pathway A.

A Git clone omits generated data/build output. After Python setup, run `scripts/export_frontend.py`, `scripts/compact_frontend.py` and `scripts/export_phase2.py`, then the npm commands above. Export reconstructs 6,426 factor histories from saved parameters without fitting models or rounding values. The approximately 19.47 MB main JSON makes the initial load heavier than later navigation.

`scripts/report_phase2.py` produces candidate report sources/PDF under `tmp/final-delivery`. `scripts/refine_presentation.mjs` applies the final edits to the existing editable deck using OpenAI's bundled Artifact Tool and Presentations helpers; its runtime variables are documented in the script. `scripts/presentation_refinement.json` contains the spoken text. `scripts/preserve_slide_chart_parts.py` preserves exact native worksheet evidence through import. Installed PowerPoint can export the deck through `scripts/render_powerpoint.ps1`. These authoring tools are optional; the delivered PDFs and PPTX are ready to read/edit. Earlier builders remain as historical source.

## Independence and AI acknowledgment

MacroSignal's implementation, forecasting analysis and outputs were developed for this course using the documented FRED-MD panel. No previously submitted analysis was reused. OpenAI Codex assisted coding, debugging, descriptive analysis, testing, visualization and drafting. Conventional statistical models generated the economic forecasts. The application fulfills course Option B through an interactive, inspectable forecasting product.

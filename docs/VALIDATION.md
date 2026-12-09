# Validation evidence

Validation was performed on 9 December 2026. The current Phase II delivery is supported by the following receipts. The earlier clean-refit evidence below remains historical evidence for the unchanged scientific run.

| Current Phase II check | Observed result | Receipt |
|---|---|---|
| Scientific and analysis suites | 30 passed in 8.14 seconds; no model refits | `phase2_final_validation.json` |
| Complete final browser suite | 12 passed in 28.5 seconds, zero skipped, flaky or failed; includes standalone fallback and lossless hosting encoding | `phase2_final_validation.json` |
| Independent ledger checks | All 4,680 comparison rows, 71 protected hashes, four native slide charts, 32 heatmap cells and important report tables | `phase2_all_numeric_validation.json` |
| Presentation and visual review | 10 editable slides, four native charts, two tables, four embedded workbooks; every slide inspected | `phase2_presentation_validation.json` |
| Report visual review | 15 pages; every page inspected, figure aspect ratios and formula superscript repaired | `phase2_report_visual_validation.json` |
| Account-free package launch | Fresh extraction: 30 scientific tests in 9.11 seconds; refreshed final build: 12 browser tests in 28.5 seconds; standard-library server with site packages disabled | `phase2_clean_package_validation.json` and submission `package_receipt.json` |
| Hosted factor transport | All 6,426 files and 3,483,447 history rows decode exactly; 55,735,152 bytes saved | `phase2_hosted_encoding_validation.json` |

The final app tests exercise 360 task/metric/comparator/period selections, all 24 network edges, keyboard navigation, linked controls, exact factor fits, maturity timing, concealed replay exports, favorable CPI presets and six mobile views. External network traffic is blocked for offline tests. The static fallback also opens directly as a file on desktop and mobile with all seven embedded images loaded.

## Preserved original validation

| Layer | Observed result | Receipt |
|---|---|---|
| Python scientific and browser-bundle tests | **21 passed**; transformations, chronology/mutation, interval maturity, matched samples, frozen hashes, metrics and cached evidence | `tests/`; clean frontend log |
| Independent clean environment | Offline installation of pinned packages, full development and test refits, 14 scientific tables matched | `clean_run_receipt.json`, `clean_run_log.txt` |
| Frontend from clean source | `npm ci --offline`, TypeScript/Vite production build, 4 browser tests passed, no skipped/flaky tests | `frontend_acceptance.json`, `clean_frontend_log.txt` |
| Report/deck numerical checks | All displayed benchmark RMSE values, key findings, 32 native atlas cells and both chart caches agree with saved data | `deliverable_validation.json` |
| Presentation file | 10 slides, 10 notes parts, 4 native editable tables, 2 native charts, 2 embedded workbooks; finalizer passed | `presentation_validation_summary.json` |
| Visual exports | Every report page and slide inspected; PowerPoint opened and rendered the final deck | journal; `report/MacroSignal_Slides.pdf` |

The clean pipeline uses another virtual environment and directory, not the original editable installation. Python packages were installed from the local uv cache and all source data came from the pinned files. Development and test predictions, scored rows, metrics, factor fits, weights, diagnostics and rolling tables agree at `atol=1e-10, rtol=1e-12` after excluding only the deliberately different `run_id`. Development's empty rolling table is checked as an intentional empty artifact. Timestamps, runtimes and newly created provenance identities are not expected to match.

The browser suite checks every target/horizon atlas selection against exported values, negative-skill labeling, predefined periods, CSV download and reset; replay conceal/reveal without changing forecasts, including concealed comparison-export outcomes; latest historical/future endpoint labeling; exact factor references and component switching; and 390-pixel overflow with external network blocked. Independent Python tests compare the full exported forecast/metric tables with their source CSVs and reconstruct cached scores for 54 target/cutoff/group fits, including all three global components.

The final bundle tests cover both valid states and methodological failure fixtures. All real fits succeeded and all test intervals had sufficient calibration; unavailable states are verified with constructed tests where real observations do not exercise them. Tests do not establish unbiased real-time performance, statistical significance or future interval coverage.

During validation, infrastructure checks exposed an empty development rolling CSV, JSON-null versus CSV-missing representations, a Windows console encoding issue, and presentation-helper configuration requirements. These were corrected in verification/export utilities. No research prediction, frozen model choice or source data was changed to make validation pass. The Vite build's empty React chunk and terminal-color messages are harmless tooling warnings; the resulting application passed its acceptance tests.

See the package manifest for each delivered file's hash and the package receipt for a complete ZIP integrity check. Phases 0 and 1 were reviewed and approved. Technical checks establish neither a graded outcome nor a live presentation or Canvas upload.

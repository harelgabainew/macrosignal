# Validation evidence

Validation was performed on 9 December 2026. The recorded checks distinguish the scientific calculation, presentation of those calculations and application behavior.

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

See the package manifest for each delivered file's hash and the package receipt for a complete ZIP integrity check. No student review, graded outcome, live presentation or Canvas upload is inferred from these technical checks.

# MacroSignal Phase II research review

Start with [FINDINGS.html](FINDINGS.html), the offline reading copy with embedded figures. Editable source: [FINDINGS.md](FINDINGS.md). Read the [story proposal](STORYTELLING_PLAN.html) after the findings.

This folder preserves the **Phases 0 and 1 analytical record**, reviewed and approved by Gabai on 9 December 2026. That review is complete. Its verified tables now support the implemented Phase II application, report and presentation; see the [delivery journal](../../docs/phase2_delivery_journal.md). The saved experiment and derived measurements remain unchanged. The original story outline is retained as the approved planning snapshot; the subsequent brief moved the April 2020 question to the opening slide.

## Contents

- `analyze.py`: four sequential descriptive stages, using saved forecasts only.
- `test_analysis.py`: independent checks against the original scientific artifacts.
- `tables/`: full-precision derived comparisons, ranks, contributions, period diagnostics, rolling maturity and historical examples.
- `figures/`: eight inspected charts in PNG and SVG.
- `logs/`: actual structured execution outputs.
- `JOURNAL.md`: explanation before each stage and interpretation of observed outputs before the next.
- `input_hashes.json`, `validation.json`, `claims.json`: immutable-input checks, actual test result and key findings.
- `write_findings.py`: generates both editable review documents and their self-contained HTML reading copies.

## Reproduce from the existing project

Use the project's pinned Python environment. From the `macrosignal` directory:

```powershell
.venv-run\Scripts\python.exe analysis\phase2\analyze.py benchmark
.venv-run\Scripts\python.exe analysis\phase2\analyze.py metric
.venv-run\Scripts\python.exe analysis\phase2\analyze.py horizon
.venv-run\Scripts\python.exe analysis\phase2\analyze.py temporal
.venv-run\Scripts\python.exe -m pytest -q tests analysis\phase2\test_analysis.py
.venv-run\Scripts\python.exe analysis\phase2\write_findings.py
```

For a fresh clone, create the environment using the root README and substitute its Python path. These stages do not download data, fit models or change the original metrics. The temporal stage performs the most work because it independently checks every saved rolling window. It stays within the existing local dataset.

The review ZIP contains this folder, not a duplicate of the frozen source data or Python environment. Rerunning requires the existing project or the complete course submission. Viewing the HTML findings requires no server, dependencies or external network access. CSV links use files bundled beside the reading copies.

Historical commits, old releases and the original review bundle remain preserved. The research repository is public at the user's request. Administrative audit material is excluded from the coursework package.

The analysis is retrospective. Both-baseline comparisons choose the lower aggregate loss after evaluation, and influence omissions are diagnostics only. Origin-period labels do not describe pure endpoint regimes. Revised data and unmodeled release lags remain limitations.

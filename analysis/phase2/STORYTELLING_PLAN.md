# MacroSignal: proposed storytelling structure

**Status: Phases 0 and 1 were reviewed and approved by Gabai on 9 December 2026. That review is complete.** This document preserves the analytical planning snapshot. Its future-tense implementation descriptions refer to that earlier stage. The subsequent approved brief opens with April 2020; the implemented application, revised report and ten-slide presentation are documented in [the delivery journal](../../docs/phase2_delivery_journal.md).

This is a proposal for review, not a redesigned deck. It preserves the frozen experiment and uses the verified Phase II findings. The ten-slide total includes the opening slide. Estimated speaking and demonstration time is **570 seconds (9 minutes 30 seconds)**, leaving 30 seconds for transitions within the course's ten-minute limit. Timing has not been rehearsed or recorded.

## Narrative

Begin with a question the audience can answer intuitively: if we observe more of the economy, should a forecast improve? Establish just enough of the experiment to make the comparison credible. Then reveal three changes in perspective: the benchmark reduces 48 apparent gains to eight; the loss function changes which model looks best; a single observed reversal explains much of the squared-error penalty. Use the interactive product to show how historical periods alter the conclusion further. End with conditional findings rather than a winning-model recommendation.

The horizon evidence is part of this story, but there is no general pattern that longer horizons make economic domains more useful. Preserve that negative result.

## Ten-slide outline

| Slide | Seconds | Central message | Audience purpose | Proposed visual | Evidence |
| --- | --- | --- | --- | --- | --- |
| 1 | 40 | Can more economic information make forecasts worse? | Open with the research question and invite a prediction. | One question, with the two baselines introduced in speech. | Question; no new numerical claim |
| 2 | 40 | Eight economic domains, three forecasting outcomes | Explain the possible information links before showing results. | Simple network of candidate comparisons, with no causal arrows. | 126 source indicators; 8 domains; 3 targets |
| 3 | 60 | PCA compresses variation; the forecast tests usefulness | Explain one domain PC, three global PCs and the shared target-history controls. | Compact model equation and one factor illustration. | PC objective differs from prediction loss; fixed six-value target history |
| 4 | 55 | Every model faces the same chronological test | Establish outcome maturity, common dates and revised-data limits. | Timeline: development, frozen specification and expanding evaluation. | 221 common origins; 34,476 test forecasts; 1/3/6/12 months |
| 5 | 65 | Useful information depends on the target and horizon | Show small and negative effects and the limits of global factors. | Shared-scale horizon atlas, with two highlighted comparisons. | CPI stock +2.46% at h=1 and -0.26% at h=12; Global3 wins no task against the stronger aggregate RMSE baseline |
| 6 | 70 | Forty-eight positive comparisons become eight | Reveal that the conclusion depends on the comparator. | AR versus both-baseline count comparison, then identify CPI. | 48/96 versus 8/96; seven of eight remaining gains below 1% |
| 7 | 65 | The loss function changes the preferred model | Let the audience compare average absolute error with squared-error loss. | Unemployment h=12: labor versus zero, MAE and RMSE panels. | MAE -2.86%; RMSE +40.01% relative error change |
| 8 | 65 | One missed reversal dominates the squared-error result | Reveal the April 2020 labor forecast and connect it to aggregate error. | Point forecast +23.636 pp, actual -8.700 pp, then 58.87% contribution. | Retrospectively chosen example; retain the observation in the main score |
| 9 | 65 | Investigate the conditions behind a positive result | Use the product to switch benchmark and inspect period instability. | Proposed guided demo, with a static fallback from the verified figures. | Global3 UNRATE h=12: +15.59% versus AR in 2020-21, -60.45% versus both; -26.11% versus AR from 2022 onward |
| 10 | 45 | More information helps conditionally, without a durable winner | State the contribution, negative results and limits. | Four concise findings and one future-study boundary. | 89/96 AR-relative sign changes across periods; none beats both in every period |

## Mathematics to preserve

Slide 3 should show a readable direct-forecast equation: future h-month change = intercept + six target-history terms + factor term(s) + error. Explain that each horizon has its own equation. A domain model has one PC; Global3 has three. PCA maximizes explained predictor variance, whereas the forecast is evaluated on future error.

Slide 4 should show `PCA/anchor cutoff = origin − horizon` and `training outcome endpoint ≤ origin`. Label the pinned revised-data study explicitly. Show RMSE and MAE definitions when their distinction first matters; use percentage points for unemployment and log points for production/CPI.

Define both-baseline skill as comparison with the lower **aggregate** loss of AR and zero within the selected target, horizon, period and metric. Do not imply that this baseline can be selected in advance or separately after observing each outcome.

## Proposed demonstration after approval

Start with CPI, one month, stock factors, full test, RMSE. Switch AR to both and show that the +2.46% gain survives, while most domain positives elsewhere do not. Move to unemployment, twelve months, labor and compare MAE with RMSE. Replay April 2020, hide the actual initially, then reveal -8.7 pp and connect it to the squared-error contribution. Finish with Global3 unemployment at twelve months and the four historical origin periods.

Every future discovery card should populate all relevant controls. Planned evidence states:

| Discovery | Target | Horizon | Model | Period / origin | Comparison |
| --- | --- | --- | --- | --- | --- |
| Benchmark sensitivity | CPIAUCSL | 1 | domain_8 | all | RMSE; both |
| Metric reversal | UNRATE | 12 | domain_2 | all; replay 2020-04 | MAE and RMSE; zero |
| Horizon differences | CPIAUCSL | 1 then 12 | domain_8 | all | RMSE; AR |
| Temporal instability | UNRATE | 12 | global3 | 2020-2021 then 2022-onward | RMSE; AR then both |

The new metric, benchmark, discovery and rolling controls do not exist yet. Until they are implemented and tested, use the saved figures as the demonstration fallback rather than presenting the outline as working functionality. A predictive network should encode observed comparisons, including negative and near-zero skill, without causal language.

## Which findings deserve the most time?

1. **Benchmark sensitivity:** verified 48/96 versus 8/96, with the size and target of the remaining gains visible.
2. **Metric sensitivity and extreme error:** four zero-RMSE/factor-MAE reversals, illustrated with 12-month unemployment and April 2020.
3. **Conditional horizon patterns:** small domain gains coexist with negative global-factor results; no universal horizon trend emerges.
4. **Temporal instability:** 89/96 AR-relative sign changes across periods, and no domain comparison improves on both baselines in all four periods.

The first two are the clearest presentation discoveries. Use the other two to test their scope and keep the conclusions defensible. The rolling maturity chart is a useful methods detail or optional product explanation, not an additional main-slide topic.

## A constructive example without overstating success

Keep February 2022 CPI at twelve months available as a second replay: housing factors predict 5.179 log points versus 5.787 actual, absolute error 0.608 versus AR's 0.772. Explain that this is a selected example of a modest improvement. October 2008 CPI shows why a relative gain can still be an inaccurate forecast. The complete selection rules and intervals are in `tables/historical_episodes.csv`.

## Report revision outline for a later phase

Retain the existing technical definitions, provenance and validation. Reorganize the eventual narrative around motivation, the fair experiment, the benchmark contrast, metric sensitivity, horizon/target differences, period instability and the interactive investigation. Keep methods and limitations adjacent to the conclusions they qualify. The current 12-page report is within the course's 5–20-page range; no narrative revision was made in this round.

## Design and claim boundaries

Preserve MacroSignal's colors and visual identity. Give each slide one central message, large charts and a single readable source line. Put technical file locators and detailed selection rules in speaker notes. Keep a concise AI acknowledgment on the closing slide or its notes, with the report carrying the full acknowledgment.

Do not describe the best retrospective domain as a validated future winner, count small gains as significant, equate origin periods with pure economic regimes, call the study real-time, infer causality from PCA weights or network edges, or treat error-based omissions as cleaned primary data. High errors are findings to explain, not observations to hide.

The Phases 0 and 1 review is complete. The subsequent approved implementation is documented in the delivery journal; this outline remains the historical planning record.

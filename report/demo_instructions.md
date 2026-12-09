# Slide nine: short demonstration

Allow about 20 seconds for clicks within the 65-second narration slot. Timing is estimated until rehearsed. This demonstration follows the outcome reveal on slide eight; it does not repeat the replay.

Before presenting, run `python scripts/serve.py` from the extracted `macrosignal` folder. Open `http://127.0.0.1:4173`. Select **Predictive atlas**, then set Outcome **Unemployment**, Horizon **12 months**, Information set **Global PCA · 3 factors**, Loss function **RMSE · large-error sensitive**, Benchmark **AR · target history**, and Origin period **2020-2021**. Leave this state open in a browser tab. Open `report/demo_fallback.html` in another tab as the fallback. Neither requires an account or external network access.

1. Point to Global3's **+15.59%** RMSE skill against AR. Change Benchmark to **Both baselines · lower aggregate loss**. The evidence becomes **−60.45%**, with model RMSE **5.4766 pp** and comparator RMSE **3.4132 pp**. The better aggregate baseline is zero change. The same 24 origins support both readings.
2. Open **Signal network**, leaving horizon, loss, comparator and period unchanged. Select the **Labor market → Unemployment** edge, or the Unemployment button in the Labor market row of the accessible table. The evidence panel updates to labor RMSE **7.0448 pp**, comparator **3.4132 pp**, and skill **−106.40%**. Point to the matched-origin count of **24**.

Stop the demonstration and return to slide ten. The interpretation is that a positive result needs its comparator and sample attached; selecting a relationship exposes the underlying losses. Negative skill against Both means worse than the better baseline. It does not automatically mean worse than both baselines.

If the application does not open, use **demo_fallback.html**. Its three panels show the exact starting state, comparator change and selected network evidence. Slide nine's editable chart preserves the Global3 benchmark reversal and wider period context. No additional page or network request is required.

CAP 2500. PASSBAR: ONE new falsifiable delta, >=2 BOARD cites, condition-for-success, tables>=40%. Verdict LAST.
RULE 52 (operator 2027-01-02): WR>60%, PF>1, DD<2.5%, >=200 rt/yr are THRESHOLDS / BUDGETS, NOT minimax goals. SPEND DD toward 2.5% and WR/PF slack to maximize cadence + net. Within-bound differences are NOT rankings; cost2/3, OOS, AUC, nulls are diagnostics only, never pass criteria. No margin requirement.
| Frozen Rule46 (HR963) | spec |
|---|---|
| Data | OANDA XAUUSD 15m, $1000, 2006-03-20..2026-12-11 (20.724703y, 499928 bars) |
| Exits/cost | +4% arm, peak-2pp trail, 2.5% stop/0-3.9% dead zone, 20:45 UTC flat, 5% equity, L+S, 0.04%/side+0.002 slip, oppBars=0 |
| PASS thresholds | yr>=200, WR>60, PF>1, DD<2.5; maximize cadence + net inside |
| Baselines (rule46-core.js) | yr / WR / PF / DD / net on $1k |
| [HR973 R] shipped | 9.46 / 62.24% / 1.861 / 0.91% / +38.72 |
| EXTREME_324 / 1082 | 324.44/46.48%/0.833/22.00%/-191.92 ; 1088.07/46.61%/0.841/57.24%/-541.72 |
| HR1006 frontier (6598 sims) | 21.62/yr WR62.72 PF1.514 DD1.89 +56.82 (diag OOS54.40 c2PF1.326) |
| HR1006 DD spend | 0.91% (36% budget) -> 1.89% (76%) buys +12.16/yr, +18.10 net |
| HR1005 Luna news embargo | 5910 ev/55 blocked; E313.35/yr PF0.837; lift -.0027 FALSIFIED |
| HR1005 Haiku USD4h halves | H1 lift 0, H2 +.0041 CI crosses 0 FALSIFIED |
| Capacity / axis union | 40f GBDT OOS AUC .524 vs req .6675; 31 axes union .5071 < null .5166 |
| Oracle (NON-CAUSAL, K=4145) | 324 pool WR75.39 PF23.07 DD0.03 (61.64%); 1082 pool WR100 (18.38%) |
| Cost | 0.08032% rt = 0.1168R; ceiling .01755% rt (4.58x); zero-cost WR53.09<60 |
Local: OANDA 15m/1m +127 cross, footprint, FF cal. Dump [HR973 R], compile clean, TV pending.
SEAT: luna (EXPERIMENTALIST/RETRIEVER). ONE genuinely NEW falsifiable delta SPENDING DD/WR/PF slack to raise cadence toward 200/yr (not lowering DD), implementable from local data. Use web search + thinking. Change | predicted effect | condition-for-success | falsifier | cost | >=2 BOARD cites. Tables>=40%. Verdict LAST.
Count 1006.
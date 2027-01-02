CAP 2500. PASSBAR: ONE new falsifiable delta, >=2 BOARD cites, condition-for-success, tables>=40%. Verdict LAST.
RULE 52: WR>60%, PF>1, DD<2.5%, >=200 rt/yr are THRESHOLDS / BUDGETS, NOT minimax goals. SPEND DD toward 2.5% and WR/PF slack to maximize cadence + net. Within-bound differences are NOT rankings; cost2/3, OOS, AUC, nulls are diagnostics only, never blockers. No margin requirement.
| Frozen Rule46 + PASS | spec |
|---|---|
| Data/exits | OANDA XAUUSD 15m, $1000, 2006-03-20..2026-12-11 (20.724703y); +4% arm, peak-2pp trail, 2.5% stop/0-3.9% zone, 20:45 UTC flat, 5% equity, L+S, 0.04%/side+0.002 slip, oppBars=0 |
| PASS thresholds | yr>=200, WR>60, PF>1, DD<2.5; maximize cadence + net inside |
| Exact-core baselines (rule46-core.js) | yr / WR / PF / DD / net $1k |
| [HR973 R] shipped | 9.46 / 62.24% / 1.861 / 0.91% / +38.72 |
| EXTREME_324 / EXTREME_1082 | 324.44/46.48%/0.833/22.00%/-191.92 ; 1088.07/46.61%/0.841/57.24%/-541.72 |
| HR1007 shippable frontier | 34.40/yr WR61.15 PF1.587 DD1.73 +83.16 (diag OOS55.73) ; balanced 31.60/yr WR63.51 PF1.715 DD1.31 +85.70 (OOS59.76) |
| DD spent so far | shipped 0.91% (36% budget) -> 1.73% (69%) buys +24.94/yr and +44.44 net |
| HR1007 binding bound | Friday top 25.04/yr; drop WR>60 -> 100.94/yr WR48.85; drop all quality -> 212.21/yr WR46.16. WR>60 is BINDING: need ~+11.15pp causal WR lift at ~100-200/yr |
| HR1007 cross / silver | 14 OANDA 60m 0/14; XAG 15m 0/72; gold+silver portfolios fail |
| HR1007 Luna pullback add-on | FALSIFIED on exact-core parity: 31.60->125.98/yr but WR 63.51->55.99 and DD 1.31->2.59; top34 34.40->82.17/yr WR61.15->56.02 |
| HR1006 +2% arm / HR1005 news | FALSIFIED (no cadence gain; lift -.0027) |
| Capacity / 31 axes | 40f GBDT OOS AUC .524 vs req .6675; axis union .5071 < null .5166 |
| Oracle (NON-CAUSAL, K=4145) | 324 pool WR75.39 PF23.07 DD0.03 (61.64%); 1082 pool WR100 (18.38%) |
| Cost | 0.08032% rt = 0.1168R (R=avgLoss 0.68771%, NOT 2.5% stop); ceiling .01755% rt; zero-cost WR53.09<60 |
Local: OANDA 15m/5m/1m, cross, footprint, FF cal. Dump [HR973 R] clean, TV pending.
SEAT: luna (EXPERIMENTALIST/RETRIEVER). ONE genuinely NEW falsifiable delta lifting causal WR>60 at ~100-200/yr inside PF>1/DD<2.5 (not another add-on that breaks WR; not within-bound DD tuning). Implementable from local OANDA 15m/5m/1m with next-bar fills. Use web search + thinking. Change | predicted effect | condition-for-success | falsifier | cost | >=2 BOARD cites. Tables>=40%. Verdict LAST.
Count 1008.
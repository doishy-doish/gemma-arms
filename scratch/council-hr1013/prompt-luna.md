CAP 2500. PASSBAR: ONE new falsifiable delta, >=2 BOARD cites, condition-for-success, tables>=40%. Verdict LAST.
RULE 52: WR>60%, PF>1, DD<2.5%, >=200/yr are THRESHOLDS/BUDGETS, NOT minimax goals. SPEND DD/WR/PF slack to maximize cadence+net; within-bound diffs NOT rankings; cost2/3/OOS/AUC/nulls diagnostics only.
| Frozen Rule46 + PASS | spec |
|---|---|
| Data/exits | OANDA XAUUSD 15m $1000, 2006-03-20..2026-12-11 (20.724703y); +4% arm, peak-2pp trail, 2.5% stop/0-3.9% zone, 20:45 flat, 5% equity, L+S, 0.04%/side+0.002 abs-price slip (0.2 ticks), oppBars=0 |
| PASS thresholds | yr>=200, WR>60, PF>1, DD<2.5; maximize cadence + net inside |
| Exact-core baselines (rule46-core.js) | yr / WR / PF / DD / net $1k |
| [HR973 R] shipped | 9.46 / 62.24% / 1.861 / 0.91% / +38.72 |
| EXTREME_324 / EXTREME_1082 | 324.44/46.48%/0.833/22.00%/-191.92 ; 1088.07/46.61%/0.841/57.24%/-541.72 |
| HR1007 shippable frontier | 34.40/yr WR61.15 PF1.587 DD1.73 +83.16 ; balanced 31.60/yr WR63.51 PF1.715 DD1.31 +85.70 |
| DD spend | shipped .91% (36%) -> 1.73% (69%) buys +24.94/yr +44.44 net |
| Binding bound | Friday top 25.04/yr; drop WR>60 -> 100.94/yr WR48.85; drop all quality -> 212.21/yr WR46.16. Need ~+11.15pp causal WR lift at ~100-200/yr |
| Cross | 14 60m 0/14; XAG 15m 0/72; portfolios fail |
| Luna falsified | 5x1m delayed conf 206.95/yr WR46.16 PF.705;  3m adverse-veto 300.08/yr WR46.57; path-eff 1.01/yr; pullback 125.98/yr WR55.99; sweep 6.32/yr WR44.27; failed-auction 69.43/yr WR38.57 PF.650, union 104.08/yr WR45.85 |
| Other falsified | past-perf gate E324 1-3/yr;  +2% arm; news embargo; GBDT OOS AUC .524; causal HTF WR45-47; GSR-z 230/yr WR47.7 PF.894; DoM 68/yr; round-level near$100 18.24/yr WR42.06 |
| Oracle (NON-CAUSAL) | K=4145: 324 pool WR75.39 PF23.07 DD0.03; 1082 pool WR100 |
| Haiku | range+5m trend WR down (bal 54.09); audit clean |
| Cost | 0.08032% rt = 0.1168R (R=avgLoss .68771% NOT 2.5% stop); 0.002 = absolute price/side NOT .002%; balanced ceiling .33124% rt; zero-cost WR53.09<60 |
Local: OANDA 15m/5m/1m, cross, FF cal. Dump [HR973 R].
SEAT: luna (EXPERIMENTALIST/RETRIEVER). ONE genuinely NEW falsifiable delta lifting causal WR>60 at ~100-200/yr inside PF>1/DD<2.5 (not another add-on that breaks WR, not within-bound DD tuning, NO lookahead: closed bars only). Implementable from local OANDA 15m/5m/1m. Use search. Change | predicted effect | condition-for-success | falsifier | cost | >=2 BOARD cites. Tables>=40%. Verdict LAST.
Count 1013.
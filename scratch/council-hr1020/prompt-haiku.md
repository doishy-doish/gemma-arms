CAP 2500. PASSBAR: ONE new falsifiable delta, >=2 BOARD cites, condition-for-success, tables>=40%. Verdict LAST.
RULE 52: WR>60%, PF>1, DD<2.5%, >=200/yr are THRESHOLDS/BUDGETS, NOT minimax goals. SPEND DD/WR/PF slack to maximize cadence+net; within-bound diffs NOT rankings; diagnostics not gates. ZERO configs pass all four.
| Frozen Rule46 + PASS | spec |
|---|---|
| Data/exits | OANDA XAUUSD 15m $1000, 20.724703y; +4% arm, peak-2pp trail, 2.5% stop/0-3.9% zone, 20:45 flat, 5% equity, L+S, .04%/side+.002 abs slip (.2 ticks), oppBars=0 |
| PASS thresholds | yr>=200, WR>60, PF>1, DD<2.5; maximize cadence + net inside |
| Exact-core baselines (rule46-core.js) | yr / WR / PF / DD / net $1k |
| [HR973 R] shipped | 9.46 / 62.24% / 1.861 / 0.91% / +38.72 |
| EXTREME_324 / EXTREME_1082 | 324.44/46.48%/0.833/22.00%/-191.92 ; 1088.07/46.61%/0.841/57.24%/-541.72 |
| HR1007 shippable frontier | 34.40/yr WR61.15 PF1.587 DD1.73 +83.16 ; balanced 31.60/yr WR63.51 PF1.715 DD1.31 +85.70 |
| DD spend | shipped .91% (36%) -> 1.73% (69%) buys +24.94/yr +44.44 net |
| Best QUALITY-passing (not all-4) | 41.79/yr WR60.85 PF1.741 DD2.42 +125.70 (maxLegs8, fridayOnly); all 367 prior fridayOnly; non-Friday best 7.14/yr |
| Friday ceiling | maxLegs<=4 grid 25.04/yr; maxLegs8 41.79/yr; drop WR>60 -> 100.94/yr WR48.85; drop all quality -> 212.21/yr WR46.16. Need ~+11.15pp causal WR lift |
| Cross | 14 60m 0/14; XAG 15m 0/72; portfolios fail |
| Luna falsified | range-exhaustion 1.35/yr; 5m sweep E_324 81.93/yr; early-NY 129.80/yr; sweep16 386.98/yr; adverse 300/yr |
| Other falsified | VWAP/CLV 0/144; 18:45 scratch WR49.53 PF.810 (non-shippable); confluence 30.35/yr; z-norm 0 qual; limit-entry 0 pass; 44 non-EMA families 0/176; GBDT .524 |
| Oracle (NON-CAUSAL) | K=4145: 324 pool WR75.39 PF23.07 DD0.03; 1082 pool WR100 |
| Haiku | HR1016 + HR1019 label catches ACCEPTED (+2); HR1017/1018 audits clean |
| Cost | .08032% rt=.1168R (R=.68771%); .002 abs/side; bal ceiling .33124%; zero-cost WR53.09<60 |
Local: OANDA 15m/5m/1m, cross, FF cal.
SEAT: haiku (AUDITOR/AGGREGATION). Either catch ONE real arithmetic/measurement error in HR1018/1019 (do NOT repeat settled 0.0321R, 20.7284y span, re-arm, E324 cost-ceiling conflict, 0.002 absolute-price slip convention, or the now-fixed all-four vs quality-only label) OR ONE new falsifiable delta lifting WR>60 at >=150/yr inside PF>1/DD<2.5 WITHOUT modifying frozen Rule46 exits/sizing. Same format. Tables>=40%. Verdict LAST.
Count 1020.
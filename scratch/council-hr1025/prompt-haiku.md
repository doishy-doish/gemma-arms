CAP 2500. PASSBAR: ONE new falsifiable delta, >=2 BOARD cites, condition-for-success, tables>=40%. Verdict LAST.
RULE 52: WR>60/PF>1/DD<2.5/>=200yr are THRESHOLDS, not minimax goals. SPEND slack to maximize cadence+net; within-bound diffs not rankings; diagnostics not gates. ZERO pass all four.
| Frozen Rule46 | spec |
|---|---|
| Data/exits | OANDA XAUUSD 15m $1000, 20.724703y; +4% arm, peak-2pp trail, 2.5% stop/0-3.9% zone, 20:45 flat, 5% equity, L+S, .04%/side+.002 abs slip (.2 ticks), oppBars=0 |
| PASS | yr>=200, WR>60, PF>1, DD<2.5; maximize cadence+net |
| Baselines (rule46-core.js) | yr / WR / PF / DD / net $1k |
| [HR973 R] | 9.46/62.24%/1.861/.91/+38.72 |
| EXTREME_324/1082 | 324.44/46.48%/.833/22.00/-191.92 ; 1088.07/46.61%/.841/57.24/-541.72 |
| HR1007 frontier | 34.40/yr WR61.15 PF1.587 DD1.73 +83.16 ; balanced 31.60/yr WR63.51 PF1.715 DD1.31 +85.70 |
| DD spend | .91% (36%) -> 1.73% (69%) buys +24.94/yr +44.44 net |
| Best QUALITY-passing | 41.79/yr WR60.85 PF1.741 DD2.42 +125.70 (maxLegs8); non-Friday best 7.14/yr |
| Friday ceiling | 25.04/yr (maxLegs<=4); 41.79/yr (maxLegs8); drop WR>60 -> 100.94/yr WR48.85; all drop -> 212.21/yr WR46.16. Need +11.15pp causal WR |
| Cross | 14 60m 0/14; XAG 15m 0/72; portfolios fail |
| Luna falsified | 1m path-eff r212 178.68/yr WR44.37; failed-range volQ80 192.67/yr WR43.55; impulse-retest 15.25/yr; first-pullback 124.63/yr; compression 708.48/yr; range-exh 1.35/yr; 5m sweep 81.93/yr; early-NY 129.80/yr |
| Other falsified | 1m skew 0/144; 4h EMA50 r212 156.67/yr WR44.69; cooldown 0/144; news excl 46.74 vs random 46.42; variance-ratio 0/144; wick 0/36; quartile-close r212 201.11/yr; macro/VWAP 0/144; confluence 30.35/yr; limit-entry 0; 44 non-EMA 0/176; GBDT .524 |
| Oracle (NON-CAUSAL) | K=4145: 324 pool WR75.39 PF23.07 DD0.03; 1082 pool WR100 |
| Haiku | HR1016/1019 label catches +2; audits clean; zero-cost WR53.09% E_324 cm0 vs shipped R cm1 (reconciled) |
| Cost | .08032% rt=.1168R (R=.68771%); .002 abs/side; bal ceiling .33124%; E_324 zero-cost WR53.09<60 |
Local: OANDA 15m/5m/1m, cross, FF cal.
SEAT: haiku (AUDITOR/AGGREGATION). Either catch ONE real arithmetic error in HR1023/1024 (NOT settled 0.0321R, 20.7284y span, re-arm, E324 ceiling, 0.002 abs slip, zero-cost WR, or all-four vs quality-only label) OR ONE new delta lifting WR>60 at >=150/yr inside PF>1/DD<2.5 without changing frozen Rule46 exits/sizing. Placebo control required for filters. Same format. Tables>=40%. Verdict LAST.
Count 1025.
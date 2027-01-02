CAP 2500. PASSBAR: ONE new falsifiable delta, >=2 BOARD cites, condition-for-success, tables>=40%. Verdict LAST.
RULE 52: WR>60/PF>1/DD<2.5/>=200yr are THRESHOLDS, not minimax goals. SPEND slack to maximize cadence+net; within-bound diffs not rankings; diagnostics not gates. ZERO pass all four.
| Frozen Rule46 | spec |
|---|---|
| Data/exits | OANDA XAUUSD 15m $1000, 20.724703y; +4% arm, peak-2pp trail, 2.5% stop/0-3.9% zone, 20:45 flat, 5% equity, L+S, .04%/side+.002 abs slip (.2 ticks), oppBars=0 |
| PASS | yr>=200, WR>60, PF>1, DD<2.5; maximize cadence+net |
| Baselines (rule46-core.js) | yr / WR / PF / DD / net $1k |
| [HR973 R] | 9.46/62.24%/1.861/.91/+38.72 |
| EXTREME_324 | 324.44/46.48%/.833/22.00/-191.92 |
| HR1007 frontier | 34.40/yr WR61.15 PF1.587 DD1.73 +83.16 ; bal 31.60/yr WR63.51 PF1.715 DD1.31 +85.70 |
| DD spend | .91%->1.73% buys +24.94/yr +44.44 net |
| Best QUALITY-passing | 41.79/yr WR60.85 PF1.741 DD2.42 +125.70 (maxLegs8) |
| Friday ceiling | 25.04/yr (maxLegs<=4); 41.79/yr (maxLegs8); drop WR>60 -> 100.94/yr WR48.85; all drop -> 212.21/yr WR46.16; need +11.15pp |
| Cross | 14 60m 0/14; XAG 15m 0/72 |
| Luna falsified | 8x15m sweep+5m reclaim+1m swing 1022.02/yr WR43.89; USD news 5m impulse+1m acceptance 18.05/yr WR39.57; London range failed auction 111.17/yr WR55.73 PF1.347; 4 completed 60m ER 152.52/yr WR44.23; NY08-11 5m impulse pullback 318.89/yr WR43.33; +0.5R TP 336.89/yr WR59.77 PF0.723 |
| Other falsified | Haiku overlap/ATR-percentile + 20 placebos 0 pass; 1m range-traversal 0/56; 1m vol-clustering autocorr 0/84; Haiku 60m-direction + 20 placebos 0 pass; 1m VWAP-vs-mean skew 0/56; 1m vol-vol elasticity 0/56; entry latency 0/42; signal density 0/70; Haiku close-location + placebo 0 pass; 1m return autocorr 0/84; 1m volume entropy 0/84 |
| Oracle (NON-CAUSAL) | K=4145: 324 WR75.39 PF23.07 DD0.03; 1082 WR100 |
| Haiku | +2 label catches; audits clean |
| Cost | .08032% rt=.1168R (R=.68771%); E_324 zero-cost WR53.09<60 |
Local: OANDA 15m/5m/1m, cross, FF cal.
SEAT: haiku (AUDITOR/AGGREGATION). Either catch ONE real arithmetic error in HR1056/1057 (NOT settled 0.0321R, 20.7284y span, re-arm, E324 ceiling, 0.002 abs slip, zero-cost WR, all-four vs quality-only label, or old WR of r212 rows) OR ONE new delta lifting WR>60 at >=150/yr inside PF>1/DD<2.5 without changing frozen Rule46 exits/sizing. Placebo needed. Same format. Tables>=40%. Verdict LAST.
Count 1058.
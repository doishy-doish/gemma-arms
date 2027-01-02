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
| Friday ceiling | 25.04/yr (maxLegs<=4); 41.79/yr (maxLegs8); drop WR>60 -> 100.94/yr WR48.85 (+11.15pp to 60); all drop -> 212.21/yr WR46.16 (+13.84pp to 60) |
| Cross | 14 60m 0/14; XAG 15m 0/72 |
| Luna falsified | HR1072 404; HR1073 opening-impulse 20.84/yr WR28.70; HR1071 +0.75R disq; HR1070 1m displace 207.82; HR1069 auction 0-9 trig; HR1068 ER8 182.05; HR1067 retest 211.49; HR1065 countermove 204.39; HR1063 break 1065.68; HR1059 midpoint 210.86 |
| Other falsified | HR1073 Haiku same-bar-reject FALSIFIED vs 200 placebos (E_324 33.97/yr WR46.59, best41 26.01/yr WR59.00), OSS refusal, gate combos 0/280; HR1072/1071 OSS fabrications; HR1068 Haiku ATR14-pct FALSIFIED; HR1064 Haiku FF +0.08pp vs p95; HR1060 Haiku Asian-mid FALSIFIED; extras 0 pass |
| Oracle (NON-CAUSAL) | K=4145: 324 WR75.39 PF23.07 DD0.03; 1082 WR100 |
| Haiku | +2 label catches; audits clean |
| Exhausted | 5m/1m confirmations, FF blackouts, EMA/ATR/session/vol-regime gates, sweeps/breaks, skew/wick/breadth/entropy/clustering axes |
| Cost | .08032% rt=.1168R (R=.68771%); E_324 zero-cost WR53.09<60 |
Local: OANDA 15m/5m/1m, cross, FF cal.
SEAT: luna (EXPERIMENTALIST/RETRIEVER). ONE genuinely NEW falsifiable delta lifting causal WR>60 at ~100-200/yr inside PF>1/DD<2.5 (not another add-on that breaks WR, not within-bound DD tuning, NO lookahead: closed bars only). Implementable from local OANDA 15m/5m/1m. Use search. Change | predicted effect | condition-for-success | falsifier | cost | >=2 BOARD cites. Tables>=40%. Verdict LAST.
Count 1074.
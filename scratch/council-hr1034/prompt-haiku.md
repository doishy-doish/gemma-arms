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
| Luna falsified | 1m semivariance 23.16/yr WR43.75; news shallow-retrace 2.32/yr WR54.17; walk-fwd UTC TOD 4.20/yr WR45.65; overnight carry z 290.86/yr WR47.16; break-retest 210.28/yr WR44.91; overnight fade 228.95/yr; event impulse 143.07/yr; failed-range 192.67/yr |
| Other falsified | adaptive WR regime 0/168; 1m liquidity ticks 0/91; dense 1h-label GBDT AUC .5194 0>=200/yr; enriched GBDT AUC .5323 0 rows>=200/yr; 1m bar concentration 0/168; causal gate combos 0/84; prior-day break r324 166.66/yr WR44.24 (real placebo lift); vol-slope 0/48; 13 high-cad signals 0/195; cross lead-lag 0/48; 1m skew 0/144; 4h EMA50 r212 156.67/yr; cooldown 0/144; variance-ratio 0/144; quartile-close r212 201.11/yr; GBDT .524 |
| Oracle (NON-CAUSAL) | K=4145: 324 WR75.39 PF23.07 DD0.03; 1082 WR100 |
| Haiku | +2 label catches; audits clean |
| Cost | .08032% rt=.1168R (R=.68771%); E_324 zero-cost WR53.09<60 |
Local: OANDA 15m/5m/1m, cross, FF cal.
SEAT: haiku (AUDITOR/AGGREGATION). Either catch ONE real arithmetic error in HR1029/1030 (NOT settled 0.0321R, 20.7284y span, re-arm, E324 ceiling, 0.002 abs slip, zero-cost WR, all-four vs quality-only label, or old WR of r212 rows) OR ONE new delta lifting WR>60 at >=150/yr inside PF>1/DD<2.5 without changing frozen Rule46 exits/sizing. Placebo needed. Same format. Tables>=40%. Verdict LAST.
Count 1033.
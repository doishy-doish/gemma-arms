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
| Luna falsified | EMA8-pullback/5m-EMA12/1m-reclaim 1 trade (setup tautology); NY impulse 1m reclaim 0/7; 5m vol-surprise 17.71/yr WR40.60; 15m breakout-retest 0/7; failed-break fade 256.41/yr WR43.96; 5m semivar wf 196.05/yr WR47.23; 5m follow-through 176.12/yr WR45.34; 1m semivar 23.16/yr; TOD wf 4.20/yr; overnight carry z 290.86/yr |
| Other falsified | 96b channel 0/105 + 15m skew 0/49; jump-drift 0/70; session-CLV 0/105; OBV 0/105; vol-prof 0/35; round-lvls 0/84; calendar 0/238; adaptive WR 0/168; GBDT AUC .5323; gate combos 0/84; prior-day break r324 166.66/yr WR44.24; variance-ratio 0/144; 1m liquidity 0/91 |
| Oracle (NON-CAUSAL) | K=4145: 324 WR75.39 PF23.07 DD0.03; 1082 WR100 |
| Haiku | +2 label catches; audits clean |
| Cost | .08032% rt=.1168R (R=.68771%); E_324 zero-cost WR53.09<60 |
Local: OANDA 15m/5m/1m, cross, FF cal.
SEAT: luna (EXPERIMENTALIST/RETRIEVER). ONE genuinely NEW falsifiable delta lifting causal WR>60 at ~100-200/yr inside PF>1/DD<2.5 (not another add-on that breaks WR, not within-bound DD tuning, NO lookahead: closed bars only). Implementable from local OANDA 15m/5m/1m. Use search. Change | predicted effect | condition-for-success | falsifier | cost | >=2 BOARD cites. Tables>=40%. Verdict LAST.
Count 1042.